"""Clean build of the Worldgroup 2 DOS GALKYR.DLL, headless (Borland C++ 4.52 BCC, TLINK 7.00).

    python3 build.py && python3 compare.py

First deletes everything in this folder but the scripts and HANDOFF.md.  Exits 0 only if every object
compiled, TLINK returned 0 and GALKYR.DLL exists; compare.py does the comparison with the original.
"""
import shutil, sys
from pathlib import Path
import dos, prepare

HERE = Path(__file__).resolve().parent
KEEP = {'build.py', 'compare.py', 'dos.py', 'ne.py', 'prepare.py', 'HANDOFF.md'}
for p in HERE.iterdir():
    if p.name not in KEEP: shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()
prepare.main()
rc = dos.run(HERE, 'RUN.BAT', 1500)
read = lambda n: (HERE / n).read_text('cp437', 'replace') if (HERE / n).exists() else ''
bad = 0
for o in prepare.OBJECTS:
    lines = read(o + '.LOG').splitlines()
    errs = [l for l in lines if l.startswith(('Error', 'Fatal'))]
    obj = (HERE / (o + '.OBJ')).exists()
    bad += bool(errs or not obj)
    print(f'{o}: {len(errs)} errors, {sum(l.startswith("Warning") for l in lines)} warnings, object {"made" if obj else "MISSING"}')
    for l in errs[:10]: print('   ', l)
link = [l for l in read('LINK.LOG').splitlines() if l.strip()]
code = read('LINK.RC').strip() or '?'
print(f'dosbox exit {rc}; TLINK exit {code}')
for l in link[:40]: print('   ', l)
ok = rc == 0 and code == '0' and not bad and not any(l.startswith(('Error', 'Fatal')) for l in link) and (HERE / 'GALKYR.DLL').exists()
sys.exit(0 if ok else 1)
