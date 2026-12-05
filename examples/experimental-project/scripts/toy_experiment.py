#!/usr/bin/env python3
"""Deterministic file-I/O fixture, NOT an LLM experiment or scientific result."""
import argparse
import json
import os
from pathlib import Path
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--fail', action='store_true', help='Write diagnostic outputs then exit 7')
p.add_argument('--label', default='literal label')
a = p.parse_args()
out = Path(os.environ['RESEARCH_RUN_DIR'])
config = {'fixture_version': 1, 'fail': a.fail, 'label': a.label,
          'data_kind': 'real_tool_test_not_scientific_evidence'}
(out / 'resolved-config.json').write_text(json.dumps(config), encoding='utf-8')
(out / 'metrics.json').write_text(json.dumps({'fixture_count': 3, 'fixture_sum': 6}), encoding='utf-8')
(out / 'fixture.txt').write_text(a.label + '\n', encoding='utf-8')
print('Toy output files created; no scientific model or API was used.')
sys.exit(7 if a.fail else 0)
