import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
TOOL=ROOT/'tools/collect_results.py'

class CollectResultsTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.project=Path(self.tmp.name)
        self.runs=self.project/'experiments/runs'; self.runs.mkdir(parents=True)

    def fixture(self,name,run_id=None,status='succeeded',metrics=None):
        directory=self.runs/name; directory.mkdir()
        record={'schema_version':1,'run_id':run_id or name,
                'execution':{'status':status,'exit_code':0 if status=='succeeded' else 7,
                             'started_at':'2026-12-04T01:00:00+00:00','ended_at':'2026-12-04T01:00:01+00:00'},
                'validation':{'evidence_validity':'unreviewed'},'git':{'revision':None,'dirty':None}}
        (directory/'run.yaml').write_text(json.dumps(record))
        if metrics is not None: (directory/'metrics.json').write_text(json.dumps(metrics))
        return directory,record

    def invoke(self,*args):
        return subprocess.run([sys.executable,str(TOOL),'--project',str(self.project),*args],capture_output=True,text=True)

    def rows(self):
        with (self.project/'experiments/results.csv').open() as stream: return list(csv.DictReader(stream))

    def test_help_and_template_unknowns(self):
        self.assertEqual(subprocess.run([sys.executable,str(TOOL),'--help'],capture_output=True).returncode,0)
        directory=self.runs/'manual';directory.mkdir()
        (directory/'run.yaml').write_bytes((ROOT/'templates/run.yaml').read_bytes())
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1)
        self.assertEqual(self.rows()[0]['metric:score'],'')
        self.assertIn('last_known_state_requires_verification',result.stderr)

    def test_zero_missing_invalid_and_failure_status(self):
        self.fixture('good',metrics={'score':0,'other':2})
        self.fixture('failed',status='failed',metrics={'score':3})
        self.fixture('missing')
        self.fixture('invalid',metrics={'score':True})
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1)
        rows={r['run_id']:r for r in self.rows()}
        self.assertEqual(rows['good']['metric:score'],'0')
        self.assertEqual(rows['failed']['status'],'failed')
        self.assertEqual(rows['failed']['evidence_validity'],'unreviewed')
        self.assertEqual(rows['missing']['metric:score'],'')
        self.assertEqual(rows['invalid']['metric:score'],'')
        self.assertIn('invalid_metric:score',rows['invalid']['issues'])
        self.assertIn('missing_metric:score',rows['missing']['issues'])

    def test_duplicate_ids_all_preserved_and_no_source_writes(self):
        self.fixture('one','same',metrics={'score':1})
        self.fixture('two','same',metrics={'score':2})
        before={str(p):p.read_bytes() for p in self.runs.rglob('*') if p.is_file()}
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1)
        self.assertEqual(len(self.rows()),2)
        self.assertTrue(all('duplicate_run_id' in r['issues'] for r in self.rows()))
        self.assertEqual(before,{str(p):p.read_bytes() for p in self.runs.rglob('*') if p.is_file()})
        csv_before=(self.project/'experiments/results.csv').read_bytes()
        self.invoke('--metric','score')
        self.assertEqual(csv_before,(self.project/'experiments/results.csv').read_bytes())

    def test_malformed_records_and_types_do_not_crash(self):
        directory=self.runs/'bad';directory.mkdir();(directory/'run.yaml').write_text('not: arbitrary YAML')
        directory,record=self.fixture('types',metrics={'score':None,'nested':{'x':1},'str':'3'})
        record.update(execution={'status':[],'exit_code':'zero','started_at':123},validation={'evidence_validity':{}})
        (directory/'run.yaml').write_text(json.dumps(record))
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1,result.stderr)
        self.assertEqual(len(self.rows()),2)
        self.assertIn('invalid_record',result.stderr)
        self.assertIn('invalid_status',result.stderr)

    def test_nan_duplicate_keys_and_hash_mismatch(self):
        directory,record=self.fixture('nonfinite')
        (directory/'metrics.json').write_text('{"score": NaN}')
        directory,record=self.fixture('duplicate-key')
        (directory/'metrics.json').write_text('{"score":1,"score":2}')
        directory,record=self.fixture('changed',metrics={'score':4})
        record['metrics']={'path':'metrics.json','sha256':'0'*64}
        (directory/'run.yaml').write_text(json.dumps(record))
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1)
        self.assertIn('metrics_hash_mismatch',result.stderr)
        self.assertTrue(all(r['metric:score']=='' for r in self.rows()))

    def test_filter_preserves_failed_default_and_diagnoses_excluded(self):
        self.fixture('good',metrics={'score':1})
        self.fixture('failed',status='failed',metrics={'score':2})
        self.assertEqual(self.invoke('--metric','score').returncode,0)
        self.assertEqual(len(self.rows()),2)
        self.assertEqual(self.invoke('--status','succeeded').returncode,0)
        self.assertEqual(len(self.rows()),1)
        self.fixture('bad')
        self.assertEqual(self.invoke('--status','failed','--metric','score').returncode,1)
        self.assertEqual(len(self.rows()),1)

    def test_explicit_uncaptured_metrics_are_not_accepted_afterwards(self):
        for name, available in [('absent', False), ('unknown', None), ('invalid', 'true')]:
            directory, record = self.fixture(name, metrics={'score': 999})
            record['metrics'] = {'path': 'metrics.json', 'available': available, 'sha256': None}
            (directory / 'run.yaml').write_text(json.dumps(record))
        result = self.invoke('--metric', 'score')
        self.assertEqual(result.returncode, 1, result.stderr)
        rows = {row['run_id']: row for row in self.rows()}
        self.assertTrue(all(row['metric:score'] == '' for row in rows.values()))
        self.assertIn('metrics_not_captured', rows['absent']['issues'])
        self.assertIn('metrics_capture_unverified', rows['unknown']['issues'])
        self.assertIn('metrics_capture_unverified', rows['invalid']['issues'])

    def test_output_cannot_overwrite_raw_or_external_sources(self):
        directory,record=self.fixture('one',metrics={'score':1})
        metrics=directory/'metrics.json';before=metrics.read_bytes()
        self.assertEqual(self.invoke('--output',str(directory/'view.csv')).returncode,2)
        self.assertEqual(self.invoke('--output',str(metrics)).returncode,2)
        link=self.project/'linked.csv';link.symlink_to(directory/'run.yaml')
        self.assertEqual(self.invoke('--output',str(link)).returncode,2)
        external=self.project/'raw.csv';external.write_text('{"score":1}')
        record['metrics']={'path':str(external)}
        (directory/'run.yaml').write_text(json.dumps(record))
        self.assertEqual(self.invoke('--output',str(external)).returncode,2)
        self.assertEqual(before,metrics.read_bytes())
        self.assertEqual(external.read_text(),'{"score":1}')

    def test_no_runs_reports_header_only(self):
        self.assertEqual(self.invoke().returncode,1)
        self.assertEqual(self.rows(),[])
        self.assertEqual(self.invoke('--runs-dir','absent').returncode,2)

    def test_relative_reference_survives_move(self):
        directory,record=self.fixture('portable',metrics={'score':2})
        record['metrics']={'path':'metrics.json','sha256':hashlib.sha256((directory/'metrics.json').read_bytes()).hexdigest()}
        (directory/'run.yaml').write_text(json.dumps(record))
        directory.rename(self.runs/'moved')
        self.assertEqual(self.invoke('--metric','score').returncode,0)
        self.assertEqual(self.rows()[0]['metric:score'],'2')

    def test_invalid_timestamps_and_stale_running_are_reported(self):
        directory,record=self.fixture('stale',status='running',metrics={'score':1})
        record['execution'].update(exit_code=None,ended_at=None)
        (directory/'run.yaml').write_text(json.dumps(record))
        directory,record=self.fixture('dates',metrics={'score':2})
        record['execution'].update(started_at='not-a-time',ended_at='2026-12-04T00:00:00')
        (directory/'run.yaml').write_text(json.dumps(record))
        result=self.invoke('--metric','score')
        self.assertEqual(result.returncode,1)
        rows={row['run_id']:row for row in self.rows()}
        self.assertIn('last_known_state_requires_verification',rows['stale']['issues'])
        self.assertEqual(rows['stale']['status'],'running')
        self.assertIn('invalid_started_at',rows['dates']['issues'])
        self.assertIn('invalid_ended_at',rows['dates']['issues'])
        self.assertEqual(rows['dates']['started_at'],'')

if __name__=='__main__': unittest.main()
