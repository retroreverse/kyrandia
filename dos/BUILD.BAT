@echo off
rem Native DOS build script for kyrandia (GALKYR.DLL)
rem No Python required. Override tool paths via environment variables:
rem   set BC_DIR=C:\BC31
rem   set WG_INC=C:\WGSDEV\INC
rem   set WG_LIB=C:\WGSDEV\LIB
rem   set PHAR_DIR=C:\PHARLAP

if "%BC_DIR%"=="" set BC_DIR=C:\BC31
if "%WG_INC%"=="" set WG_INC=C:\WGSDEV\INC
if "%WG_LIB%"=="" set WG_LIB=C:\WGSDEV\LIB
if "%PHAR_DIR%"=="" set PHAR_DIR=C:\PHARLAP

if not exist obj mkdir obj
if not exist out mkdir out

echo Building DOS target GALKYR.DLL using %BC_DIR%\BIN\BCC.EXE ...
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyraloc.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrandia.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyranim.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrcmds.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrlocs.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrobjr.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrobjs.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrprot.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrrous.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrspel.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrsysp.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\kyrutil.c
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\gamutils.c
if errorlevel 1 goto fail

echo Generating TLINK response file obj\link.rsp ...
echo /Tw /c /C /m /n + > obj\link.rsp
echo obj\kyraloc.obj + >> obj\link.rsp
echo obj\kyrandia.obj + >> obj\link.rsp
echo obj\kyranim.obj + >> obj\link.rsp
echo obj\kyrcmds.obj + >> obj\link.rsp
echo obj\kyrlocs.obj + >> obj\link.rsp
echo obj\kyrobjr.obj + >> obj\link.rsp
echo obj\kyrobjs.obj + >> obj\link.rsp
echo obj\kyrprot.obj + >> obj\link.rsp
echo obj\kyrrous.obj + >> obj\link.rsp
echo obj\kyrspel.obj + >> obj\link.rsp
echo obj\kyrsysp.obj + >> obj\link.rsp
echo obj\kyrutil.obj + >> obj\link.rsp
echo obj\gamutils.obj + >> obj\link.rsp
echo , out\GALKYR.DLL, out\GALKYR.map, %WG_LIB%\wgserver.lib %WG_LIB%\galgsbl.lib %BC_DIR%\LIB\cl.lib >> obj\link.rsp
%BC_DIR%\BIN\TLINK.EXE @obj\link.rsp
if errorlevel 1 goto fail
echo SUCCESS: Built out\GALKYR.DLL
goto end

:fail
echo ERROR: DOS build of GALKYR.DLL failed.
exit /b 1

:end
