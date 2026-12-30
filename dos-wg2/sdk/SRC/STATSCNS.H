/***************************************************************************
 *                                                                         *
 *   STATSCNS.H                                                            *
 *                                                                         *
 *   Copyright (c) 1992-1996 Galacticomm, Inc.        All Rights Reserved. *
 *                                                                         *
 *   This is the header to be included in any statistic screen handlers.   *
 *                                                                         *
 *                                               - Chris Robert 02/28/92   *
 *                                                                         *
 ***************************************************************************/

struct statsc {                    /* statistic screen interface structure */
     char *name;                   /*   name of statistic screen           */
     char *filnam;                 /*   file name to get screen from       */
     void (*inirou)();             /*   initialize (fill-in) routine       */
     unsigned (*keyhit)(unsigned scncod);    /*   key hit handler routine  */
     void (*occrou)();             /*   occasional update (every 60 secs)  */
     void (*cycrou)();             /*   once-per-cycle routine             */
     void (*finrou)();             /*   take down screen routine           */
};

extern
int stahdl;                        /* screen handle to pass to actvscn()   */

void inidst(void);
void register_stascn(struct statsc *stascn);

