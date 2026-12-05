#!/usr/bin/env python3
"""Record one local command without a shell; only Python's standard library is used."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from uuid import uuid4


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path, value):
    """Replace a derived/current record atomically on its own filesystem."""
    path = Path(path)
    fd, temp = tempfile.mkstemp(prefix='.record-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def file_ref(path):
    try:
        if not path.is_file():
            return {'path': str(path), 'available': False, 'sha256': None}
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        return {'path': str(path), 'available': True, 'sha256': digest.hexdigest()}
    except OSError as error:
        return {'path': str(path), 'available': None, 'sha256': None,
                'error': type(error).__name__}


def run_ref(run, name):
    ref = file_ref(run / name)
    ref['path'] = name
    return ref


def git_info(project):
    def git(*args):
        return subprocess.run(['git', '-C', str(project), *args], capture_output=True,
                              check=True).stdout
    try:
        revision = git('rev-parse', 'HEAD').decode().strip()
        status = git('status', '--porcelain=v1', '-z', '--untracked-files=all')
        diff = git('diff', '--binary', 'HEAD')
        return {'revision': revision, 'dirty': bool(status),
                'status_sha256': hashlib.sha256(status).hexdigest(),
                'tracked_diff_sha256': hashlib.sha256(diff).hexdigest(),
                'code_recoverable_from_commit': not bool(status),
                'limitation': 'Untracked/ignored files, submodules and external code need separate versioned assets. '
                              'Hashes do not save or reconstruct dirty code; no patch/content captured.'}
    except (OSError, subprocess.CalledProcessError):
        return {'revision': None, 'dirty': None, 'code_recoverable_from_commit': False,
                'limitation': 'Git unavailable, no commit, or not a repository; code provenance incomplete.'}


def parser():
    p = argparse.ArgumentParser(description=__doc__, epilog=(
        'Example: record_run.py --project ./project --purpose smoke -- python3 scripts/toy.py . '
        'Child cwd is PROJECT; RESEARCH_RUN_DIR is the fresh absolute output directory. '
        'After --, argv is passed unchanged (no shell expansion).'))
    p.add_argument('--project', type=Path, required=True, help='Existing project directory; child working directory')
    p.add_argument('--runs-dir', type=Path, default=Path('experiments/runs'), help='Run storage, relative to project or absolute')
    p.add_argument('--run-id', help='Optional unique directory name; never reused, even after failure')
    p.add_argument('--purpose', required=True, help='Scientific or test purpose; do not pass secrets')
    p.add_argument('--track')
    p.add_argument('--mission')
    p.add_argument('--milestone')
    p.add_argument('--config', type=Path, help='Optional non-secret INPUT config, relative to project; snapshot before execution')
    p.add_argument('--code-ref', help='Optional user-supplied reference to recoverable code/patch archive; not verified')
    p.add_argument('--artifact', action='append', default=[], help='Expected file relative to fresh run directory; repeatable')
    p.add_argument('command', nargs=argparse.REMAINDER, help='-- PROGRAM ARG ...')
    return p


def main(argv=None):
    p = parser()
    a = p.parse_args(argv)
    command = a.command[1:] if a.command[:1] == ['--'] else a.command
    if not command:
        p.error('provide a command after --')
    project = a.project.resolve()
    if not project.is_dir():
        p.error('--project must exist and be a directory')
    run_id = a.run_id or ('RUN-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid4().hex)
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,127}', run_id):
        p.error('run ID must be a safe single directory name (1–128 characters)')
    for artifact in a.artifact:
        if Path(artifact).is_absolute() or '..' in Path(artifact).parts:
            p.error('--artifact must stay inside the run directory')
    config = (project / a.config).resolve() if a.config else None
    if config and not config.is_file():
        p.error('--config must be an existing file')
    storage = (project / a.runs_dir).resolve()
    storage.mkdir(parents=True, exist_ok=True)
    run = storage / run_id
    try:
        run.mkdir()  # atomic exclusive allocation, including explicit IDs
    except FileExistsError:
        p.error('run ID already exists; original record was not changed')
    print(str(run), flush=True)
    record = {
        'schema_version': 1, 'run_id': run_id, 'purpose': a.purpose,
        'context': {'track': a.track, 'mission': a.mission, 'milestone': a.milestone},
        'command': command, 'project': str(project), 'run_dir': str(run),
        'execution': {'status': 'running', 'started_at': now(), 'ended_at': None,
                      'exit_code': None, 'signal': None, 'duration_seconds': None, 'error': None},
        'git': git_info(project), 'code_ref': {'value': a.code_ref, 'verified': False},
        'config': {'input': None, 'resolved': None,
                   'resolved_source': 'child export resolved-config.json; not independently verified'},
        'environment': {'python': platform.python_version(), 'os': platform.system(),
                        'os_release': platform.release(), 'machine': platform.machine(),
                        'cpu_count': os.cpu_count(), 'packages': None, 'hardware_accelerator': None},
        'recorder': file_ref(Path(__file__).resolve()),
        'resources': {'consumed': None, 'note': 'No GPU/API/billing measurement or budget enforcement'},
        'metrics': None, 'artifacts': [],
        'validation': {'evidence_validity': 'unreviewed', 'scientific_outcome': None},
        'limitations': ['No automatic capture of data/model/protocol versions, full environment, or black-box config.',
                        'Process success does not validate scientific evidence.',
                        'Logs, argv and explicitly supplied configs may contain secrets: supply non-secret inputs.'],
    }
    child = None
    received = None
    interrupted_at = None
    old_handlers = {}
    start = time.monotonic()

    def signal_child(signum):
        if child:
            try:
                if os.name == 'posix':
                    os.killpg(child.pid, signum)
                elif child.poll() is None:
                    child.terminate()
            except ProcessLookupError:
                pass

    def interrupt(signum, frame):
        nonlocal received, interrupted_at
        if received is None:
            received, interrupted_at = signum, time.monotonic()
        signal_child(signum)

    def wait_for_child():
        # The group can outlive its leader. Keep the grace deadline even after
        # the direct child exits; stop after SIGKILL so zombies cannot hang us.
        while True:
            running = child.poll() is None
            group_alive = False
            if received and os.name == 'posix':
                try:
                    os.killpg(child.pid, 0)
                    group_alive = True
                except ProcessLookupError:
                    pass
            if not running and not group_alive:
                return
            if received and time.monotonic() - interrupted_at >= 3:
                if os.name == 'posix':
                    signal_child(signal.SIGKILL)
                elif running:
                    child.kill()
                child.wait()
                return
            if running:
                try:
                    child.wait(timeout=0.1)
                except subprocess.TimeoutExpired:
                    pass
            else:
                time.sleep(0.05)

    try:
        if config:
            snapshot = run / 'input-config.snapshot'
            with snapshot.open('xb') as stream:
                stream.write(config.read_bytes())
            record['config']['input'] = run_ref(run, snapshot.name)
            record['config']['input']['source'] = str(config)
        atomic_json(run / 'started.json', record)
        atomic_json(run / 'run.yaml', record)
        for sig in (signal.SIGINT, signal.SIGTERM):
            old_handlers[sig] = signal.signal(sig, interrupt)
        env = os.environ.copy()
        env['RESEARCH_RUN_DIR'] = str(run)
        with (run / 'stdout.log').open('xb') as stdout, (run / 'stderr.log').open('xb') as stderr:
            if not received:
                child = subprocess.Popen(command, cwd=project, env=env, stdout=stdout, stderr=stderr,
                                         start_new_session=(os.name == 'posix'))
                if received:  # A signal may arrive while Popen is starting.
                    signal_child(received)
                wait_for_child()
            code = child.returncode if child else None
        record['execution'].update(status=('interrupted' if received or (code is not None and code < 0)
                                           else 'succeeded' if code == 0 else 'failed'),
                                   exit_code=code, signal=received or (-code if code is not None and code < 0 else None))
    except Exception as error:
        record['execution'].update(status='recorder_error' if child else 'launch_failed',
                                   exit_code=child.poll() if child else None,
                                   error=type(error).__name__ + ': ' + str(error))
        if child:
            interrupt(signal.SIGTERM, None)
            wait_for_child()
            record['execution']['exit_code'] = child.returncode
    finally:
        for sig, handler in old_handlers.items():
            signal.signal(sig, handler)
        record['execution'].update(ended_at=now(), duration_seconds=time.monotonic() - start)
        record['git_after'] = git_info(project)
        record['config']['resolved'] = run_ref(run, 'resolved-config.json')
        record['metrics'] = run_ref(run, 'metrics.json')
        record['artifacts'] = [run_ref(run, name) for name in a.artifact]
        atomic_json(run / 'run.yaml', record)
    execution = record['execution']
    if execution['status'] == 'succeeded':
        return 0
    if execution['signal']:
        return 128 + execution['signal']
    code = execution['exit_code']
    return code if isinstance(code, int) and 1 <= code <= 125 else 125


if __name__ == '__main__':
    sys.exit(main())
