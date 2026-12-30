/***************************************************************************
 *                                                                         *
 *   GENDPK.H                                                              *
 *                                                                         *
 *   Copyright (c) 1994-1996 Galacticomm, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   This is the header file for the generic dynapak database routine      *
 *   suite in GCOMM.LIB.                                                   *
 *                                                                         *
 *                                            - C. Robert   1/17/94        *
 *                                              T. Stryker                 *
 *                                                                         *
 ***************************************************************************/

extern
BTVFILE *gdpbb;                    /* generic dynapak database Btrieve ptr */

struct gdprec {                    /* generic dynapak Btrieve record layout*/
     struct saunam name;           /*   dynapak name                       */
     char value[1];                /*   dynapak value                      */
};

#define GDPBTR      ((struct gdprec *)gdpbb->data)

void opngdp(void);
int  readgdp(int direction,struct saunam *name,unsigned length,void *dest);
void writegdp(struct saunam *name,unsigned length,void *value);
void clsgdp(void);
