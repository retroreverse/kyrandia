# Kyrandia, Worldgroup 2 DOS (February 1996) / build/whole-dll-wg2: HANDOFF (2026-12-22)

**Status: COMPLETE. `GALKYR.DLL` is byte-identical to the original** (`cmp -s` exit 0, from a clean rebuild).
The DLL was not run.

| | bytes | SHA-256 |
|---|---:|---|
| original (`ref/GALKYR.DLL`) and built (`GALKYR.DLL`) | 125,589 | `ffe54e47222970d3e9739145cfbeae9645ab6a3c16bdbfd3dfa7a79e9daa5638` |

- 22 of 22 NE segments (7 code, 15 data): 0 differing bytes, relocation sets equal; header and NE tables equal.
- 13 objects, 0 errors, 0 warnings; no TLINK warnings.

## Build

    cd reconstructions/forgejo-staging/Kyrandia/build/whole-dll-wg2
    python3 build.py        # deletes all outputs, extracts the inputs, compiles, links (about 20 s)
    python3 compare.py      # NE segment diff; exit 0 only if identical
    cmp -s ref/GALKYR.DLL GALKYR.DLL

`prepare.py` stops if an archive, the reference, BCC, TLINK or a Phar Lap file has an unexpected hash.
Reference: `Teleconference - GALETL 3.0 DOS [275e06].zip` > `ETELE-1.ZIP` > `GALETL.ZIP` > `GALKYR.DLL`.

## Changes from the 1994 build (`build/whole-dll`)

Source: one character. Everything else is the toolchain.

| | 1994 | this build |
|---|---|---|
| Copyright line in `kyrprot.c` | `1988-92` | `1988-95` |
| Compiler, linker | Borland C++ 3.1, TLINK 5.1 | Borland C++ 4.52, TLINK 7.00 |
| Phar Lap `c0phdll`, `phapi` | `RUN286\BC3\LIB` | Phar Lap 286 3.1, `BC4\LIB` |
| Headers, `MAKDLL.CFG`, import libraries | Major BBS 6.21f SDK | Worldgroup 2.00 DOS dev kit |

12 of the 13 `.c` files are compiled in place from `SRC/`, with the message headers `galkyr[lms].h` found there.
Two files are derived by `prepare.py`, each by one exact text replacement:

- **`KYRPROT.C`**: the year above. The Worldgroup 3.00 source has the same `1988-95` line.
- **`KYRANDIA.H`**: `extern BTVFILE *kbb;` in place of the NT port's `FILE *`, as in the 1994 build.

So `SRC/` alone does not build this DLL. Nothing is taken from the Worldgroup 3 build: that source is a later
revision, and its reconstructed start-up object is not needed, because Phar Lap's own `C0PHDLL.OBJ` fits here.

## Toolchain

- BC 4.52 and Phar Lap 286 3.1: `research/etele-wg2/toolchain/{BC45,PHAR312}`, mounted read-only. `BCC.EXE`,
  `TLINK.EXE` and the headers equal those in `bbs.software.worldgroup/bc452.zip`.
- Dev kit: `Worldgroup 2.00 DOS Dev Kit.zip` (`GALDSRC.ZIP`, `GALDSRCE.ZIP`), extracted to `sdk/`. Its files date from
  March and April 1996, after this DLL, but reproduce it exactly.
- Compiler options are the kit's `MAKDLL.CFG`, unchanged. Link order and options are those of `SRC/galkyr.lnk`,
  except that a MAP is written.

## Guardrails

- No `asm`, `__emit__` or register pseudo-variables in the C or headers of this module. The start-up code in segment 1
  is Phar Lap's shipped object.
- No post-link step: TLINK's output is the final file.
- Data is the original typed C; no run of three or more hex bytes.

## Notes

- `research/etele-wg2` rebuilt this DLL earlier from the 6.22 source and identified the compiler and the year change;
  this build uses that recipe. New here: it builds from this repository's `SRC/` and takes the SDK straight from the
  dev kit archive.
- The `.msg` files in `SRC/` are a later revision. Their message numbers match this edition, but to run the module use
  the `.MSG` files from `GALETL.ZIP`.
- Files: `prepare.py` (inputs), `dos.py` (DOSBox), `build.py`, `compare.py` and `ne.py` (comparison).

`SRC/` (`SHA256.TXT` verifies), the other two build folders and the archives were only read. Nothing was committed.
