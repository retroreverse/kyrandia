"""Write the build inputs for the Worldgroup 2 DOS GALKYR.DLL (February 1996).

From the archives, each checked by SHA-256:
    ref/GALKYR.DLL   the original, only read by compare.py
    sdk/SRC          headers and MAKDLL.CFG of the Worldgroup 2.00 DOS dev kit
    sdk/DLIB         GALIMP.LIB, GSBLIMP.LIB and NODEF.DEF of the same kit
From this repository's SRC/, one exact text replacement each:
    KYRANDIA.H       the DOS declaration of `kbb` (as in build/whole-dll)
    KYRPROT.C        the copyright year of this edition
The other 12 C files are compiled straight from SRC/ (mounted as M:).
Also INC.CFG, BUILD.LNK (link order and options of SRC/galkyr.lnk) and RUN.BAT.
"""
import io, zipfile
from hashlib import sha256
from pathlib import Path
import dos

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
SOFT = Path.home().joinpath('Claude/ibw/bbs/software/MAJORBBS-WORLDGROUP')
PACK = SOFT / ('2 Modules/Vendor Bundles/Galacticomm add-on packs & updates/'
               'Teleconference - GALETL 3.0 DOS [275e06].zip')
KIT = SOFT / '4 Source Code & Development/Worldgroup/Worldgroup 2.00 DOS Dev Kit.zip'
REF = HERE / 'ref/GALKYR.DLL'
SHA = {
    PACK: 'f65e157dca1e1c6c5b999a7785289f5290d3060ecd3b28541ed708641852302f',
    KIT: '773b3bebf22301650ad9a11ae1eb39211b339616e611dd980fbf0e925e43e1ef',
    REF: 'ffe54e47222970d3e9739145cfbeae9645ab6a3c16bdbfd3dfa7a79e9daa5638',
    dos.TOOLS / 'BC45/BIN/BCC.EXE': 'd9ac724e30c19492ed71ee8edb99cbfc9ecfed934b8d13df0da4fbc89fc163a7',
    dos.TOOLS / 'BC45/BIN/TLINK.EXE': '9e6a56c81c8fd8b25dca93802f9cdb170c415b7379ba022beb666b47259eeddb',
    dos.TOOLS / 'PHAR312/BC4/LIB/C0PHDLL.OBJ': 'dcfbc031cab0ca55e1e23fb7725d46e6f80b897b213ed2c2578924d64b7d21b2',
    dos.TOOLS / 'PHAR312/BC4/LIB/PHAPI.LIB': '9a3858381611d55bbdcafa8e3fdb797a759badfca3e0e367dc41cfa618c0ff1c',
}
OBJECTS = ['KYRALOC', 'KYRANDIA', 'KYRANIM', 'KYRCMDS', 'KYRLOCS', 'KYROBJR', 'KYROBJS', 'KYRPROT',
           'KYRROUS', 'KYRSPEL', 'KYRSYSP', 'KYRUTIL', 'GAMUTILS']
DERIVED = {  # output: (file in SRC/, text there, text of this edition)
    'KYRANDIA.H': ('KYRANDIA.H', b'extern \r\nFILE *kbb;\r\n/*BTVFILE *kbb;*/\r\n', b'extern\r\nBTVFILE *kbb;\r\n'),
    'KYRPROT.C': ('KYRPROT.C', b'"Copyright (C) 1988-92 Galacticomm"', b'"Copyright (C) 1988-95 Galacticomm"'),
}


def check(path):
    got = sha256(path.read_bytes()).hexdigest()
    if got != SHA[path]: raise SystemExit(f'{path}: SHA-256 is {got}, expected {SHA[path]}')


def put(name, lines):
    (HERE / name).write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))


def inner(archive, *names):
    """Open a zip nested in `archive`."""
    z = zipfile.ZipFile(archive)
    for n in names: z = zipfile.ZipFile(io.BytesIO(z.read(n)))
    return z


def main():
    for path in SHA:
        if path != REF: check(path)
    REF.parent.mkdir(exist_ok=True)
    REF.write_bytes(inner(PACK, 'ETELE-1.ZIP', 'GALETL.ZIP').read('GALKYR.DLL'))
    check(REF)
    for part in ('GALDSRCE.ZIP', 'GALDSRC.ZIP'):
        z = inner(KIT, part)
        for n in z.namelist():
            folder, _, name = n.upper().replace('\\', '/').rpartition('/')
            if (folder == 'SRC' and (name.endswith('.H') or name == 'MAKDLL.CFG')
                    or folder == 'DLIB' and name in ('GALIMP.LIB', 'GSBLIMP.LIB', 'NODEF.DEF')):
                out = HERE / 'sdk' / folder / name
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(z.read(n))
    for name, (source, old, new) in DERIVED.items():
        text = (SRC / source).read_bytes()
        if text.count(old) != 1: raise SystemExit(f'SRC/{source}: expected text not found exactly once')
        (HERE / name).write_bytes(text.replace(old, new))
    # C: first, so that KYRANDIA.H above is used; -n overrides MAKDLL.CFG's ..\phobj
    put('INC.CFG', ['-Ic:\\;m:\\;s:\\;b:\\include;p:\\inc', '-nc:\\'])
    put('BUILD.LNK', ['p:\\bc4\\lib\\c0phdll +'] + [o + ' +' for o in OBJECTS[:-1]] + [
        OBJECTS[-1], 'GALKYR.DLL', 'GALKYR.MAP',
        'p:\\bc4\\lib\\phapi l:\\galimp l:\\gsblimp /Twd /s /n', 'l:\\nodef'])
    at = lambda o: '' if o + '.C' in DERIVED else 'm:\\'
    put('RUN.BAT', ['@echo off', 'path b:\\bin'] + [
        f'b:\\bin\\bcc @s:\\MAKDLL.CFG @INC.CFG {at(o)}{o}.C > {o}.LOG' for o in OBJECTS] + [
        'b:\\bin\\tlink @BUILD.LNK > LINK.LOG', 'if errorlevel 1 goto failed', 'echo 0 > LINK.RC', 'goto done',
        ':failed', 'echo 1 > LINK.RC', ':done', 'exit'])


if __name__ == '__main__':
    main()
