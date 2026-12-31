# Release Notes — Kyrandia v7.20 — Worldgroup 3.x NT Build (`MSTKYR.DLL`)

## What's New in This Release

- **Reproducible Worldgroup 3.x NT Build (`nt/`):** Added cross-platform Borland C++ 5.0 (`BCC32` + `TLINK32`) build automation (`nt/build.py`, `nt/BUILD.BAT`, `nt/MSTKYR.DEF`) for upstream `elwynor/mstkyr` v7.20 (AGPL-3.0), compiling all 13 C translation units into `MSTKYR.DLL` (77,824 bytes, exporting `_init__mstkyr` @1) with zero modifications to upstream C source.
- **Freshly Compiled `.MCV` Catalogs:** Compiled `MSTKYRM.MCV`, `MSTKYRL.MCV`, and `MSTKYRS.MCV` from `Dist/MSTKYR*.MSG` using Worldgroup 3.x `WGSMSX.EXE` (verified 100% message-ID parity with `MSTKYR*.H`).
- **Historical Baseline Preserved:** The original Galacticomm `GALKYR.DLL` 7.00/WG2/WG3 byte-exact reconstruction remains preserved on the `byte-exact` branch (`byte-exact-7.2` / `byte-exact-baseline` tags).

## Built-vs-Copied Asset Manifest (`kyrandia-nt-port-nt.zip`)

| File | Origin | Description |
|---|---|---|
| `MSTKYR.DLL` | **Built from source** | Worldgroup 3.x NT 32-bit PE DLL (`BCC32` 5.0 + `TLINK32`, exports `_init__mstkyr` @1) |
| `MSTKYRM.MCV` | **Built from source** | Compiled main message catalog from `Dist/MSTKYRM.MSG` via `WGSMSX.EXE` |
| `MSTKYRL.MCV` | **Built from source** | Compiled location text catalog from `Dist/MSTKYRL.MSG` via `WGSMSX.EXE` |
| `MSTKYRS.MCV` | **Built from source** | Compiled SysOp editor catalog from `Dist/MSTKYRS.MSG` via `WGSMSX.EXE` |
| `MSTKYR.MDF` | **Copied (`Dist/`)** | Worldgroup module definition file |
| `MSTKYRM.MSG` | **Copied (`Dist/`)** | Main message & configuration source |
| `MSTKYRL.MSG` | **Copied (`Dist/`)** | Location descriptions message source |
| `MSTKYRS.MSG` | **Copied (`Dist/`)** | SysOp editor message source |
| `MSTKYR.DAT` | **Copied (`Dist/`)** | Initial Btrieve player/game database |
| `MSTKYR.LCS` | **Copied (`Dist/`)** | Kyrandia world location data |
| `MSTKYR.VIR` | **Copied (`Dist/`)** | Worldgroup virtual data file |
| `MSTKYR.BCR` | **Copied (repo root)** | Btrieve database creation specification |
| `MSTKYR.USR` | **Copied (`Dist/`)** | Online user manual |
| `MSTKYR.DOC` | **Copied (`Dist/`)** | Module documentation |
| `FILE_ID.DIZ` | **Copied (`Dist/`)** | Archive description |
| `FILE_ID.W32` | **Copied (`Dist/`)** | Win32 archive description |
| `LICENSE.txt` | **Copied (`Dist/`)** | AGPL v3 license with upstream additional terms |
| `CONTRIBUTING.txt` | **Copied (`Dist/`)** | Upstream contributor guidelines |
| `RELEASE_NOTES.md` | **Added** | This changelog and asset manifest |

## Sysop Installation (Worldgroup 3.x NT)

1. Shut down the Worldgroup server and back up any existing `MSTKYR.*` (or legacy `ELWKYR.*` / `GALKYR.*`) `.DLL`, `.MSG`/`.MCV`, `.DAT`, and `.LCS` files.
2. Unzip `kyrandia-nt-port-nt.zip` into your Worldgroup 3.x NT server directory.
3. Add Kyrandia (`MSTKYR`) to your menu tree and configure options in `MSTKYRM.MSG` / `CNF` as desired.
4. Start Worldgroup.
5. To reproduce the original Galacticomm `GALKYR.DLL` byte-exact baseline, check out the `byte-exact` branch in this repository.
