/***************************************************************************
 *                                                                         *
 *   GMEOFF.H                                                              *
 *                                                                         *
 *   Copyright (c) 1994-1996 Galacticomm, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   This file contains declarations for variables and functions necessary *
 *   to use the GME in offline utilities.                                  *
 *                                                                         *
 *                                           - J. Alvrus   11/30/94        *
 *                                                                         *
 ***************************************************************************/

#define iniogme init__galme        /* initialize offline GME               */

void
clsogme(                           /* close down offline GME               */
BOOL updfors);                     /*   update all the Forums on disk?     */
