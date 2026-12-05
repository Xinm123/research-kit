#!/usr/bin/env python3
"""Rebuild CSV from run.yaml (JSON-compatible YAML 1.2) and metrics.json; never edit sources."""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import tempfile
from collections import Counter
from datetime import datetime


STATUSES = {'running', 'succeeded', 'failed', 'interrupted', 'launch_failed', 'recorder_error', 'unknown'}
VALIDITIES = {'unreviewed', 'valid', 'invalid', 'limited', 'unknown'}


def read_json(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('duplicate JSON key: ' + key)
            result[key] = value
        return result
    def invalid(value):
        raise ValueError('non-finite JSON constant: ' + value)
    value = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=pairs, parse_constant=invalid)
    if not isinstance(value, dict):
        raise ValueError('expected JSON object')
    return value


def number(value):
    if isinstance(value, bool):
        return False
    return isinstance(value, int) or (isinstance(value, float) and math.isfinite(value))


def source_metrics(source, record, issues):
    ref = record.get('metrics')
    if ref is None:
        path = source.parent / 'metrics.json'
    elif not isinstance(ref, dict) or not isinstance(ref.get('path'), str):
        issues.append('invalid_metrics_reference')
        return {}
    else:
        # An explicit capture failure is a historical fact, even if someone
        # later places a file at that path. Legacy refs may omit availability.
        if 'available' in ref and ref['available'] is not True:
            issues.append('metrics_not_captured' if ref['available'] is False
                          else 'metrics_capture_unverified')
            return {}
        path = Path(ref['path'])
        path = path if path.is_absolute() else source.parent / path
    try:
        metrics = read_json(path)
        if isinstance(ref, dict) and ref.get('sha256'):
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual != ref['sha256']:
                issues.append('metrics_hash_mismatch')
                return {}
        return metrics
    except (OSError, ValueError, UnicodeError, RecursionError) as error:
        issues.append('metrics_unavailable:' + type(error).__name__)
        return {}


def row_for(source):
    row = {'source': str(source), 'run_id': '', 'status': '', 'exit_code': '',
           'started_at': '', 'ended_at': '', 'evidence_validity': '', 'git_revision': '',
           'git_dirty': '', 'issues': []}
    metrics = {}
    try:
        record = read_json(source)
        if record.get('schema_version') != 1 or isinstance(record.get('schema_version'), bool):
            row['issues'].append('unsupported_schema_version')
        if isinstance(record.get('run_id'), str) and record['run_id']:
            row['run_id'] = record['run_id']
        else:
            row['issues'].append('missing_or_invalid_run_id')
        execution = record.get('execution')
        if not isinstance(execution, dict):
            execution = {}
            row['issues'].append('invalid_execution')
        status = execution.get('status')
        if isinstance(status, str) and status in STATUSES:
            row['status'] = status
        else:
            row['issues'].append('invalid_status')
            status = None
        if status in ('running', 'unknown'):
            row['issues'].append('last_known_state_requires_verification')
        code = execution.get('exit_code')
        if isinstance(code, int) and not isinstance(code, bool):
            row['exit_code'] = code
        elif code is not None:
            row['issues'].append('invalid_exit_code')
        elif status in ('succeeded', 'failed', 'interrupted'):
            row['issues'].append('missing_exit_code')
        if status == 'succeeded' and code != 0:
            row['issues'].append('inconsistent_success_exit_code')
        if status == 'failed' and code == 0:
            row['issues'].append('inconsistent_failure_exit_code')
        timestamps = {}
        for key in ('started_at', 'ended_at'):
            value = execution.get(key)
            if isinstance(value, str) and value:
                try:
                    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
                    if parsed.tzinfo is None:
                        raise ValueError('timezone required')
                    timestamps[key] = parsed
                    row[key] = value
                except ValueError:
                    row['issues'].append('invalid_' + key)
            elif key == 'started_at' or status not in ('running', 'unknown'):
                row['issues'].append('missing_or_invalid_' + key)
        if len(timestamps) == 2 and timestamps['ended_at'] < timestamps['started_at']:
            row['issues'].append('end_before_start')
        validation = record.get('validation')
        validity = validation.get('evidence_validity') if isinstance(validation, dict) else None
        if isinstance(validity, str) and validity in VALIDITIES:
            row['evidence_validity'] = validity
        else:
            row['issues'].append('missing_or_invalid_evidence_validity')
        git = record.get('git')
        if isinstance(git, dict):
            if isinstance(git.get('revision'), str):
                row['git_revision'] = git['revision']
            if isinstance(git.get('dirty'), bool):
                row['git_dirty'] = str(git['dirty']).lower()
        metrics = source_metrics(source, record, row['issues'])
    except (OSError, ValueError, UnicodeError, RecursionError) as error:
        row['issues'].append('invalid_record:' + type(error).__name__)
    return row, metrics


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, epilog=(
        'Exit 0: no data issues; 1: CSV written with diagnostic issues; 2: usage/I/O error. '
        'Missing/invalid metric cells stay empty. No scientific comparisons are inferred.'))
    p.add_argument('--project', type=Path, required=True, help='Existing project directory')
    p.add_argument('--runs-dir', type=Path, default=Path('experiments/runs'), help='Relative to project or absolute')
    p.add_argument('--output', type=Path, default=Path('experiments/results.csv'), help='Derived CSV relative to project or absolute')
    p.add_argument('--metric', action='append', default=[], help='Top-level numeric metrics key; repeatable, default union of all keys')
    p.add_argument('--status', action='append', choices=sorted(STATUSES), help='Include selected execution statuses; repeatable, default all')
    a = p.parse_args(argv)
    project = a.project.resolve()
    storage = (project / a.runs_dir).resolve()
    output = (project / a.output).resolve()
    if not project.is_dir() or not storage.is_dir():
        p.error('project and runs directory must exist')
    # CSV may be regenerated, but cannot overwrite raw evidence, even via symlinks.
    if output == storage or storage in output.parents:
        p.error('output must be outside the raw runs directory')
    if output.suffix.lower() != '.csv':
        p.error('output must have .csv suffix')
    sources = sorted(storage.rglob('run.yaml'))
    # Explicit references may point outside raw storage; never overwrite those sources either.
    for source in sources:
        try:
            record = read_json(source)
            config = record.get('config')
            refs = [record.get('metrics')]
            refs += record.get('artifacts', []) if isinstance(record.get('artifacts'), list) else []
            if isinstance(config, dict):
                refs += [config.get('input'), config.get('resolved')]
            for ref in refs:
                if isinstance(ref, dict) and isinstance(ref.get('path'), str):
                    if (source.parent / ref['path']).resolve() == output:
                        p.error('output would overwrite an original referenced source')
        except (OSError, ValueError, UnicodeError, RecursionError):
            pass  # Invalid sources will have explicit diagnostic rows below.
    rows = [row_for(source) for source in sources]
    counts = Counter(row['run_id'] for row, _ in rows if row['run_id'])
    keys = list(dict.fromkeys(a.metric)) if a.metric else sorted({key for _, m in rows for key in m})
    problems = 0
    for row, metrics in rows:
        if counts[row['run_id']] > 1:
            row['issues'].append('duplicate_run_id')
        for key in keys:
            value = metrics.get(key)
            if not number(value):
                row['issues'].append(('missing_metric:' if key not in metrics else 'invalid_metric:') + key)
            row['metric:' + key] = value if number(value) else ''
        if row['issues']:
            problems += 1
            print(row['source'] + ': ' + ';'.join(row['issues']), file=sys.stderr)
        row['issues'] = ';'.join(row['issues'])
    fields = ['source', 'run_id', 'status', 'exit_code', 'started_at', 'ended_at',
              'evidence_validity', 'git_revision', 'git_dirty', 'issues'] + ['metric:' + key for key in keys]
    temp = None
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        fd, temp = tempfile.mkstemp(prefix='.results-', dir=output.parent)
        with os.fdopen(fd, 'w', newline='', encoding='utf-8') as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            for row, _ in rows:
                if not a.status or row['status'] in a.status:
                    writer.writerow(row)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, output)
    except OSError as error:
        print('CSV write failed: ' + str(error), file=sys.stderr)
        return 2
    finally:
        if temp and os.path.exists(temp):
            os.unlink(temp)
    if not sources:
        print('No run.yaml sources; wrote header only', file=sys.stderr)
        return 1
    print(str(output))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
