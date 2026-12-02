#!/usr/bin/env python3
"""Explicit, repeatable setup. No writes outside project without target."""
import argparse,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--upstream',action='store_true');p.add_argument('--libraries',action='store_true');p.add_argument('--target');a=p.parse_args()
def run(*args):subprocess.run(args,cwd=ROOT,check=True)
run(sys.executable,'scripts/toolkit.py','validate')
run(sys.executable,'tests/test_toolkit.py')
run(sys.executable,'tests/test_vendor_activation.py')
if a.upstream:run(sys.executable,'scripts/vendor.py','fetch')
if a.libraries:run('node','scripts/libraries.mjs','install','all')
if a.target:
    run(sys.executable,'scripts/toolkit.py','install-into-project',a.target)
    run(sys.executable,'scripts/activate_vendor.py','install','--project',a.target,'--anthropic-snapshot')
print('Bootstrap complete for selected operations; not a production acceptance.')
