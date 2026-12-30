"""Paths and options for the Worldgroup 3.00 NT build of GALKYR.DLL."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEDOS = Path.home().joinpath('agent/dedos')
WG = Path.home().joinpath('agent/wgmod/wg312-recovery')
ENT = WG / 'older-cd/dos/unpacked/GALENTS/ENTSRC__ENTSRCD.ZIP'       # WG 3.00 source CD, Entertainment Collection
NTKIT = WG / 'older-cd/unpacked/source'                              # WG 3.00 source CD, NT server
INC = NTKIT / 'SRC__INCWNT.Z/inc'
WGSRC = NTKIT / 'SRC__SRCWNT2.Z/wgsrc'
DEFS = NTKIT / 'SRC__DLIBWNT.Z/dlib'
WGSMSX = WG / 'older-cd/dos/unpacked/GALSRC/SRC__TOOLSDOS.ZIP/WGTOOLS/WGSMSX.EXE'
BC50 = DEDOS / 'research/wg310-nt/dlls/toolchain/BC50'               # Borland C++ 5.0, February 1996
INC501 = DEDOS / 'research/wg310-nt/dlls/toolchain/INC501'           # Win32 and sys/ headers missing from BC50
TLIBDIR = DEDOS / 'research/elwynor-rebuilds/toolchains/borland-5.0-jan96-dod/BC5'
FAKETIME = DEDOS / 'research/elwynor-rebuilds/ezedmpst/classic/EZEDMPST/libfaketime.so.1'

# Installer payload GALENT.Z of the reference archive, unpacked by an earlier job; checked by hash.
REFZIP = Path.home().joinpath('Claude/ibw/bbs/software/MAJORBBS-WORLDGROUP/2 Modules/Vendor Bundles/'
              'Galacticomm add-on packs & updates/Teleconference - GALETL unknown NT.zip')
UNSHIELD = WG / 'older-cd/unshieldv3'
SHA = '5d1163965c8e73e62c5426b7bd93e1e86afea01519af16cb36803624b0995958'
LINKTIME = '1996-12-12 14:22:04'                                     # packed DOS date and time in the PE header

# OBJFILES order in ENTSRC/GALKYR.MAK
OBJECTS = ['kyraloc', 'kyrandia', 'kyranim', 'kyrcmds', 'kyrlocs', 'kyrobjr', 'kyrobjs', 'kyrprot', 'kyrrous',
           'kyrspel', 'kyrsysp', 'kyrutil', 'gamutils']
MESSAGES = ['GALKYRL', 'GALKYRM', 'GALKYRS', 'GALENTL']
# GCRULES.MAK, OS=WNT: CC, INCCMD, INCCMD1, CFIG; LINKDLL
CFLAGS = ['-tWM', r'-IC:\WGDEV\inc\WNT;C:\WGDEV\inc;C:\WGDEV\msg\WNT;C:\WGDEV\wgsrc\WNT',
          r'-IC:\WGDEV\wgsrc;C:\BC5\include', r'-nC:\WGDEV\wntobj',
          *'-3 -DGCWINNT -D_RTLDLL -d -K -c -k- -N- -a8 -g1 -Ob -Oe -Ot -Ol -Oc -Z -Om '
           '-wcln -w-sig -wucp -wpin -wdef -wnod -wuse -wamp'.split()]
LFLAGS = '-m -n -s -Tpd -c -w-inq'
