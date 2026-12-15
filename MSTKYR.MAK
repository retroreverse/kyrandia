###############################################################################
#####               This makefile generates MSTKYR.DLL                    #####
###############################################################################
!include $(WGDEV)\src\gcrules.mak

VIRDIR = .\GCVIRDAT

# for ASM output
#PARSEOPTS = $(PARSEOPTS) -DIS30 -S
PARSEOPTS = $(PARSEOPTS) -DIS30

DEFILE =

!if $(OS) == WG2
DLLLIB = $(DLLLIB) $(BORLAND)\lib\mathh.lib ${DOSEXT}\bc4\lib\phapi.lib
MATHDLL = $(DOSEXT)\bc4\lib\fpdmy
DEFILE = $(WGLIBDIR)\mathdef.def
!endif

VIRFILES =          \
     GCVIRDAT\mstkyr.vir

DLLLIB =            \
     $(DLLLIB)      \
     wgserver.lib   \
     galgsbl.lib

OBJFILES =          \
     ${TEMPDIR}\kyraloc.obj    \
     ${TEMPDIR}\kyrandia.obj   \
     ${TEMPDIR}\kyranim.obj    \
     ${TEMPDIR}\kyrcmds.obj    \
     ${TEMPDIR}\kyrlocs.obj    \
     ${TEMPDIR}\kyrobjr.obj    \
     ${TEMPDIR}\kyrobjs.obj    \
     ${TEMPDIR}\kyrprot.obj    \
     ${TEMPDIR}\kyrrous.obj    \
     ${TEMPDIR}\kyrspel.obj    \
     ${TEMPDIR}\kyrsysp.obj    \
     ${TEMPDIR}\kyrutil.obj    \
     ${TEMPDIR}\gamutils.obj

mstkyr.dll:         \
     $(GCBUILD)     \
     $(OBJFILES)    \
     $(DLLLIB)      \
     $(DEFILE)      \
     $(VIRFILES)
     $(LINK) $(LIBCMD) @&&|
$(PRODLL) ${MATHDLL} $(OBJFILES)
$(RUNDIR)\$&
$(RUNDIR)\$&
$(DLLLIB) $(LINKDLL)
$(DEFILE)
|
