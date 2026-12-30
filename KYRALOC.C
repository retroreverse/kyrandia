/***************************************************************************
 *                                                                         *
 *   KYRANDIA, Fantasy-world of Legends                     Version 7.00   *
 *                                                                         *
 *   Copyright (C) 1988-1992 GALACTICOMM, Inc.    All Rights Reserved.     *
 *                                                                         *
 *   KYRALOC.C (DYNALOC.C) - Dynamic allocation routines                   *
 *                                                                         *
 *   Designed/Programmed by: Scott Brinker & Richard Skurnick   03/18/88   *
 *                                      6.0 Conversion - E. Bush 3/12/92   *
 ***************************************************************************/
#define GCWINNT 1
#include "gcomm.h"
#include "majorbbs.h"
#include "kyrandia.h"

static
char *kgtaln(void);

#define LINSIZ 80


static
char klbuf[80],*khbuf;
static
FILE *klfp;

static
char *
kgtaln(void)                       /* get a line of text from a file       */
{
     char *retval;

     retval=fgets(klbuf,LINSIZ,klfp);
     return(retval);
}

void
creatl(locfil)                     /* create location table from file      */
char *locfil;
{
     int locno;
     int siz,i,jnk;
     int gi_north,gi_east,gi_south,gi_west;
     int obidx1,obidx2,obidx3,obidx4,obidx5,obidx6;

     usrnum=-1;
     if ((klfp=fopen(locfil,FOPRA)) == NULL) {
          catastro("ERROR OPENING \"%s\"",locfil);
     }
     gmlocs=(struct gamloc *)alcmem(siz=NGLOCS*sizeof(struct gamloc));
     setmem(gmlocs,siz,0);
     for (i=0 ; i < NGLOCS ; i++) {
          kgtaln();
          sscanf(&klbuf[0],"Location#: %d\n",&locno);
          if (locno >= NGLOCS || locno < 0) {
               fclose(klfp);
               catastro("LOCATION# %d OUT OF RANGE IN \"%s\"!",locno,locfil);
          }
          khbuf=kgtaln();
          khbuf+=11;
          siz=strlen(khbuf)-1;
          khbuf[siz]='\0';
          strcpy(gmlocs[locno].brfdes,khbuf);
          khbuf-=11;
          khbuf=kgtaln();
          khbuf+=11;
          siz=strlen(khbuf)-1;
          khbuf[siz]='\0';
          strcpy(gmlocs[locno].objlds,khbuf);
          khbuf-=11;
          kgtaln();
          sscanf(&klbuf[0],"# of Objs: %d\n",&jnk);
          gmlocs[locno].nlobjs=jnk;
          kgtaln();
          sscanf(&klbuf[0],"Objs' Idx: %d,%d,%d,%d,%d,%d\n",
               &obidx1,&obidx2,&obidx3,&obidx4,&obidx5,&obidx6);
          gmlocs[locno].lcobjs[0]=&gmobjs[obidx1];
          gmlocs[locno].lcobjs[1]=&gmobjs[obidx2];
          gmlocs[locno].lcobjs[2]=&gmobjs[obidx3];
          gmlocs[locno].lcobjs[3]=&gmobjs[obidx4];
          gmlocs[locno].lcobjs[4]=&gmobjs[obidx5];
          gmlocs[locno].lcobjs[5]=&gmobjs[obidx6];
          kgtaln();
          sscanf(&klbuf[0],"N:%d S:%d E:%d W:%d\n",
               &gi_north,&gi_south,&gi_east,&gi_west);
          gmlocs[locno].gi_north=gi_north;
          gmlocs[locno].gi_south=gi_south;
          gmlocs[locno].gi_east=gi_east;
          gmlocs[locno].gi_west=gi_west;
          kgtaln();
     }
     fclose(klfp);
}
