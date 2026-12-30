"""Build GALKYR.DLL from the WG 3.00 source, headless (Borland C++ 5.0 BCC, TASM, IMPLIB, TLINK 7.1).

    python3 build/whole-dll-wg3/dos/build.py

Exits 0 only if every object compiled, the startup object is the expected one, TLINK returned 0 and GALKYR.DLL exists.
Run compare.py afterwards for the comparison with the original.
"""
import sys
from hashlib import sha256
from pathlib import Path
import dos, prepare

HERE = Path(__file__).resolve().parent
for pat in ('*.OBJ', '*.obj', '*.LOG', '*.LIB', '*.MAP', '*.DLL', '*.H', 'LINK.RC'):
    for stale in HERE.glob(pat): stale.unlink()
prepare.main()
rc = dos.run(HERE, 'RUN.BAT', 1500)
read = lambda n: next((p.read_text('cp437', 'replace') for p in HERE.iterdir() if p.name.upper() == n.upper()), '')
bad = 0
for o in prepare.OBJECTS:
    lines = read(o + '.LOG').splitlines()
    errs = [l for l in lines if l.startswith(('Error', 'Fatal'))]
    obj = any((HERE / (o + e)).exists() for e in ('.OBJ', '.obj')) or (HERE / (o.upper() + '.OBJ')).exists()
    bad += bool(errs or not obj)
    print(f'{o}: {len(errs)} errors, {sum(l.startswith("Warning") for l in lines)} warnings, object {"made" if obj else "MISSING"}')
    for l in errs[:10]: print('   ', l)
c0 = HERE / 'C0WGDLL.OBJ'
got = sha256(c0.read_bytes()).hexdigest() if c0.exists() else 'MISSING'
bad += got != prepare.C0OBJ_SHA
print(f'C0WGDLL.OBJ (reconstructed startup): sha256 {got}, {"expected" if got == prepare.C0OBJ_SHA else "NOT the expected object"}')
link = [l for l in read('LINK.LOG').splitlines() if l.strip()]
code = read('LINK.RC').strip() or '?'
print(f'dosbox exit {rc}; TLINK exit {code}')
for l in link[:40]: print('   ', l)
ok = rc == 0 and code == '0' and not bad and not any(l.startswith(('Error', 'Fatal')) for l in link) and (HERE / 'GALKYR.DLL').exists()
sys.exit(0 if ok else 1)
