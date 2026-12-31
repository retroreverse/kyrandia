#!/usr/bin/env python3
"""Cross-platform Worldgroup 3.x NT build (MSTKYR.DLL) using Borland C++ 5.0 (BCC32 + TLINK32)."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OBJ = HERE / 'obj'
OUT = HERE / 'out'
PREFIX = HERE / '.wine'

WORKSPACE = Path(os.environ.get('RETRO_WORKSPACE', '.'))
BC5 = Path(os.environ.get('BC5', str(WORKSPACE / 'research/nt-gsbl/toolchain/BC5')))
WG3_INC = Path(os.environ.get('WG3_INC', str(WORKSPACE / 'reconstructions/lord-nt-decomp/vendor/inc')))
WG3_LIB = Path(os.environ.get('WG3_LIB', str(WORKSPACE / 'research/elwynor-rebuilds/ezeglobs/build/nt-sdk')))

DLL_NAME = 'MSTKYR.DLL'
SOURCES = [
    'KYRALOC.C',
    'KYRANDIA.C',
    'KYRANIM.C',
    'KYRCMDS.C',
    'KYRLOCS.C',
    'KYROBJR.C',
    'KYROBJS.C',
    'KYRPROT.C',
    'KYRROUS.C',
    'KYRSPEL.C',
    'KYRSYSP.C',
    'KYRUTIL.C',
    'GAMUTILS.C',
]
CFLAGS = [
    '-c', '-3', '-Od', '-k-', '-a4', '-K', '-w-', '-WM',
    '-D_RTLDLL', '-DGCWINNT', '-DIS30',
]


def win(path: Path) -> str:
    return 'Z:' + str(path.resolve()).replace('/', '\\')


def wine_env() -> dict:
    return dict(
        os.environ,
        DISPLAY='',
        WINEDEBUG='-all',
        WINEPREFIX=str(PREFIX),
        WINEDLLOVERRIDES='winemenubuilder.exe=d',
        TZ='UTC',
    )


def run_wine(cmd, log_path: Path, env: dict) -> None:
    with log_path.open('wb') as out:
        res = subprocess.run(
            ['timeout', '60', 'wine', *[str(c) for c in cmd]],
            cwd=HERE,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=subprocess.STDOUT,
            timeout=70,
        )
    text = log_path.read_bytes().decode('latin1', errors='replace')
    if res.returncode != 0 or re.search(r'^\s*(Error|Fatal)', text, re.M):
        raise SystemExit(f'{log_path.name}: exit {res.returncode}\n{text[-4000:]}')


def stop_wineserver(env: dict) -> None:
    subprocess.run(['wineserver', '-k'], env=env, stderr=subprocess.DEVNULL)
    try:
        subprocess.run(['wineserver', '-w'], env=env, stderr=subprocess.DEVNULL, timeout=30)
    except subprocess.TimeoutExpired:
        pass


def main() -> int:
    for d in (OBJ, OUT):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    env = wine_env()
    if not (PREFIX / 'system.reg').exists():
        PREFIX.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ['timeout', '60', 'wineboot', '-u'],
            cwd=HERE,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=70,
        )

    inc_flags = [
        '-I' + win(HERE),
        '-I' + win(ROOT),
        '-I' + win(WG3_INC),
        '-I' + win(BC5 / 'INCLUDE'),
    ]

    try:
        for src in SOURCES:
            stem = Path(src).stem
            obj_path = OBJ / f'{stem}.OBJ'
            log_path = OBJ / f'{stem}.LOG'
            run_wine(
                [BC5 / 'BIN/BCC32.EXE', *CFLAGS, *inc_flags, '-o' + win(obj_path), win(ROOT / src)],
                log_path,
                env,
            )

        objs = [BC5 / 'LIB/C0D32.OBJ'] + [OBJ / f'{Path(s).stem}.OBJ' for s in SOURCES]
        libs = [
            BC5 / 'LIB/CW32MTI.LIB',
            BC5 / 'LIB/IMPORT32.LIB',
            WG3_LIB / 'wgserver.lib',
            WG3_LIB / 'galgsbl.lib',
        ]
        out_dll = OUT / DLL_NAME
        out_map = OUT / f'{Path(DLL_NAME).stem}.MAP'
        def_path = HERE / 'MSTKYR.DEF'
        rsp_path = OBJ / 'LINK.RSP'
        rsp_path.write_text(
            '-V3.10 -Tpd -ap -c -m -s -L' + win(BC5 / 'LIB') + ' '
            + '+'.join(map(win, objs)) + ','
            + win(out_dll) + ','
            + win(out_map) + ','
            + '+'.join(map(win, libs)) + ','
            + win(def_path) + '\n'
        )
        run_wine([BC5 / 'BIN/TLINK32.EXE', '@' + win(rsp_path)], OBJ / 'TLINK32.LOG', env)
    finally:
        stop_wineserver(env)

    if not out_dll.exists():
        raise SystemExit(f'Expected output DLL not found: {out_dll}')
    print(f'BUILT NT DLL: {out_dll} ({out_dll.stat().st_size} bytes)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
