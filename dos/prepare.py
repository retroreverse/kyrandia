"""Write the build inputs for GALKYR.DLL: KYRANDIA.H, INC.CFG, BUILD.LNK and RUN.BAT.

All 13 C files are compiled straight from ../../SRC (mounted as M:); none is copied or changed.
KYRANDIA.H is the one derived file: SRC/kyrandia.h with the DOS declaration of `kbb` (see DOS_KBB).
Compiler options are the SDK's own MAKDLL.CFG; link order and options are those of SRC/galkyr.lnk.
"""
from hashlib import sha256
from pathlib import Path
import dos

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
DEDOS = dos.DEDOS
# as shipped with the Major BBS 6.20 and 6.22 Entertainment Edition (GALETL.ZIP in both archives)
DLL = DEDOS / 'research/entpack-620/ref/e622/GALKYR.DLL'
SHA = '9e5bc5992c04c9f48c6070bc63bdf88a304a507ef03e5e01b04b5152a35cad57'
OBJECTS = ['KYRALOC', 'KYRANDIA', 'KYRANIM', 'KYRCMDS', 'KYRLOCS', 'KYROBJR', 'KYROBJS', 'KYRPROT',
           'KYRROUS', 'KYRSPEL', 'KYRSYSP', 'KYRUTIL', 'GAMUTILS']
# The repository's header carries the NT port's declaration, which contradicts the definition
# `BTVFILE *kbb;` in kyrandia.c and is an error in BCC.  The Major BBS 6.22 header reads as below.
NT_KBB = b'extern \r\nFILE *kbb;\r\n/*BTVFILE *kbb;*/\r\n'
DOS_KBB = b'extern\r\nBTVFILE *kbb;\r\n'


def put(name, lines):
    (HERE / name).write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))


def main():
    got = sha256(DLL.read_bytes()).hexdigest()
    assert got == SHA, f'reference DLL is {got}'
    header = (SRC / 'KYRANDIA.H').read_bytes()
    assert header.count(NT_KBB) == 1, 'kbb declaration not found in SRC/kyrandia.h'
    (HERE / 'KYRANDIA.H').write_bytes(header.replace(NT_KBB, DOS_KBB))
    # C: first, so that KYRANDIA.H above is used; -n overrides MAKDLL.CFG's \bbsv6\phobj
    put('INC.CFG', ['-Ic:\\;m:\\;s:\\;p:\\inc;b:\\include', '-nc:\\'])
    put('BUILD.LNK', ['p:\\bc3\\lib\\c0phdll +'] + [o + ' +' for o in OBJECTS[:-1]] + [
        OBJECTS[-1], 'GALKYR.DLL', 'GALKYR.MAP',
        'p:\\bc3\\lib\\phapi l:\\galimp l:\\gsblimp /Twd /s /n', 'l:\\nodef'])
    bat = ['@echo off', 'path b:\\bin']
    bat += [f'b:\\bin\\bcc @s:\\MAKDLL.CFG @INC.CFG m:\\{o}.C > {o}.LOG' for o in OBJECTS]
    bat += ['b:\\bin\\tlink @BUILD.LNK > LINK.LOG', 'if errorlevel 1 goto failed', 'echo 0 > LINK.RC', 'goto done',
            ':failed', 'echo 1 > LINK.RC', ':done', 'exit']
    put('RUN.BAT', bat)


if __name__ == '__main__':
    main()
