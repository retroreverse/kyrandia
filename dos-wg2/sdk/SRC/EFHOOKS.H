/***************************************************************************
 *                                                                         *
 *   EFHOOKS.H                                                             *
 *                                                                         *
 *   Copyright (c) 1988-1996 Galacticomm, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   E-mail and Forums hooks for customizing certain functions.            *
 *                                                                         *
 *                                                - J. Alvrus 9/1/94       *
 *                                                                         *
 ***************************************************************************/

typedef void (*quotfunc)(struct message *,char *,unsigned);
typedef char *(*ccadfunc)(char *,char *,char *);

quotfunc                           /*   old message quoter                 */
setquoter(                         /* set message quoter function          */
quotfunc newquoter);               /*   new message quoter                 */

ccadfunc                           /*   old cc: list adder                 */
setccadder(                        /* set add-cc:-list function            */
ccadfunc newccadder);              /*   new cc: list adder                 */
