@echo off
path b:\bin;i:\bin
WGSMSX GALKYRL.MSG nul GALKYRL.H >> MSX.LOG
WGSMSX GALKYRM.MSG nul GALKYRM.H >> MSX.LOG
WGSMSX GALKYRS.MSG nul GALKYRS.H >> MSX.LOG
WGSMSX GALENTL.MSG nul GALENTL.H >> MSX.LOG
b:\bin\bcc @INC.CFG m:\kyraloc.c > kyraloc.LOG
b:\bin\bcc @INC.CFG m:\kyrandia.c > kyrandia.LOG
b:\bin\bcc @INC.CFG m:\kyranim.c > kyranim.LOG
b:\bin\bcc @INC.CFG m:\kyrcmds.c > kyrcmds.LOG
b:\bin\bcc @INC.CFG m:\kyrlocs.c > kyrlocs.LOG
b:\bin\bcc @INC.CFG m:\kyrobjr.c > kyrobjr.LOG
b:\bin\bcc @INC.CFG m:\kyrobjs.c > kyrobjs.LOG
b:\bin\bcc @INC.CFG m:\kyrprot.c > kyrprot.LOG
b:\bin\bcc @INC.CFG m:\kyrrous.c > kyrrous.LOG
b:\bin\bcc @INC.CFG m:\kyrspel.c > kyrspel.LOG
b:\bin\bcc @INC.CFG m:\kyrsysp.c > kyrsysp.LOG
b:\bin\bcc @INC.CFG m:\kyrutil.c > kyrutil.LOG
b:\bin\bcc @INC.CFG m:\gamutils.c > gamutils.LOG
i:\bin\implib WGSERVER.LIB WGSERVER.DEF >> IMPLIB.LOG
i:\bin\implib GALGSBL.LIB GALGSBL.DEF >> IMPLIB.LOG
b:\bin\tasm /m2 C0WGDLL.ASM > TASM.LOG
i:\bin\tlink @BUILD.LNK > LINK.LOG
if errorlevel 1 goto failed
echo 0 > LINK.RC
goto done
:failed
echo 1 > LINK.RC
:done
exit
