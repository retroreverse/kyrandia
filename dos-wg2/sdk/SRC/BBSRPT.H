/***************************************************************************
 *                                                                         *
 *   BBSRPT.H                                                              *
 *                                                                         *
 *   Copyright (c) 1992-1996 Galacticomm, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   Worldgroup Offline Report Utility header file.                        *
 *                                                                         *
 *                                                     E. Bush  2/17/92    *
 *                                                                         *
 ***************************************************************************/

/*:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:*/
/*: REPORT: Macro Definitions                                             :*/
/*:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:*/

STATIC void mnmenu (void);
STATIC void endprg (void);
STATIC void acclbl (void);
STATIC int myvalid (int c, char *stg);
STATIC int cisazp (char *stg);
STATIC int pcmtch (char *input, char *picstg);
int cmtch (char c, char pc);
int efflen (char *stg);
void refmt (char *stg, char *rts);
int alblank (char *stg);
void accusr (void);
void foracs (void);
void prtqsc (void);
int procqsc (void);
void prtleg (void);
void prtdln (void);
int rdautl (unsigned forum);
int fndakey (char *lock, char *keylist);
void loknky (void);
STATIC void dspkey (char *keyr, int ring);
STATIC int getkey (char *uid);
void remacs (void);
void prtrsy (void);
void procrsy (void);
void prtlst (void);
int anyaxs (void);
int axs4op (int op);
void usrcls (void);
void swtch (void);
char *fgvchk (void);
void forqsc (void);
void cycqsc (void);
int prcusrs (unsigned forum);
void prtshdr (unsigned forum);
void audscn (void);
void audmenu (void);
void audumenu (void);
void auddat1 (void);
void auddat2 (void);
void setscn (char *stg1, char *stg2, char *desc, int addcrd);
void pwhere (void);
void foward (void);
int fwdchk (int c, char *stg);
void audprtmnu (void);
void audprtumnu (void);
void strsch (void);
void eofrpt (int abt);
void norecs (void);
long scncrd (char *stg);
void prtcen (int y, char *stg);
int finup (void);
void finup2 (void);
void getuid (void);
STATIC int agetstr (void);
STATIC int valsch (int c);
int stgsbs (char *stg1, char *stg2, int cas);
int whrout (void);
int getfil (void);
int valfil (int c);
void draw (int cleanup);
void newpos (char ch, int cleanup);
int getdat (void);
int chkdate (char *stg);
int cancel (void);
void baddat (void);
void endrpt (void);
void shtdwn (void);
void initgme (void);
void closgme (void);

#define home() locate(01,01)       /* where to hide the cursor             */

#define DATESIZ      9             /* Search Date Size                     */
#define RETKEY      13             /* Return key scan code                 */
#define ESCKEY      27             /* Escape key scan code                 */

#define NUMSCN       7             /* number of screen files for asm's     */

#define STGSIZ      40             /* Search String Size                   */
#define SCHSTG      35             /* Random Search String Size            */
#define NAMESIZ     40             /* Output file name size                */
#define CTRLS       19             /* Ctrl-S scan code                     */

/*:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:*/
/*: AUDSCAN: State Definitions                                            :*/
/*:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:-:*/

#define MNMENU  1
#define ACCLBL  2
#define ACCUSR  3
#define FORACS  4
#define LOKNKY  5
#define REMACS  6
#define ENDPRG  7
#define USRCLS  8
#define FORQSC  9
#define AUDSCN 10

/* audscan area sub states */
#define AUDMENU     1
#define AUDPRTMNU   2
#define AUDPWHERE2  3
#define AUDWHERE2   4
#define AUDFOWARD   5
#define AUDGETUID   6
#define AUDGETDAT1  7
#define AUDGETDAT2  8
#define AUDSTRSCH   9
#define AUDCNTSCH   10
#define AUDUMENU    11
#define AUDPRTUMNU  12
