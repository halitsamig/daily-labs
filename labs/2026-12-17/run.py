"""Run with python3 run.py < input.txt or python3 run.py --test."""
import json
import sys
from pathlib import Path
from solution import solve

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        cases = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))
        for i, case in enumerate(cases, 1):
            got = solve(case['input'])
            if got != case['expected']:
                raise SystemExit(f'case {i} failed')
        print(f'OK {len(cases)}')
    else:
        print(solve(sys.stdin.read()))
