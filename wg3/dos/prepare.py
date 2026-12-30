"""Write the build inputs for GALKYR.DLL: INC.CFG, BUILD.LNK, RUN.BAT and the staged vendor files.

The C is compiled straight from the WG 3.00 DOS source CD's ENTSRC (ENTSRCD.ZIP, mounted read-only as M:);
no source is copied or changed.
Compiler options are the OS=DOS MODEL=P options of the Worldgroup 3.00 SDK's GCRULES.MAK and the
link recipe is that CD's ENTSRC/GALKYR.MAK.

The original used TLINK 7.1 and "bc5\\lib\\c0phdll.obj", of which no copy is known.  TLINK 7.1 rejects
the surviving Phar Lap BC4 C0PHDLL.OBJ ("No program entry point"), so the startup object is assembled
from a reconstruction, c0wgdll.asm.  It is the one input that is not genuine source or a genuine vendor
file: see HANDOFF.md.
The reference DLL is read from the Worldgroup 3.00 CD archive.
"""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import os, shutil, time

HERE = Path(__file__).resolve().parent

WG = Path.home().joinpath('agent/wgmod/wg312-recovery')
KIT = WG / 'older-cd/dos/unpacked'                       # WG 3.00 DOS source CD, unlocked
SDK = KIT / 'GALSRC'
ENT = KIT / 'GALENTS/ENTSRC__ENTSRCD.ZIP'
TOOLS = Path.home().joinpath('agent/dedos/research')
CDZIP = WG / 'wg30-cd/WGDOS/GALENT/GALENT.ZIP'
DLL = HERE / 'ref/GALKYR.DLL'
SHA = '46cd7979d5c902b62ac236edabd888e1ee5333ee462bd5e2868c5d7adb49d77d'
# OBJFILES order in ENTSRC/GALKYR.MAK
OBJECTS = ['kyraloc', 'kyrandia', 'kyranim', 'kyrcmds', 'kyrlocs', 'kyrobjr', 'kyrobjs', 'kyrprot', 'kyrrous',
           'kyrspel', 'kyrsysp', 'kyrutil', 'gamutils']
STAGED = {                                               # name here -> genuine vendor/SDK file
    'GALKYRL.MSG': ENT / 'MSG/GALKYRL.MSG',
    'GALKYRM.MSG': ENT / 'MSG/GALKYRM.MSG',
    'GALKYRS.MSG': ENT / 'MSG/GALKYRS.MSG',
    'GALENTL.MSG': ENT / 'MSG/GALENTL.MSG',
    'GALENTL.LIB': ENT / 'DLIB/DOS/GALENTL.LIB',
    'BBSUTILS.H': SDK / 'SRC__SRCDOS2.ZIP/INC/BBSUTILS.H',
    'WGSERVER.DEF': SDK / 'SRC__DLIBDOS.ZIP/DLIB/WGSERVER.DEF',
    'GALGSBL.DEF': SDK / 'SRC__DLIBDOS.ZIP/DLIB/GALGSBL.DEF',
    'NODEF.DEF': SDK / 'SRC__DLIBDOS.ZIP/DLIB/NODEF.DEF',
    'WGSMSX.EXE': SDK / 'SRC__TOOLSDOS.ZIP/WGTOOLS/WGSMSX.EXE',
    'PHAPI.LIB': TOOLS / 'dos-ico/toolchain/PHAR312/BC4/LIB/PHAPI.LIB',
}
# Reconstructed startup (stands in for the lost bc5\\lib\\c0phdll.obj)
C0ASM = TOOLS / 'dos-gsbl-wg3/src96/c0wgdll.asm'
C0ASM_SHA = 'c587051caa0e38f11fb90a87581c01d3baf27420454e570415761a2f93fed540'
C0OBJ_SHA = '959d1e6cc70f0b7c10cfc3461109d8a2908623a92d3e404bd52ac58fe929f918'
# An empty FAR_DATA segment ahead of DGROUP, as Borland's C0DL.OBJ and Phar Lap's C0PHDLL.OBJ also declare.
# It puts the modules' far data before the startup data; GALGSBL.DLL, which c0wgdll.asm was derived from,
# has none, so the source does not show it.
FARORDER = ("FARORDER segment word public 'FAR_DATA' ; LLM-RESTORED\n"
            'FARORDER ends                   ; LLM-RESTORED\n')
# TASM stores the source's file time in the object; a fixed time makes the object reproducible.
C0ASM_TIME = (2026, 12, 11, 8, 38, 56, 0, 0, -1)
CFIG = ['-2 -DGCDOS -DGCDOSP -DPACSOFT -P-c -d -DTSC_C -mh! -h -Tt', '-K -c -Ob -Oe -Os -k- -Ol -Op',
        '-weas -wpin -wamb -wamp -wdef -wnod -w-pro', '-wstv -wuse -wcln -wsig -wucp -g1']


def put(name, lines):
    (HERE / name).write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))


def parse_def(src, defined=('GCDOS',)):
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
    return out


def put_startup():
    raw = C0ASM.read_bytes()
    assert sha256(raw).hexdigest() == C0ASM_SHA, f'{C0ASM} changed'
    text = raw.decode('ascii').replace('\r\n', '\n')
    assert text.count('_TEXT   ends\n') == 2
    put('C0WGDLL.ASM', text.replace('_TEXT   ends\n', '_TEXT   ends\n' + FARORDER, 1).removesuffix('\n').split('\n'))
    os.utime(HERE / 'C0WGDLL.ASM', (time.mktime(C0ASM_TIME),) * 2)


def main():
    data = ZipFile(CDZIP).read('GALKYR.DLL')
    got = sha256(data).hexdigest()
    assert got == SHA, f'reference DLL is {got}'
    DLL.parent.mkdir(exist_ok=True)
    if not DLL.exists() or DLL.read_bytes() != data:
        DLL.write_bytes(data)
    for name, src in STAGED.items():
        shutil.copyfile(src, HERE / name)
    for name in ('WGSERVER.DEF', 'GALGSBL.DEF'):
        put(name, parse_def(STAGED[name]))
    put_startup()
    put('INC.CFG', CFIG + ['-Im:\\;s:\\;c:\\;b:\\include;p:\\inc'])
    put('BUILD.LNK', ['C0WGDLL.OBJ +'] + [o + ' +' for o in OBJECTS[:-1]] + [
        OBJECTS[-1], 'GALKYR.DLL', 'GALKYR.MAP',
        'PHAPI GALENTL WGSERVER GALGSBL /m /n /s /Twd', 'NODEF.DEF'])
    bat = ['@echo off', 'path b:\\bin;i:\\bin']
    for m in ('GALKYRL', 'GALKYRM', 'GALKYRS', 'GALENTL'):
        bat.append(f'WGSMSX {m}.MSG nul {m}.H >> MSX.LOG')
    for o in OBJECTS:
        bat.append(f'b:\\bin\\bcc @INC.CFG m:\\{o}.c > {o}.LOG')
    for lib in ('WGSERVER', 'GALGSBL'):
        bat.append(f'i:\\bin\\implib {lib}.LIB {lib}.DEF >> IMPLIB.LOG')
    bat.append('b:\\bin\\tasm /m2 C0WGDLL.ASM > TASM.LOG')
    bat += ['i:\\bin\\tlink @BUILD.LNK > LINK.LOG', 'if errorlevel 1 goto failed', 'echo 0 > LINK.RC',
            'goto done', ':failed', 'echo 1 > LINK.RC', ':done', 'exit']
    put('RUN.BAT', bat)


if __name__ == '__main__':
    main()
