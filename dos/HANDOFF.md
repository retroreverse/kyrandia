# The Legend of Kyrandia 7.00 / build/whole-dll — HANDOFF (2026-12-22)

**Status: COMPLETE. `GALKYR.DLL` is byte-identical to the original DOS DLL.**

## Build

    cd reconstructions/forgejo-staging/Kyrandia/build/whole-dll
    python3 build.py        # prepare.py -> RUN.BAT under headless dosbox-staging -> GALKYR.DLL (about 10 s)
    python3 compare.py      # NE segment diff; exit 0 only if identical
    cmp -s /home/retroreverse/agent/dedos/research/entpack-620/ref/e622/GALKYR.DLL GALKYR.DLL

This repository holds no reference DLL. The one above is the DLL shipped in the Major BBS Entertainment
Edition 6.20 and 6.22 (`GALETL.ZIP`, same bytes in both archives: `ref/ENTPACK.ZIP`, `ref/entmbbs.zip`).
`prepare.py` stops if its hash changes.

Toolchain: Borland C++ 3.1 BCC and TLINK 5.1 (`research/mbbs-62-td/toolchain/BC31`), Phar Lap `c0phdll`
and `phapi` (`toolchain/RUN286`), Major BBS 6.21f SDK (`research/nas-sources/scratch/dodmdev`: headers
and `MAKDLL.CFG` in `INSTALLA`; `GALIMP.LIB`, `GSBLIMP.LIB`, `NODEF.DEF` in `INSTALLB`).
Compiler options are the SDK's `MAKDLL.CFG`, unchanged. Link order and options are those of
`SRC/galkyr.lnk`, except that a MAP is written instead of `nul`.

## Result (last build)

- `cmp -s` exit 0; 124,053 bytes; SHA-256
  `9e5bc5992c04c9f48c6070bc63bdf88a304a507ef03e5e01b04b5152a35cad57` (reference and built).
- 22 of 22 NE segments (7 code, 15 data including the empty stack segment): 0 differing bytes,
  relocation sets equal; header and NE tables 0 differing bytes.
- 13 objects, 0 errors, 0 warnings; no TLINK warnings.
- No `asm`, `__emit__` or register pseudo-variables in `SRC/`; no post-link step.

## Source and data

All 13 `.c` files are compiled in place from `SRC/`, with the message headers `galkyr[lms].h` as they
stand there. Nothing in `SRC/` was changed (`SHA256.TXT` verifies).

One derived file: **`KYRANDIA.H`**, written by `prepare.py` from `SRC/kyrandia.h`. The repository's
source is the later Worldgroup NT revision, whose header declares `extern FILE *kbb;` while `kyrandia.c`
defines `BTVFILE *kbb;`. BCC rejects that ("Type mismatch in redeclaration of 'kbb'"; confirmed by
building without the derived header). `KYRANDIA.H` restores `extern BTVFILE *kbb;`, which is what the
Major BBS 6.22 header says, and changes nothing else. So `SRC/` alone does not build the DOS DLL as is.

The other NT edit in the C, in `kyraloc.c` (`#define GCWINNT 1`, `STATIC` spelled `static`), has no
effect here: the 6.21f headers do not test `GCWINNT` and define `STATIC` as `static`.

The data was already typed C in the original source, so no data units had to be written. Each object
carries its own far-data segment (8 to 20): `gmobjs[]` (`struct gamobj`) in `kyrobjs.c`, `spells[]`
(`struct spell`) in `kyrspel.c`, the command tables in `kyrcmds.c`, and so on. Segments 21 and 22 and
the first 1A8h bytes of segment 1 come from Phar Lap's `c0phdll`, not from C in this repository.

## Files

- `prepare.py` writes `KYRANDIA.H`, `BUILD.LNK`, `INC.CFG`, `RUN.BAT`; `dos.py` runs DOSBox; `build.py` drives both.
- `compare.py`, `ne.py`: segment and relocation comparison.

## Notes

- A second DOS `GALKYR.DLL` exists, from the Worldgroup 2 Entertainment Edition (SHA-256 `ffe54e47...`,
  `research/etele-wg2/ref/galetl`). It is a different edition and is not this target.
- The three `.msg` files in `SRC/` are also the NT revision (for example `GIVCRD` defaults to NO, yellow
  instead of green text). They are run-time files and do not enter the DLL; use the 6.22 `.MSG` files
  when running the DOS module.
- `research/entpack-620` rebuilt this DLL earlier from the 6.22 source archive; this build is the
  first from this repository's own `SRC/`.

Not committed (by instruction). `SRC/` and the reference DLL were only read.
