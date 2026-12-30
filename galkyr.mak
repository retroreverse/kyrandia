###############################################################################
#####    This Makefile generates the GALKYR.DLL for the Kyrandia Add-on   #####
###############################################################################

.autodepend
#.silent
.path.c=\wgdev\my
.path.h=\wgdev\inc
.path.dll=\wgdev
.path.msg=\wgdev
.path.obj=\wgdev\phobj

galkyr.dll: \
     galkyrl.h      galkyrm.h      galkyrs.h                               \
     kyraloc.obj    kyrandia.obj   kyranim.obj    kyrcmds.obj              \
     kyrlocs.obj    kyrobjr.obj    kyrobjs.obj    kyrprot.obj              \
     kyrrous.obj    kyrspel.obj    kyrsysp.obj    kyrutil.obj              \
     gamutils.obj                                                          \
     \wgdev\lib\wgsimp.lib        \wgdev\lib\msvc\galgsbl.lib                 \
      \wgdev\lib\nodef.def
     ltdll galkyr
# \run286\bc3\lib\phapi.lib   \wgdev\lib\nodef.def

###############################################################################
#####                 Build Objects For GALKYR DLL                        #####
###############################################################################

kyraloc.obj: kyraloc.c
     ctdll kyraloc.c
     #bcc32 -I\wgdev\inc kyraloc.c

kyrandia.obj: kyrandia.c
     ctdll kyrandia

kyranim.obj: kyranim.c
     ctdll kyranim

kyrcmds.obj: kyrcmds.c
     ctdll kyrcmds

kyrlocs.obj: kyrlocs.c
     ctdll kyrlocs

kyrobjr.obj: kyrobjr.c
     ctdll kyrobjr

kyrobjs.obj: kyrobjs.c
     ctdll kyrobjs

kyrprot.obj: kyrprot.c
     ctdll kyrprot

kyrrous.obj: kyrrous.c
     ctdll kyrrous

kyrspel.obj: kyrspel.c
     ctdll kyrspel

kyrsysp.obj: kyrsysp.c
     ctdll kyrsysp

kyrutil.obj: kyrutil.c
     ctdll kyrutil

gamutils.obj: gamutils.c
     ctdll gamutils

###############################################################################
#####               Generate Headers for Compilation                      #####
###############################################################################

galkyrl.h: galkyrl.msg
     cd \wgdev
     wgsmsx galkyrl -osrc
     cd \wgdev\my

galkyrm.h: galkyrm.msg
     cd \wgdev
     wgsmsx galkyrm -osrc
     cd \wgdev\my

galkyrs.h: galkyrs.msg
     cd \wgdev
     wgsmsx galkyrs -osrc
     cd \wgdev\my

