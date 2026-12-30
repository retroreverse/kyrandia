@echo off
path b:\bin
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRALOC.C > KYRALOC.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRANDIA.C > KYRANDIA.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRANIM.C > KYRANIM.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRCMDS.C > KYRCMDS.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRLOCS.C > KYRLOCS.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYROBJR.C > KYROBJR.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYROBJS.C > KYROBJS.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRPROT.C > KYRPROT.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRROUS.C > KYRROUS.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRSPEL.C > KYRSPEL.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRSYSP.C > KYRSYSP.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\KYRUTIL.C > KYRUTIL.LOG
b:\bin\bcc @s:\MAKDLL.CFG @INC.CFG m:\GAMUTILS.C > GAMUTILS.LOG
b:\bin\tlink @BUILD.LNK > LINK.LOG
if errorlevel 1 goto failed
echo 0 > LINK.RC
goto done
:failed
echo 1 > LINK.RC
:done
exit
