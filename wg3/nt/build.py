"""Build the Worldgroup 3.00 NT GALKYR.DLL, headless (Borland C++ 5.0 BCC32, TLIB, IMPLIB, TLINK32 under Wine).

    python3 build.py

Everything is staged and built from scratch in ./stage, which the private Wine prefix ./wineprefix shows as
C:\\WGDEV, C:\\WGNT and C:\\BC5 (GCRULES.MAK's own layout).  TLINK32 runs under a fixed libfaketime clock,
because it stores the link time in the PE header.  Nothing is patched after the link.
Exits 0 only if every step succeeded.  Run compare.py afterwards.
"""
from hashlib import sha256
from pathlib import Path
import os, shutil, subprocess, sys, tempfile, time
from zipfile import ZipFile
from config import *
sys.path.append(str(HERE.parent / 'dos'))
import dos

STAGE, PREFIX, REF = HERE / 'stage', HERE / 'wineprefix', HERE / 'ref/GALKYR.DLL'
DEV = STAGE / 'WGDEV'
ENV = dict(os.environ, WINEPREFIX=str(PREFIX), WINEDEBUG='-all', DISPLAY='', TZ='UTC',
           WINEDLLOVERRIDES='winedbg.exe=d;winemenubuilder.exe=d;mscoree=;mshtml=')
ENV.pop('WAYLAND_DISPLAY', None)


def run(args, cwd=DEV, env=ENV, timeout=300):
    r = subprocess.run([str(a) for a in args], cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       timeout=timeout)
    return r.returncode, r.stdout.decode('cp437').replace('\r', '')


def tool(log, args, cwd=DEV, env=ENV):
    rc, out = run(['wine'] + args, cwd, env)
    (HERE / log).write_text(out)
    if rc or any(l.startswith(('Error', 'Fatal')) for l in out.splitlines()):
        sys.exit(f'{log}: exit {rc}\n{out[-3000:]}')
    return out


def reference():
    if not REF.exists():
        REF.parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=HERE) as t:
            Path(t, 'GALENT.Z').write_bytes(ZipFile(REFZIP).read('GALENT.Z'))
            Path(t, 'out').mkdir()
            subprocess.run([UNSHIELD, 'extract', 'GALENT.Z', 'out'], cwd=t, check=True, stdout=subprocess.DEVNULL)
            REF.write_bytes(next(p for p in Path(t, 'out').rglob('*') if p.name.upper() == 'GALKYR.DLL').read_bytes())
    got = sha256(REF.read_bytes()).hexdigest()
    assert got == SHA, f'reference DLL is {got}'


def link_tree(dst, *sources):
    """dst: a folder of links to the files of each source folder; the first source holding a name wins."""
    dst.mkdir(parents=True, exist_ok=True)
    have = set()
    for src in sources:
        for p in src.iterdir():
            if p.name.lower() not in have:
                have.add(p.name.lower()); (dst / p.name).symlink_to(p)


def parse_def(src, dst, defined=('GCWINNT',)):
    """Resolve the SDK .DEF templates' #ifdef/#else/#endif blocks (the SDK keeps one .DEF for all systems)."""
    out, live = [], [True]
    for line in src.read_text('cp437').splitlines():
        word = line.split()
        if word[:1] == ['#ifdef']: live.append(live[-1] and word[1] in defined)
        elif word[:1] == ['#ifndef']: live.append(live[-1] and word[1] not in defined)
        elif word[:1] == ['#else']: live[-1] = live[-2] and not live[-1]
        elif word[:1] == ['#endif']: live.pop()
        elif line.startswith('#'): raise ValueError(line)
        elif live[-1]: out.append(line.rstrip())
    assert len(live) == 1
    dst.write_bytes(('\r\n'.join(out) + '\r\n').encode('cp437'))


def stage():
    shutil.rmtree(STAGE, ignore_errors=True)
    for d in ('inc/WNT', 'msg/WNT', 'wgsrc/WNT', 'dlib/WNT', 'wntobj'):
        (DEV / d).mkdir(parents=True)
    (STAGE / 'WGNT').mkdir()
    link_tree(DEV / 'inc', INC)
    link_tree(DEV / 'entsrc', ENT / 'ENTSRC')
    (DEV / 'wgsrc/BBSUTILS.H').symlink_to(WGSRC / 'BBSUTILS.H')
    (DEV / 'entsrc/GALENTL.C').symlink_to(HERE / 'galentl.c')
    for m in MESSAGES:
        shutil.copyfile(ENT / f'MSG/{m}.MSG', DEV / f'msg/WNT/{m}.MSG')
    for d in ('GALGSBL', 'WGSERVER'):
        parse_def(DEFS / f'{d}.DEF', DEV / f'dlib/WNT/{d}.DEF')
    shutil.copyfile(DEFS / 'NODEF.DEF', DEV / 'dlib/WNT/NODEF.DEF')
    link_tree(STAGE / 'BC5/bin', BC50 / 'BIN', TLIBDIR / 'BIN')
    link_tree(STAGE / 'BC5/lib', BC50 / 'LIB')
    link_tree(STAGE / 'BC5/include', BC50 / 'INCLUDE', INC501)


def prefix():
    if not (PREFIX / 'system.reg').exists():
        rc, out = run(['wineboot', '-u'], HERE)
        assert not rc, out[-1500:]
    for d in ('WGDEV', 'WGNT', 'BC5'):
        p = PREFIX / 'drive_c' / d
        if not p.is_symlink(): p.symlink_to(STAGE / d)


def headers():
    """Message headers, made by the DOS WGSMSX of the same source CD (the NT WGSMSX is a windowed program)."""
    msg = DEV / 'msg/WNT'
    shutil.copyfile(WGSMSX, msg / 'WGSMSX.EXE')
    (msg / 'MSX.BAT').write_text(''.join(f'WGSMSX {m}.MSG nul {m}.H\r\n' for m in MESSAGES) + 'exit\r\n', newline='')
    dos.run(msg, 'MSX.BAT')
    for m in MESSAGES: assert (msg / f'{m}.H').exists(), m


def compile_one(name):
    log = tool(f'{name}.LOG', [r'C:\BC5\bin\bcc32.exe', *CFLAGS, f'{name}.c'], DEV / 'entsrc')
    assert (DEV / f'wntobj/{name}.obj').exists() or any(p.name.lower() == f'{name}.obj' for p in (DEV / 'wntobj').iterdir())
    print(f'{name}: {sum(l.startswith("Warning") for l in log.splitlines())} warnings')


def link():
    rsp = DEV / 'wntobj/GALKYR.RSP'
    lib = r'C:\WGDEV\dlib\WNT'
    rsp.write_text('\r\n'.join([
        r'C:\BC5\lib\c0d32.obj ' + ' '.join(o + '.obj' for o in OBJECTS), r'C:\WGNT\galkyr', r'C:\WGNT\galkyr',
        rf'C:\BC5\lib\cw32mti.lib C:\BC5\lib\import32.lib {lib}\galentl.lib {lib}\wgserver.lib {lib}\galgsbl.lib ' + LFLAGS,
        lib + r'\nodef.def']) + '\r\n', newline='')
    run(['wineserver', '-k'], HERE)
    env = dict(ENV, LD_PRELOAD=str(FAKETIME), FAKETIME=LINKTIME, FAKETIME_DONT_FAKE_MONOTONIC='1')
    subprocess.Popen(['wineserver', '-p'], cwd=HERE, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True)
    time.sleep(1)
    try:
        out = tool('LINK.LOG', [r'C:\BC5\bin\tlink32.exe', rf'-L{lib};C:\BC5\lib', '@GALKYR.RSP'], DEV / 'wntobj', env)
    finally:
        run(['wineserver', '-k'], HERE, env)
    print(out.strip())


def main():
    for pat in ('*.LOG', 'GALKYR.DLL', 'GALKYR.MAP'):
        for p in HERE.glob(pat): p.unlink()
    reference(); stage(); prefix()
    headers()
    for o in OBJECTS + ['galentl']: compile_one(o)
    for d in ('WGSERVER', 'GALGSBL'):
        tool(f'{d}.IMPLIB.LOG', [r'C:\BC5\bin\IMPLIB.EXE', d + '.lib', d + '.DEF'], DEV / 'dlib/WNT')
    tool('TLIB.LOG', [r'C:\BC5\bin\TLIB.EXE', r'dlib\WNT\galentl.lib', r'+wntobj\galentl.obj'])
    link()
    for suffix in ('dll', 'map'):
        built = next(p for p in (STAGE / 'WGNT').iterdir() if p.name.lower() == f'galkyr.{suffix}')
        shutil.copyfile(built, HERE / f'GALKYR.{suffix.upper()}')


if __name__ == '__main__':
    main()
