import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class IntegrationTests(unittest.TestCase):
    def test_metrics_added_after_recording_are_diagnosed(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            result = subprocess.run([
                sys.executable, str(ROOT/'tools/record_run.py'), '--project', temp,
                '--purpose', 'late metrics', '--run-id', 'late', '--', sys.executable, '-c', 'pass',
            ], capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            run = project/'experiments/runs/late'
            before = (run/'run.yaml').read_bytes()
            self.assertIs(json.loads(before)['metrics']['available'], False)
            (run/'metrics.json').write_text('{"score": 999}')
            result = subprocess.run([
                sys.executable, str(ROOT/'tools/collect_results.py'), '--project', temp,
                '--metric', 'score',
            ], capture_output=True)
            self.assertEqual(result.returncode, 1, result.stderr)
            with (project/'experiments/results.csv').open() as stream:
                row = next(csv.DictReader(stream))
            self.assertEqual(row['metric:score'], '')
            self.assertIn('metrics_not_captured', row['issues'])
            self.assertEqual(before, (run/'run.yaml').read_bytes())

    def test_success_failure_and_rebuild_in_isolated_project(self):
        with tempfile.TemporaryDirectory() as temp:
            project=Path(temp)/'project'
            shutil.copytree(ROOT/'examples/experimental-project',project)
            records=[]
            for name,extra,expected in [('success',[],0),('failure',['--fail'],7)]:
                result=subprocess.run([sys.executable,str(ROOT/'tools/record_run.py'),
                    '--project',str(project),'--purpose','integration fixture','--run-id',name,
                    '--artifact','fixture.txt','--',sys.executable,'scripts/toy_experiment.py',*extra],capture_output=True)
                self.assertEqual(result.returncode,expected,result.stderr)
                records.append(project/'experiments/runs'/name/'run.yaml')
            before=[path.read_bytes() for path in records]
            command=[sys.executable,str(ROOT/'tools/collect_results.py'),'--project',str(project),
                     '--metric','fixture_count','--metric','fixture_sum']
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            output=project/'experiments/results.csv'
            first=output.read_bytes()
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            self.assertEqual(first,output.read_bytes())
            self.assertEqual(before,[path.read_bytes() for path in records])
            with output.open() as stream: rows=list(csv.DictReader(stream))
            self.assertEqual({row['status'] for row in rows},{'succeeded','failed'})
            self.assertTrue(all(row['evidence_validity']=='unreviewed' for row in rows))
            self.assertTrue(all(row['metric:fixture_sum']=='6' for row in rows))

    def test_new_project_and_noninvasive_adoption(self):
        with tempfile.TemporaryDirectory() as temp:
            project=Path(temp)
            for name in ['AGENTS.md','RESEARCH.md','README.md','.gitignore']:
                shutil.copyfile(ROOT/'templates'/name,project/name)
            self.assertEqual(len(list(project.iterdir())),4)
            self.assertFalse((project/'.agent').exists())
            self.assertFalse((project/'experiments').exists())
            # Separate legacy fixture: preserve old instructions, environment and code.
            legacy=project/'legacy';legacy.mkdir()
            originals={'AGENTS.md':'Keep legacy evaluation v1.\n','README.md':'Legacy command: python3 model.py\n',
                       'requirements.txt':'# intentionally no external dependencies\n','model.py':'print(6)\n'}
            for name,text in originals.items(): (legacy/name).write_text(text)
            shutil.copyfile(ROOT/'examples/minimal-project/RESEARCH.md',legacy/'RESEARCH.md')
            with (legacy/'AGENTS.md').open('a') as stream: stream.write('\nCurrent science: RESEARCH.md\n')
            for name,text in originals.items():
                actual=(legacy/name).read_text()
                self.assertTrue(actual.startswith(text))
                if name!='AGENTS.md': self.assertEqual(actual,text)

    def test_authorized_fixture_refactor_preserves_execution_and_source(self):
        with tempfile.TemporaryDirectory() as temp:
            project=Path(temp)
            script=project/'legacy_script.py';script.write_text('print(sum([1,2,3]))\n')
            original=script.read_bytes()
            before=subprocess.run([sys.executable,str(script)],capture_output=True,check=True).stdout
            (project/'scripts').mkdir()
            target=project/'scripts/legacy_script.py';script.rename(target)
            after=subprocess.run([sys.executable,str(target)],capture_output=True,check=True).stdout
            self.assertEqual(original,target.read_bytes())
            self.assertEqual(before,after)
            # print() uses the platform line ending; before/after bytes must
            # still match exactly, as checked above.
            self.assertIn(after, (b'6\n', b'6\r\n'))
            # Check reversibility within this explicitly authorized fixture.
            target.rename(script)
            self.assertEqual(original,script.read_bytes())

if __name__=='__main__': unittest.main()
