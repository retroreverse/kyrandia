# The Legend of Kyrandia (Official Galacticomm Source) (`GALKYR.DLL`)

Unified MajorBBS / Worldgroup source repository (DOS + NT + support utilities).

## Status Summary

| Field | Value |
|---|---|
| **Module / Game** | The Legend of Kyrandia (Official Galacticomm Source) |
| **DLL / Binary ID(s)** | `GALKYR.DLL` |
| **Version(s)** | 7.00 / WG2 / WG3 (DOS & NT) |
| **DOS Platform** | Yes (BC++ 3.1/4.52/5.0 NE16) |
| **NT Platform** | Yes (BC++ 5.0 PE32) |
| **DOS Byte-Exact** | Whole-DLL Exact (7.00, WG2, WG3 — all `cmp -s` exit 0) |
| **NT Byte-Exact** | Whole-DLL Exact (WG3 NT — `cmp -s` exit 0) |
| **Humanization** | Official Source (no humanization needed) |
| **Source Unification** | `main` based directly on official [`elwynor/mstkyr`](https://github.com/elwynor/mstkyr) (`src/`); byte-exact reconstruction preserved on branch `byte-exact` (tag `byte-exact`) |
| **Support Utilities** | None |

## Follow-Up Sweep Notes

- Official Galacticomm source code (copyright retained verbatim in source headers; no humanization needed).

## Build & Verification

```bash
python3 build.py                 # build & verify all targets (DOS, NT, utils)
python3 build.py --target dos    # DOS only (or BUILD_TARGET=dos)
python3 build.py --target nt     # NT only  (or BUILD_TARGET=nt)
python3 build.py --target utils  # support utilities only
```

Original per-target handoff and recovery notes are preserved in `dos/`, `nt/`, `utils/`, or `docs/`.

## Known Original Bugs & DOS/NT Divergences (For Future Light-Patch Pass)

> Kept verbatim in this repository to preserve byte-exactness (`cmp -s` exit 0). Planned for cleanup in a future light-patch branch.

- **Obsidian DOS vs. NT Audit Findings (P0/P1/P2):**
  - **P0 (NT `K2`/`K3`):** Stock 7.00 NT build crashes host on entry transmit (state 0) and empty input (state 1) — fixed in Elwynor 7.20 (`mstkyr`).
  - **P1 (`K1`/`K4`/`K8`):** Native 32-bit DB layout conflicts with `.BCR` schemas; `spl033` wrong spell effect text & missing arg; `kyraedit` capacity prompt edits inventory instead of capacity.
- **Upstream GitHub Release:** `main` is based directly on [`elwynor/mstkyr`](https://github.com/elwynor/mstkyr) with its official license preserved; byte-exact baseline is on branch `byte-exact` (tag `byte-exact`), and the diff is saved in `patches/elwynor-mstkyr.diff`.
- **Documented match-only forms, quirks & divergences (from original handoff/recovery docs):**
  - *Build:*
    - The three `.msg` files in `SRC/` are also the NT revision (for example `GIVCRD` defaults to NO, yellow
    - `research/entpack-620` rebuilt this DLL earlier from the 6.22 source archive; this build is the
  - *Build:*
    - Files: `prepare.py` (inputs), `dos.py` (DOSBox), `build.py`, `compare.py` and `ne.py` (comparison).

