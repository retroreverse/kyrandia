/***************************************************************************
 *                                                                         *
 *   GALENTL.C                                                             *
 *                                                                         *
 *   Entertainment Collection activation check, linked into every game of  *
 *   the collection as GALENTL.LIB.                                        *
 *                                                                         *
 *   LLM-RESTORED: Galacticomm's galentl.c is lost.  This is written from  *
 *   the machine code of GALKYR.DLL (Worldgroup 3.00 NT).  Public names,   *
 *   their order and the #include list are those of the DOS GALENTL.LIB on *
 *   the Worldgroup 3.00 source CD; static names and comments are new.     *
 *                                                                         *
 ***************************************************************************/

#include "gcomm.h"
#include "majorbbs.h"

#define ENTNAM "Entertainment Collection"
#define ENTBAD "GALENT: Invalid Activation Code"

#define ENTMIN 101111112L     /* activation codes are built from at least  */
#define ENTMOD 100000007L     /* modulus for the final multiplier          */

GBOOL entchnini(CHAR *name);
GBOOL fdentval(VOID);
VOID grbltz(VOID);
VOID snafoo(VOID);
VOID ini_rnd(VOID);
INT girnd(INT low,INT high);
VOID fixmargc(VOID);

extern CHAR *actcod;          /* activation code, read by each game        */

static ULONG entadd[3]={      /* added in turn until ENTMIN is reached     */
     7546739L,
     3187890L,
     1927354L
};
static ULONG entmul=29L;      /* scales registration number for multiplier */
static USHORT fdectr=0;       /* calls to fdentval()                       */
static USHORT grbctr=0;       /* calls to grbltz()                         */
static USHORT snactr=0;       /* calls to snafoo()                         */
static USHORT girctr=0;       /* calls to girnd()                          */

static GBOOL
entok(VOID)                        /* is the activation code right?        */
{
     INT i;
     ULONG code;
     ULONG mult;

     i=0;
     code=atol(bturno);
     mult=code*entmul%ENTMOD%9+1;
     code/=2;
     do {
          i++;
          code+=entadd[i%3];
     } while (code < ENTMIN);
     return(atol(actcod) == code*mult);
}

#define ENTCHK()                             \
     if (!entok()) {                         \
          entchnini(ENTNAM);                 \
          catastro(ENTBAD);                  \
          while (!entok()) {                 \
          }                                  \
     }

GBOOL
entchnini(                         /* check activation at start-up         */
CHAR *name)
{
     GBOOL ok;

     if (!(ok=entok())) {
          shocst(spr("%s NOT ACTIVE!",name),
                 "Incorrect or missing activation code");
     }
     return(ok);
}

GBOOL
fdentval(VOID)                     /* always TRUE; checks every 97th call  */
{
     if (fdectr++%97 == 0) {
          ENTCHK();
     }
     return(TRUE);
}

VOID
grbltz(VOID)                       /* rstrin(); checks every 37th call     */
{
     if (grbctr++%37 == 0) {
          ENTCHK();
     }
     rstrin();
}

VOID
snafoo(VOID)                       /* rstmbk(); checks every 37th call     */
{
     if (snactr++%37 == 0) {
          ENTCHK();
     }
     rstmbk();
}

VOID
ini_rnd(VOID)                      /* seed random number generator         */
{
     ENTCHK();
     srand((UINT)time(NULL));
}

INT
girnd(                             /* random number, moved up by low if    */
INT low,                           /*   it came out below low              */
INT high)
{
     INT num;

     if (girctr++%67 == 0) {
          ENTCHK();
     }
     return((num=random(high)) < low ? num+low : num);
}

VOID
fixmargc(VOID)                     /* set margc and margv[] up for start   */
{
     ENTCHK();
     strcpy(input,"A B C D E F G H I J K L M N O P Q R S T U V W X Y Z");
     parsin();
}
