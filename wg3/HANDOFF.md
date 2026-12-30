# Kyrandia, Worldgroup 3.00 DOS and NT / build/whole-dll-wg3: HANDOFF (2026-12-22)

**Status: both DLLs are byte-identical. `cmp -s` exits 0 on each**, from a clean rebuild. Each build has one
reconstructed input, because the original is lost: DOS the start-up object, NT `galentl.c` (see below).

| | built file | bytes | SHA-256 (reference and built) | `cmp -s` |
|---|---|---:|---|---:|
| WG 3.00 DOS | `dos/GALKYR.DLL` | 128,004 | `46cd7979d5c902b62ac236edabd888e1ee5333ee462bd5e2868c5d7adb49d77d` | 0 |
| WG 3.00 NT | `nt/GALKYR.DLL` | 77,824 | `5d1163965c8e73e62c5426b7bd93e1e86afea01519af16cb36803624b0995958` | 0 |

DOS: 24 of 24 NE segments, relocations and header equal. NT: header (with its time stamp), CODE, DATA, .idata,
.edata and .reloc equal. The DLLs were not run.

## Build

    python3 build_all.py                          # clean rebuild and check of both, about 2 min; log: BUILD_ALL.LOG
    cd dos && python3 build.py && python3 compare.py
    cd nt  && python3 build.py && python3 compare.py

`build_all.py` first deletes everything but the scripts and `galentl.c`, including the extracted references and the
Wine prefix. It exits 0 only if both are identical.

## Source: the WG 3.00 source CD, not this repository's `SRC/`

`ENTSRCD.ZIP` on the WG 3.00 DOS source CD holds Kyrandia's own 3.00 source: 13 `.c`, 3 `.h`, `GALKYR.MAK` and the
`.MSG` files (under `wgmod/wg312-recovery/older-cd/dos/unpacked/GALENTS/ENTSRC__ENTSRCD.ZIP`). Both DLLs compile
from it in place, unedited. `SRC/` is an earlier revision (copyright 1988-92, `BTVFILE`, no activation check) and
is not used here, so **this repository alone does not build either DLL**.

- One header is not in that archive: `BBSUTILS.H`, from the server source on the same CD.
- The C and the reconstructed `galentl.c` have no `asm`, `__emit__` or register pseudo-variables, and no run of
  three hex bytes. Data is the original typed C. No post-link step.

## DOS

Same recipe as `Fazuul/build/whole-dll`: Borland C++ 5.0 BCC, TASM 4.0, IMPLIB and TLINK 7.1.28.1 (January 1996),
dosbox-staging, options of `GCRULES.MAK` with OS=DOS MODEL=P. `GALENTL.LIB` is Galacticomm's own compiled library.
Reference: `WGDOS/GALENT/GALENT.ZIP` on the WG 3.00 CD, extracted to `dos/ref/`.

**Reconstructed input:** `C0WGDLL.OBJ` is assembled from LLM-written assembly, because Galacticomm's
`bc5\lib\c0phdll.obj` is lost. It is the same object as Fazuul's
(`959d1e6cc70f0b7c10cfc3461109d8a2908623a92d3e404bd52ac58fe929f918`); Fazuul's HANDOFF.md has its origin and tests.
So the DOS build's C is free of assembly, but the build as a whole is not.

## NT

Borland C++ 5.0 (February 1996) BCC32, IMPLIB and TLINK32 1.6.71, with its `C0D32.OBJ`, `CW32MTI.LIB` and
`IMPORT32.LIB`; TLIB from the January 1996 disc. Options of `GCRULES.MAK` with OS=WNT. Headers and DEFs: WG 3.00 NT
source CD. Win32 and `sys/` headers missing from that BC 5.0 copy come from BC 5.01.
Reference: `GALENT.Z` in the "Teleconference - GALETL unknown NT" zip, extracted to `nt/ref/` with `unshieldv3`.

- **Paths:** the private Wine prefix `nt/wineprefix` shows `nt/stage` as `C:\WGDEV`, `C:\WGNT` and `C:\BC5`, because
  BCC32 stack layouts can depend on path length.
- **Time stamp:** TLINK32 stores the link time. It runs under libfaketime at 1996-12-12 14:22:04, the value read from
  the reference's PE header.
- **Message headers** come from the kit's DOS `WGSMSX`; the NT one opens a window.

**Reconstructed input: `nt/galentl.c`.** The NT DLL links `GALENTL.LIB`, the collection's activation check. No NT copy
of the library, and no C source for it, was found. `galentl.c` is LLM-written C from the machine code of the
reference DLL, compiled with the genuine BCC32.

- Public names, their order and the two `#include`s are those recorded in the DOS `GALENTL.LIB`. Static names,
  macros and comments are new.
- Its code and data (635 and 188 bytes) match exactly. That shows it compiles the same, not that the text is
  Galacticomm's.
- The check is kept as shipped: the DLL still needs a valid activation code. NT uses other constants than DOS, so the
  two editions need different codes.

## Known messages and side effects

- `LINK.LOG` has a Wine "Unhandled division by zero" line. TLINK32 still exits 0 and the output is exact; the other
  NT builds here report the same. The cause was not looked into.
- **Six desktop entries outside this folder were overwritten** by the first NT builds (Wine's menu builder):
  `~/.local/share/applications/wine-extension-{chm,crt,hlp,msp,reg,vbs}.desktop` now name `nt/wineprefix`. The
  registry of `~/.wine` lists the same six, so they probably pointed there before. The menu builder is now switched
  off, and the last clean rebuild left them alone. They were not repaired, being outside this folder. To do so:

      sed -i "s#WINEPREFIX=[^\"]*whole-dll-wg3/nt/wineprefix#WINEPREFIX=$HOME/.wine#" \
        ~/.local/share/applications/wine-extension-{chm,crt,hlp,msp,reg,vbs}.desktop

  Icons and the MIME cache under `~/.local/share` were rewritten at the same time.

`SRC/` (`SHA256.TXT` verifies), `build/whole-dll/` and the reference archives were not changed. Nothing was committed.
