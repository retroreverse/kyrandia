/***************************************************************************
 *                                                                         *
 *   GAMUTILS.C                                                            *
 *                                                                         *
 *   Copyright (C) 1990-1993 GALACTICOMM, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   Shared text adventure utility routines.                               *
 *                                                                         *
 *                                            - S. Brinker 2/28/90         *
 *                            6.x Conversion  - E. Bush 3/12/92            *
 ***************************************************************************/

#include "gcomm.h"
#include "majorbbs.h"

void
gi_bagthe(void)
{
     int i;

     for (i=0 ; i < margc-1 ; i++) {
          if (sameas(margv[i],"the")
           || sameas(margv[i],"a")
           || sameas(margv[i],"an")) {
               *margn[i]=' ';
               margc--;
               movmem(&margv[i+1],&margv[i],(margc-i)*sizeof(char *));
               movmem(&margn[i+1],&margn[i],(margc-i)*sizeof(char *));
          }
     }
}

void
bagprep(void)
{
     int i;

     for (i=0 ; i < margc-1 ; i++) {
          if (sameas(margv[i],"at")
           || sameas(margv[i],"to")
           || sameas(margv[i],"into")
           || sameas(margv[i],"through")
           || sameas(margv[i],"in")) {
               *margn[i]=' ';
               margc--;
               movmem(&margv[i+1],&margv[i],(margc-i)*sizeof(char *));
               movmem(&margn[i+1],&margn[i],(margc-i)*sizeof(char *));
          }
     }
}

void
bagwrd(word)
char *word;
{
     int i;

     for (i=0 ; i < margc-1 ; i++) {
          if (sameas(margv[i],word)) {
               *margn[i]=' ';
               margc--;
               movmem(&margv[i+1],&margv[i],(margc-i)*sizeof(char *));
               movmem(&margn[i+1],&margn[i],(margc-i)*sizeof(char *));
          }
     }
}

int
gi_nulrou(void)
{
     return(1);
}

unsigned
txt_rnd(void)
{
     static unsigned seed=3974;

     return((seed=(unsigned)((seed*62891L+871L))&0x7FFF));
}

