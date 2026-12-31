@echo off
rem Native Windows Borland C++ 5.0 (BCC32 + TLINK32) build for MSTKYR.DLL (Worldgroup 3.x NT)
if "%BC5%"=="" set BC5=C:\BC5
if "%WGDEV%"=="" set WGDEV=C:\WGDEV
if not exist obj mkdir obj
if not exist out mkdir out
set CFLAGS=-c -3 -Od -k- -a4 -K -w- -WM -D_RTLDLL -DGCWINNT -DIS30
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRALOC.OBJ ..\KYRALOC.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRANDIA.OBJ ..\KYRANDIA.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRANIM.OBJ ..\KYRANIM.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRCMDS.OBJ ..\KYRCMDS.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRLOCS.OBJ ..\KYRLOCS.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYROBJR.OBJ ..\KYROBJR.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYROBJS.OBJ ..\KYROBJS.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRPROT.OBJ ..\KYRPROT.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRROUS.OBJ ..\KYRROUS.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRSPEL.OBJ ..\KYRSPEL.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRSYSP.OBJ ..\KYRSYSP.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\KYRUTIL.OBJ ..\KYRUTIL.C
if errorlevel 1 exit /b 1
%BC5%\BIN\BCC32 %CFLAGS% -I. -I.. -I%WGDEV%\INC -I%BC5%\INCLUDE -oobj\GAMUTILS.OBJ ..\GAMUTILS.C
if errorlevel 1 exit /b 1
%BC5%\BIN\TLINK32 -V3.10 -Tpd -ap -c -m -s -L%BC5%\LIB %BC5%\LIB\C0D32.OBJ+obj\KYRALOC.OBJ+obj\KYRANDIA.OBJ+obj\KYRANIM.OBJ+obj\KYRCMDS.OBJ+obj\KYRLOCS.OBJ+obj\KYROBJR.OBJ+obj\KYROBJS.OBJ+obj\KYRPROT.OBJ+obj\KYRROUS.OBJ+obj\KYRSPEL.OBJ+obj\KYRSYSP.OBJ+obj\KYRUTIL.OBJ+obj\GAMUTILS.OBJ,out\MSTKYR.DLL,out\MSTKYR.MAP,%BC5%\LIB\CW32MTI.LIB+%BC5%\LIB\IMPORT32.LIB+%WGDEV%\LIB\wgserver.lib+%WGDEV%\LIB\galgsbl.lib,MSTKYR.DEF
if errorlevel 1 exit /b 1
if exist ..\Dist\MSTKYRM.MSG %WGDEV%\BIN\WGSMSX.EXE ..\Dist\MSTKYRM.MSG
if exist ..\Dist\MSTKYRL.MSG %WGDEV%\BIN\WGSMSX.EXE ..\Dist\MSTKYRL.MSG
if exist ..\Dist\MSTKYRS.MSG %WGDEV%\BIN\WGSMSX.EXE ..\Dist\MSTKYRS.MSG
echo Built out\MSTKYR.DLL
