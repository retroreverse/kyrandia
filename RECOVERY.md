# The Legend of Kyrandia (GALKYR.DLL) — Provenance & Source Notes

- **Provenance:** Official source code (not a binary reconstruction)
- **Compiler / SDK:** Borland C++ 3.1 / Worldgroup / Major BBS 6.x SDK (`galkyr.mak`)
- **Build Configuration:** Standard Major BBS / Worldgroup DLL rules (`ctdll` / `ltdll`, `wgsimp.lib`, `galgsbl.lib`)

## Source Origin

Original Galacticomm entertainment add-on source tree (`addons/entertainment/kyrandia`), containing all 13 C source files, 6 headers, 3 `.MSG` message files, Btrieve `.BCR` specs, Makefile (`galkyr.mak`), linker script (`galkyr.lnk`), module definition (`galkyr.mdf`), map (`kyrmap.txt`), and walkthrough (`walkthru.txt`).

## Packaging Notes

- All original source files, headers, message files (`.MSG`), Makefiles, linker scripts, and module definitions are preserved under `SRC/`.
- Temporary build outputs (`.OBJ`, `.MAP`, `.EXE`, `.DLL`, `.LIB`), compiled binaries, and local scratch files have been excluded.
- Checksums of all files in `SRC/` are recorded in `SHA256.TXT`.
