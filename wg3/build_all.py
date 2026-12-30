"""Clean rebuild and check of both Worldgroup 3.00 GALKYR.DLLs (DOS and NT).

    python3 build_all.py

Removes everything that is not a source file (outputs, extracted references, NT staging folder, Wine prefix), builds
both DLLs, then compares each with its reference by cmp and SHA-256.  Exits 0 only if both are byte-identical.
"""
from hashlib import sha256
from pathlib import Path
import shutil, subprocess, sys

HERE = Path(__file__).resolve().parent
KEEP = {'dos': {'build.py', 'compare.py', 'dos.py', 'ne.py', 'prepare.py'},
        'nt': {'build.py', 'compare.py', 'config.py', 'galentl.c'}}
bad = 0
for side, keep in KEEP.items():
    work = HERE / side
    for p in work.iterdir():
        if p.name in keep: continue
        shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()
    for script in ('build.py', 'compare.py'):
        rc = subprocess.run([sys.executable, script], cwd=work).returncode
        print(f'== {side}/{script}: exit {rc}', flush=True)
        bad += rc != 0
for side in KEEP:
    ref, built = HERE / side / 'ref/GALKYR.DLL', HERE / side / 'GALKYR.DLL'
    rc = subprocess.run(['cmp', '-s', ref, built]).returncode
    bad += rc != 0
    print(f'{side:3} cmp -s exit {rc}  {built.stat().st_size} bytes  {sha256(built.read_bytes()).hexdigest()}')
sys.exit(bad != 0)
