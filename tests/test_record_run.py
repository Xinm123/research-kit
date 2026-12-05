import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

TOOL = Path(__file__).resolve().parents[1] / 'tools/record_run.py'

class RecordRunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name).resolve()

    def invoke(self, code='pass', extra=(), command=None, **kwargs):
        return subprocess.run([sys.executable, str(TOOL), '--project', str(self.project),
                               '--purpose', 'deterministic tool test', *extra, '--',
                               *(command or [sys.executable, '-c', code])],
                              capture_output=True, text=True, **kwargs)

    def record(self, name):
        return json.loads((self.project / 'experiments/runs' / name / 'run.yaml').read_text())

    def test_help_and_invalid_usage(self):
        self.assertEqual(subprocess.run([sys.executable, str(TOOL), '--help'], capture_output=True).returncode, 0)
        self.assertEqual(self.invoke(extra=['--run-id', '../escape']).returncode, 2)
        self.assertEqual(self.invoke(extra=['--artifact', '../escape']).returncode, 2)
        self.assertEqual(self.invoke(extra=['--config', 'missing']).returncode, 2)
        self.assertFalse((self.project / 'experiments').exists())

    def test_success_literal_argv_config_and_environment(self):
        (self.project / 'input.json').write_text('{"input_only": true}')
        label = 'a b;$HOME`echo nope`'
        # Use json.dumps to build code literals, independently of shell quoting.
        code = '\n'.join(['import os, sys, json', 'from pathlib import Path',
                          'p=Path(os.environ["RESEARCH_RUN_DIR"])',
                          '(p/"metrics.json").write_text(json.dumps({"score":0}))',
                          '(p/"resolved-config.json").write_text(json.dumps({"actual_default":2}))',
                          '(p/"label.txt").write_text(sys.argv[1])', 'print(Path.cwd())'])
        env = os.environ.copy(); env['TEST_SECRET'] = 'do-not-save-credential'
        result = self.invoke(extra=['--run-id','literal','--config','input.json','--artifact','label.txt'],
                             command=[sys.executable,'-c',code,label], env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        record = self.record('literal')
        directory = self.project / 'experiments/runs/literal'
        self.assertEqual((directory/'label.txt').read_text(),label)
        self.assertEqual(record['command'][-1],label)
        self.assertEqual((directory/'stdout.log').read_text().strip(),str(self.project))
        self.assertEqual(record['execution']['status'],'succeeded')
        self.assertEqual(record['execution']['exit_code'],0)
        self.assertLessEqual(record['execution']['started_at'],record['execution']['ended_at'])
        self.assertGreaterEqual(record['execution']['duration_seconds'],0)
        self.assertEqual(record['validation']['evidence_validity'],'unreviewed')
        self.assertEqual(record['metrics']['path'],'metrics.json')
        self.assertTrue(record['config']['resolved']['available'])
        self.assertEqual((directory/'input-config.snapshot').read_text(),'{"input_only": true}')
        self.assertNotEqual(record['config']['input']['sha256'],record['config']['resolved']['sha256'])
        self.assertNotIn('do-not-save-credential',(directory/'run.yaml').read_text())
        self.assertIsNone(record['environment']['packages'])
        self.assertEqual(json.loads((directory/'started.json').read_text())['execution']['status'],'running')

    def test_failure_and_launch_failure_are_recorded(self):
        result = self.invoke('import sys; print("failed",file=sys.stderr); sys.exit(7)', ['--run-id','failed'])
        self.assertEqual(result.returncode,7)
        self.assertEqual(self.record('failed')['execution']['status'],'failed')
        self.assertFalse(self.record('failed')['metrics']['available'])
        result = self.invoke(extra=['--run-id','no-program'],command=['/nonexistent/research-test-program'])
        self.assertEqual(result.returncode,125)
        self.assertEqual(self.record('no-program')['execution']['status'],'launch_failed')
        self.assertIsNone(self.record('no-program')['execution']['exit_code'])

    def test_duplicate_id_never_overwrites(self):
        self.assertEqual(self.invoke(extra=['--run-id','fixed']).returncode,0)
        original=(self.project/'experiments/runs/fixed/run.yaml').read_bytes()
        self.assertEqual(self.invoke('raise Exception()', ['--run-id','fixed']).returncode,2)
        self.assertEqual(original,(self.project/'experiments/runs/fixed/run.yaml').read_bytes())

    def test_concurrent_default_and_explicit_ids(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda _: self.invoke(),range(6)))
        self.assertTrue(all(x.returncode==0 for x in results))
        self.assertEqual(len(list((self.project/'experiments/runs').glob('*/run.yaml'))),6)
        with ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(lambda _: self.invoke(extra=['--run-id','race']),range(2)))
        self.assertEqual(sorted(x.returncode for x in results),[0,2])

    def test_git_clean_dirty_and_non_git(self):
        self.invoke(extra=['--run-id','non-git'])
        self.assertIsNone(self.record('non-git')['git']['revision'])
        def git(*args):
            return subprocess.run(['git','-C',str(self.project),*args],capture_output=True,check=True)
        git('init','-q')
        (self.project/'.gitignore').write_text('experiments/\n')
        (self.project/'code.py').write_text('value=1\n')
        git('add','.')
        git('-c','user.name=Tool Test','-c','user.email=test@example.invalid','commit','-qm','test fixture')
        self.invoke(extra=['--run-id','clean'])
        self.assertFalse(self.record('clean')['git']['dirty'])
        (self.project/'code.py').write_text('value=2\n')
        (self.project/'untracked.py').write_text('value=3\n')
        self.invoke(extra=['--run-id','dirty'])
        record=self.record('dirty')
        self.assertTrue(record['git']['dirty'])
        self.assertFalse(record['git']['code_recoverable_from_commit'])
        self.assertEqual(record['git']['revision'],self.record('clean')['git']['revision'])
        self.assertNotIn('patch',record['git'])

    @unittest.skipUnless(os.name=='posix','POSIX signal semantics')
    def test_signals_are_visible(self):
        for sig in (signal.SIGINT, signal.SIGTERM):
            with self.subTest(signal=sig):
                name='signal-'+str(sig)
                code='import os,time; from pathlib import Path; (Path(os.environ["RESEARCH_RUN_DIR"])/"ready").touch(); time.sleep(30)'
                proc=subprocess.Popen([sys.executable,str(TOOL),'--project',str(self.project),'--purpose','signal test',
                                       '--run-id',name,'--',sys.executable,'-c',code],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
                self.addCleanup(lambda p=proc: p.poll() is None and p.kill())
                ready=self.project/'experiments/runs'/name/'ready'
                deadline=time.monotonic()+8
                while not ready.exists() and time.monotonic()<deadline:
                    time.sleep(0.02)
                self.assertTrue(ready.exists())
                proc.send_signal(sig); proc.communicate(timeout=8)
                record=self.record(name)
                self.assertEqual(record['execution']['status'],'interrupted')
                self.assertEqual(record['execution']['signal'],sig)
                self.assertIsNotNone(record['execution']['ended_at'])

    @unittest.skipUnless(os.name=='posix','POSIX SIGKILL semantics')
    def test_interruption_stops_workers_after_group_leader_exits(self):
        for sig in (signal.SIGINT, signal.SIGTERM):
            with self.subTest(signal=sig):
                name = 'worker-' + str(sig)
                directory = self.project / 'experiments/runs' / name
                worker = '\n'.join([
                    'import os, signal, time', 'from pathlib import Path',
                    'signal.signal(signal.SIGINT, signal.SIG_IGN)',
                    'signal.signal(signal.SIGTERM, signal.SIG_IGN)',
                    'p = Path(os.environ["RESEARCH_RUN_DIR"])',
                    '(p / "worker-ready").touch()',
                    'while True:',
                    '    (p / "heartbeat").write_text(str(time.monotonic_ns()))',
                    '    time.sleep(0.02)',
                ])
                parent = '\n'.join([
                    'import os, subprocess, sys, time', 'from pathlib import Path',
                    'p = Path(os.environ["RESEARCH_RUN_DIR"])',
                    '(p / "group").write_text(str(os.getpid()))',
                    'subprocess.Popen([sys.executable, "-c", ' + repr(worker) + '])',
                    'time.sleep(30)',
                ])
                proc = subprocess.Popen([
                    sys.executable, str(TOOL), '--project', str(self.project),
                    '--purpose', 'worker interruption', '--run-id', name,
                    '--', sys.executable, '-c', parent,
                ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                try:
                    deadline = time.monotonic() + 8
                    while not (directory / 'heartbeat').exists() and time.monotonic() < deadline:
                        time.sleep(0.02)
                    self.assertTrue((directory / 'worker-ready').exists())
                    proc.send_signal(sig)
                    proc.communicate(timeout=8)
                    self.assertEqual(proc.returncode, 128 + sig)
                    self.assertEqual(self.record(name)['execution']['status'], 'interrupted')
                    # Heartbeats test live work, without mistaking a zombie for
                    # a running worker on systems with delayed orphan reaping.
                    time.sleep(0.1)
                    heartbeat = (directory / 'heartbeat').read_bytes()
                    time.sleep(0.2)
                    self.assertEqual(heartbeat, (directory / 'heartbeat').read_bytes())
                finally:
                    group_file = directory / 'group'
                    if group_file.exists():
                        try:
                            os.killpg(int(group_file.read_text()), signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    if proc.poll() is None:
                        proc.kill()
                    proc.communicate(timeout=4)

    @unittest.skipUnless(os.name=='posix','POSIX SIGKILL semantics')
    def test_uncatchable_wrapper_kill_leaves_last_known_state(self):
        # Short child exits on its own; no persistent experiment is left behind.
        proc=subprocess.Popen([sys.executable,str(TOOL),'--project',str(self.project),'--purpose','kill test',
                               '--run-id','killed','--',sys.executable,'-c','import time; time.sleep(0.2)'],
                              stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        path=self.project/'experiments/runs/killed/run.yaml'
        deadline=time.monotonic()+8
        while not path.exists() and time.monotonic()<deadline:
            time.sleep(0.01)
        proc.kill(); proc.communicate(timeout=4)
        self.assertEqual(self.record('killed')['execution']['status'],'running')
        time.sleep(0.25)

if __name__=='__main__': unittest.main()
