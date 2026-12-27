// Maplewick: 1000 people, 1 zombie, 100 days.  ./sim seed [log 0/1/2] [dump file with "day hour minutes" lines]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define N 1000
#define MB 80
#define TPM 12                      // ticks per minute (one tick = 5 s)
#define DAY (1440*TPM)
enum {OK, BIT, ZOM};                // health
enum {IN, GO, FLEE, CHASE, POUND, STAND};
static int GW, GH, NB; static uint8_t G[98*69]; static int bdx[MB], bdy[MB]; static char bk[MB][12]; static uint8_t *dirf[MB]; static uint16_t *dst[MB];
static uint64_t rs; static inline uint64_t rn(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; } static inline float U(void){ return (rn()>>40)*(1.f/16777216.f); } static inline int RI(int n){ return rn()%n; }
static const int DX[8]={1,1,0,-1,-1,-1,0,1}, DY[8]={0,1,1,1,0,-1,-1,-1};
typedef struct { float x,y,z; int home,job,b,to,act,h,turn,until,aware,bread,off,visit,imm,tgt,stop,kid,seen; } A; static A a[N];
static int inb[MB][N], nin[MB], posin[N]; static float door[MB], food[MB]; static float stock=7000; static int TT=47; static int CAPM=96; static float GROW=.27f, CP=.005f, Dmul=10, Trest=45, Pin=.00012f, Pout=.10f, Tinc=6, Tvar=15, Pbreak=1.f, Pown=.002f; static int alarm_=0, t, day, cured=0, cureday=0, clog=0; static int letter=0, helpday=0; static FILE *dump; 
static int MILO=0,NINA=1,JUNE=2,PETE=3,WALT=4,GARY=5,MAYOR=6; static const char *nm[]={"Milo","Nina","Doc June","Officer Pete","Walter","Gary","Mayor"}; static int BAK,HOS,SCH,HAL,MAR,POL,BARN,MILL,TOW; static int route[20], rpos;
static void ev(const char*f,int i,int x){ if(clog){ printf("E %d %02d:%02d ",day+1,(t%DAY)/TPM/60,(t%DAY)/TPM%60); printf(f,i<7?nm[i]:"someone",x); puts(""); } }
static void enter(int i,int b){ a[i].act=IN; a[i].b=b; posin[i]=nin[b]; inb[b][nin[b]++]=i; a[i].x=bdx[b]+.5f; a[i].y=bdy[b]+.5f; }
static void leave(int i){ int b=a[i].b; if(b<0) return; int p=posin[i], l=inb[b][--nin[b]]; inb[b][p]=l; posin[l]=p; a[i].b=-1; }
static void bfs(int b){ static float d[98*69]; int n=GW*GH; for(int i=0;i<n;i++) d[i]=1e9; static int q[98*69*40]; int c=bdy[b]*GW+bdx[b]; d[c]=0; int L=0; q[L++]=c; int hd=0; static uint8_t inq[98*69]; memset(inq,0,n); 
  while(hd!=L){ int u=q[hd]; hd=(hd+1)%(98*69*40); inq[u]=0; int x=u%GW,y=u/GW; for(int k=0;k<8;k++){ int X=x+DX[k],Y=y+DY[k]; if(X<0||Y<0||X>=GW||Y>=GH) continue; int v=Y*GW+X; if(!G[v]) continue; if((k&1)&&(!G[y*GW+X]||!G[Y*GW+x])) continue; float e=d[u]+((k&1)?1.414f:1.f)*(G[v]==1?1.f:2.2f); if(e<d[v]-1e-4f){ d[v]=e; if(!inq[v]){ inq[v]=1; q[L]=v; L=(L+1)%(98*69*40);} } } }
  dirf[b]=malloc(n); dst[b]=malloc(n*2); for(int i=0;i<n;i++){ int x=i%GW,y=i/GW,bk_=8; float m=d[i]; dst[b][i]=m>60000?65000:(uint16_t)(m*2); if(G[i]) for(int k=0;k<8;k++){ int X=x+DX[k],Y=y+DY[k]; if(X<0||Y<0||X>=GW||Y>=GH) continue; int v=Y*GW+X; if(!G[v]) continue; if((k&1)&&(!G[y*GW+X]||!G[Y*GW+x])) continue; if(d[v]<m-1e-4f){ m=d[v]; bk_=k; } } dirf[b][i]=bk_; } }
static inline int cell(int i){ return (int)a[i].y*GW+(int)a[i].x; }
static int walk(int i,int b,float s){ // along the streets to a door; 1 when there
  while(s>0){ int c=cell(i); int k=dirf[b][c]; if(k==8) return 1; float tx=(int)a[i].x+DX[k]+.5f, ty=(int)a[i].y+DY[k]+.5f, dx=tx-a[i].x, dy=ty-a[i].y, L=sqrtf(dx*dx+dy*dy); if(L<=s){ a[i].x=tx; a[i].y=ty; s-=L; if(L<1e-4f) return 1; } else { a[i].x+=dx/L*s; a[i].y+=dy/L*s; s=0; } } return 0; }
static void step(int i,float dx,float dy,float s){ float L=sqrtf(dx*dx+dy*dy)+1e-6f; dx*=s/L; dy*=s/L; for(int q=0;q<5;q++){ float an=(q?((q&1)?1:-1)*(q+1)/2*.7f:0), c=cosf(an), r=sinf(an), X=a[i].x+dx*c-dy*r, Y=a[i].y+dx*r+dy*c; if(X>0&&Y>0&&X<GW&&Y<GH&&G[(int)Y*GW+(int)X]){ a[i].x=X; a[i].y=Y; return; } } }
static int count(int h){ int c=0; for(int i=0;i<N;i++) c+=a[i].h==h; return c; }
static void bite(int i,int by){ if(a[i].h!=OK||a[i].imm) return; { static int nb=0; nb++; if(clog>1&&(nb<=14||i<7)) printf("B %d %02d:%02d nr %d person %d%s at %s%d by %d\n",day+1,(t%DAY)/TPM/60,(t%DAY)/TPM%60,nb,i,a[i].kid?" kid":"",a[i].act==IN?bk[a[i].b]:"street",a[i].act==IN?a[i].b:-1,by); } a[i].h=BIT; a[i].turn=t+(int)((Tinc+U()*Tvar)*60*TPM); if(i<7) ev("%s was bitten",i,0); }
static int shelter(int i){ int c=cell(i),bb=a[i].home; float bd=dst[bb][c]*.8f; for(int b=0;b<NB;b++){ int z=0; for(int k=0;k<nin[b];k++) z|=a[inb[b][k]].h==ZOM; if(z) continue; if(dst[b][c]<bd){ bd=dst[b][c]; bb=b; } } return bb; }
static void go(int i,int b,int act){ if(a[i].act==IN) leave(i); a[i].to=b; a[i].act=act; }
int main(int c,char**v){ char*e; if((e=getenv("PIN"))) Pin=atof(e); if((e=getenv("POUT"))) Pout=atof(e); if((e=getenv("TINC"))) Tinc=atof(e); if((e=getenv("TVAR"))) Tvar=atof(e); if((e=getenv("PBR"))) Pbreak=atof(e); if((e=getenv("POWN"))) Pown=atof(e); if((e=getenv("TREST"))) Trest=atof(e); if((e=getenv("DMUL"))) Dmul=atof(e); if((e=getenv("GROW"))) GROW=atof(e); if((e=getenv("CAPM"))) CAPM=atoi(e); int seed=atoi(v[1]); clog=c>2?atoi(v[2]):0; rs=0x9E3779B97F4A7C15ull*(seed+1); for(int i=0;i<20;i++) rn();
  FILE*f=fopen("map.txt","r"); if(fscanf(f,"%d %d %d",&GW,&GH,&NB)!=3) return 1; for(int i=0;i<GW*GH;i++){ int x; if(fscanf(f,"%d",&x)!=1) return 1; G[i]=x; } int H[MB],nh=0; for(int b=0;b<NB;b++){ int id; float x,y; if(fscanf(f,"%d %11s %d %d %f %f",&id,bk[b],&bdx[b],&bdy[b],&x,&y)!=6) return 1; if(!strcmp(bk[b],"house")) H[nh++]=b; } fclose(f);
  strcpy(bk[NB],"tower"); bdx[NB]=(int)((24.6+92)/2); bdy[NB]=(int)((22.0+66)/2)-1; TOW=NB++; for(int b=0;b<NB;b++){ if(!strcmp(bk[b],"bakery")) BAK=b; if(!strcmp(bk[b],"hospital")) HOS=b; if(!strcmp(bk[b],"school")) SCH=b; if(!strcmp(bk[b],"hall")) HAL=b; if(!strcmp(bk[b],"market")) MAR=b; if(!strcmp(bk[b],"police")) POL=b; if(!strcmp(bk[b],"barn")) BARN=b; if(!strcmp(bk[b],"mill")) MILL=b; bfs(b); }
  int WD[24][3], nd=0; if(c>3){ FILE*g=fopen(v[3],"r"); while(nd<24&&fscanf(g,"%d %d %d",&WD[nd][0],&WD[nd][1],&WD[nd][2])==3) nd++; fclose(g); dump=fopen(v[4],"wb"); }
  for(int i=0;i<N;i++){ A*p=&a[i]; memset(p,0,sizeof*p); p->home=H[i%nh]; p->kid=U()<.16f; float r=U(); p->job=p->kid?SCH:r<.05?HOS:r<.09?MAR:r<.13?HAL:r<.14?POL:r<.22?MILL:r<.28?BARN:r<.33?SCH:H[RI(nh)]; p->bread=5*60+45+(int)(195*U()); p->off=15*60+30+(int)(180*U()); p->visit=U()<.5; p->tgt=-1; }
  a[MILO].home=a[MILO].job=BAK; a[MILO].kid=0; int NH=39,GHs=58; a[NINA].home=NH; a[NINA].kid=1; a[NINA].job=SCH; a[JUNE].home=a[JUNE].job=HOS; a[JUNE].kid=0; a[PETE].job=POL; a[PETE].kid=0; a[WALT].home=a[WALT].job=TOW; a[WALT].kid=0; a[GARY].home=GHs; a[GARY].kid=0; a[GARY].job=HAL; a[MAYOR].job=HAL; a[MAYOR].kid=0; for(int k=0;k<20;k++) route[k]=H[(k*7+3)%nh]; route[0]=NH;
  for(int b=0;b<NB;b++){ door[b]=b==BAK||b==TOW?900:b==HOS||b==HAL||b==SCH?260:60; } for(int i=0;i<N;i++) enter(i,a[i].home); for(int b=0;b<NB;b++) food[b]=nin[b]*(3+U()*6); food[BAK]=400; food[HOS]=600; food[TOW]=34; food[SCH]=120; food[HAL]=60;
  a[GARY].h=BIT; a[GARY].turn=(4*60+50)*TPM; int out[N], no; static int head[25*18], nxt[N]; int lowest=N, lowday=0, bell=1, dN[101], dZ[101], helpers=0, served=0, broke=0; int junefood=1; (void)junefood; (void)broke;
  int hoL=1; memset(dN,0,sizeof dN); for(t=0;t<100*DAY;t++){ int k4=hoL==0&&!dump; if(k4&&t%4&&t%DAY!=DAY-1) continue; float sp=k4?4:1; int m=(t%DAY)/TPM, s0=t%TPM==0; day=t/DAY;
    if(t%DAY==0){ served=0; helpday=helpers; if(day==0||1){ for(int b=0;b<NB;b++){ int h=0; for(int k=0;k<nin[b];k++) h+=a[inb[b][k]].h!=ZOM; if(day) food[b]-=h; } }
      if(!cured&&day>20&&a[JUNE].h==OK&&U()<CP){ cured=1; cureday=day; ev("%s found the cure",JUNE,0); }
      if(a[WALT].h!=ZOM&&food[TOW]<=0&&a[WALT].act==IN&&a[WALT].b==TOW){ go(WALT,MAR,GO); a[WALT].stop=1; ev("%s left the tower",WALT,0);} }
    if(!alarm_){ int z=0; if(s0&&m%10==0){ z=count(ZOM); if(z>=60||(day>=3)){ alarm_=t; if(clog) printf("E %d %02d:%02d ALARM zombies %d bitten %d\n",day+1,m/60,m%60,z,count(BIT)); for(int i=0;i<N;i++) if(a[i].h!=ZOM) a[i].aware=1; for(int b=0;b<NB;b++) door[b]*=Dmul; if(a[NINA].h==OK) go(NINA,BAK,FLEE); } } }
    int fest=day==2&&m>=11*60+30&&m<14*60&&!alarm_;
    // plan, once a minute
    if(s0) for(int i=m&1;i<N;i+=2){ A*p=&a[i];
      if(p->h==BIT&&t>=p->turn){ p->h=ZOM; p->tgt=-1; if(i<7) ev("%s turned",i,0); if(p->act!=IN){ p->act=STAND; p->until=t+60*TPM; } }
      if(p->act!=IN&&p->act!=STAND) continue; if(p->act==STAND&&p->h==ZOM&&t<p->until&&(m%7)) continue;
      int here=p->act==IN?p->b:-1, want=-1;
      if(p->h==ZOM||!alarm_){ // the old routine
        int b1=p->bread+(p->h==ZOM?0:0); if(i==GARY&&m>=300&&m<11*60){ want=route[(m-300)/18%20]; if(letter&&m>=9*60&&m<10*60+40) want=BAK; } else if(i==WALT||i==MILO||i==JUNE) want=p->h==ZOM?(m<20*60&&m>5*60?p->job:p->home):p->home; else if(m<b1) want=p->home; else if(m<b1+14) want=BAK; else if(m<p->off) want=p->job; else if(m<p->off+75&&p->visit) want=i%3?TOW:MAR; else want=p->home; if(fest&&p->h!=ZOM) want=TOW;
        if(p->h==ZOM&&here>=0){ int hu=0; for(int k=0;k<nin[here];k++) hu+=a[inb[here][k]].h!=ZOM&&!a[inb[here][k]].imm; if(hu) want=-1; }
        if(p->h!=ZOM&&want==here) want=-1; }
      else { // locked in: somebody must get food
        int wok=a[WALT].h==OK&&a[WALT].act==IN&&a[WALT].b==TOW, okt=day<9?1:day>=TT?(m>=10*60&&m<14*60+30):wok?(m%180>4&&m%180<16):1; if(here>=0&&food[here]<=0&&okt&&m>=6*60&&m<20*60&&i!=JUNE&&i!=MILO&&i!=NINA&&U()<.004f){ want=MAR; p->stop=1; }
        if(here<0) want=shelter(i); }
      if(want>=0&&want!=here){ if(p->h==ZOM&&p->act==STAND&&p->to==want&&dst[want][cell(i)]<9) { p->until=t+20*TPM; continue; } go(i,want,GO); } }
    // who is outside
    no=0; for(int k=0;k<25*18;k++) head[k]=-1; for(int i=0;i<N;i++) if(a[i].act!=IN){ out[no++]=i; int g=((int)a[i].y/4)*25+(int)a[i].x/4; nxt[i]=head[g]; head[g]=i; }
    int ho=0; for(int q=0;q<no;q++) ho+=a[out[q]].h==OK&&!a[out[q]].imm; hoL=ho; if(clog>1&&s0&&day<4&&m%60==30) printf("H %d %02d:30 zombies %d bitten %d outside %d\n",day+1,m/60,count(ZOM),count(BIT),no); if(cured&&!letter&&s0&&m==0&&(day==99||count(ZOM)==1)){ letter=1; if(clog) printf("E %d letter, zombies left %d\n",day+1,count(ZOM)); } if(cured&&day==98&&s0&&m==10*60&&a[MILO].h==OK&&helpers>=800) for(int i=0;i<N;i++) if(a[i].h==ZOM&&i!=GARY){ a[i].h=OK; a[i].imm=1; if(clog) printf("E %d found %d at %s, state %d, cell %.1f %.1f\n",day+1,i,a[i].act==IN?bk[a[i].b]:"street",a[i].act,a[i].x*2-92,a[i].y*2-66); } int bellnow=bell&&a[WALT].h==OK&&a[WALT].act==IN&&a[WALT].b==TOW&&day>=5&&m%180<25&&m>7*60&&m<20*60;
    for(int q=0;q<no;q++){ int i=out[q]; A*p=&a[i]; if(p->act==IN) continue;
      if(p->h==ZOM){ // look for people
        if(p->act==STAND&&p->z>0){ if(t<p->until) continue; p->z=0; } if(p->act==STAND&&!bellnow&&!k4&&(t+i)%4) continue;
        if(ho&&(p->act!=CHASE||(t+i)%6==0)||(!ho&&p->act==CHASE)){ float bd=49.f; int bi=-1; int gx=(int)p->x/4, gy=(int)p->y/4; for(int y=gy-2;y<=gy+2;y++) for(int x=gx-2;x<=gx+2;x++){ if(x<0||y<0||x>=25||y>=18) continue; for(int j=head[y*25+x];j>=0;j=nxt[j]) if(a[j].h==OK&&!a[j].imm&&a[j].act!=IN){ float dx=a[j].x-p->x,dy=a[j].y-p->y,d=dx*dx+dy*dy; if(d<bd){ bd=d; bi=j; } } }
          if(bi>=0){ p->act=CHASE; p->tgt=bi; } else if(p->act==CHASE&&(p->tgt<0||a[p->tgt].act==IN||a[p->tgt].h!=OK)){ int b=p->tgt>=0&&a[p->tgt].act==IN&&a[p->tgt].h==OK?a[p->tgt].b:-1; p->tgt=-1; if(b>=0&&dst[b][cell(i)]<20){ p->act=POUND; p->to=b; p->until=t+(int)((.5f+U()*2.5f)*60*TPM); } else { p->act=STAND; p->until=t+5*TPM; } } }
        if(p->act==CHASE){ A*h=&a[p->tgt]; float dx=h->x-p->x,dy=h->y-p->y,d=dx*dx+dy*dy; if(d>120){ p->act=STAND; p->until=t+5*TPM; } else { step(i,dx,dy,1.35f); if(d<1.2f&&U()<Pout){ bite(p->tgt,i); p->act=STAND; p->until=t+(int)(Trest*TPM); p->z=1; p->tgt=-1; } } }
        else if(p->act==POUND){ int b=p->to; walk(i,b,.9f*sp); int hu=0; for(int k=0;k<nin[b];k++) hu+=a[inb[b][k]].h!=ZOM&&!a[inb[b][k]].imm; if(!hu||t>p->until){ p->act=STAND; p->until=t+10*TPM; } else if(dst[b][cell(i)]<6){ door[b]-=sp*Pbreak/(60*TPM); if(door[b]<=0){ enter(i,b); if(day<100&&door[b]>-1e-2f&&clog>1) ev("door broken %.0s%d",i,b); } } }
        else if(p->act==GO){ if(bellnow&&dst[TOW][cell(i)]>12) walk(i,TOW,.8f*sp); else if(walk(i,p->to,.8f*sp)){ int b=p->to,hu=0; for(int k=0;k<nin[b];k++) hu+=a[inb[b][k]].h!=ZOM&&!a[inb[b][k]].imm;
            if(b==BAK&&cured&&day>cureday&&a[MILO].h==OK&&m>=5*60+45&&m<(i==GARY?11*60:9*60+45)){ int cap=5+(int)(helpday*GROW); if(cap>CAPM) cap=CAPM; if(served<cap){ served++; p->h=OK; p->imm=1; p->aware=1; helpers++; p->act=GO; p->to=p->home; if(i<7) ev("%s came back",i,0); continue; } }
            if(!hu&&(door[b]<=0||b==p->home||b==p->job)&&U()<.5f) enter(i,b); else { p->act=STAND; p->until=t+(10+RI(30))*TPM; if(hu&&alarm_&&U()<Pown*hu){ p->act=POUND; p->until=t+(int)((.5f+U()*2)*60*TPM); } } } }
        else if(p->act==STAND){ if(bellnow){ p->act=GO; p->to=TOW; } else if(U()<.05f) step(i,U()-.5f,U()-.5f,.4f); }
      } else { // people
        int danger=0; float fx=0,fy=0; if(p->aware||(t+i)%3==0){ int gx=(int)p->x/4, gy=(int)p->y/4; for(int y=gy-2;y<=gy+2;y++) for(int x=gx-2;x<=gx+2;x++){ if(x<0||y<0||x>=25||y>=18) continue; for(int j=head[y*25+x];j>=0;j=nxt[j]) if(a[j].h==ZOM&&a[j].act!=IN){ float dx=p->x-a[j].x,dy=p->y-a[j].y,d=dx*dx+dy*dy; if(d<64){ if(!p->aware){ if(a[j].act==CHASE&&U()<.10f){ p->aware=1; } } else { danger++; fx+=dx/(d+.5f); fy+=dy/(d+.5f); } } } } }
        if(danger&&!p->imm){ if(p->act!=FLEE){ p->act=FLEE; p->to=shelter(i); } float s=2.6f; int c0=cell(i),k=dirf[p->to][c0]; float gx=k<8?DX[k]:0, gy=k<8?DY[k]:0; if(gx*fx+gy*fy>-.6f){ if(walk(i,p->to,s)){ enter(i,p->to); continue; } } else step(i,fx,fy,s); }
        else if(walk(i,p->to,p->act==FLEE?2.6f:1.7f)){ if(p->to==MAR&&p->stop&&alarm_){ if(stock>0){ stock-=14; p->seen=14; } else p->seen=0; p->stop=0; p->to=(i==WALT)?TOW:(food[p->home]>-900?p->home:shelter(i)); p->act=GO; p->z=1; } else { int b=p->to; enter(i,b); if(p->z){ food[b]=fmaxf(food[b],0)+p->seen; p->z=0; } } } }
    }
    // inside: zombies in a building with people
    if(t%2==0) for(int b=0;b<NB;b++){ int z=0,h=0; float s2=k4?2:1; if(nin[b]<2) continue; for(int k=0;k<nin[b];k++){ int j=inb[b][k]; if(a[j].h==ZOM) z++; else if(!a[j].imm) h++; } if(!z||!h) continue; if(b==BAK&&a[MILO].h==OK&&door[b]>0) { for(int k=nin[b]-1;k>=0;k--){ int j=inb[b][k]; if(a[j].h==ZOM){ leave(j); a[j].act=STAND; a[j].until=t+10*TPM; } } continue; }
      if((b==HOS)&&h==1&&a[JUNE].act==IN&&a[JUNE].b==HOS&&a[JUNE].h==OK) continue; if(b==TOW&&a[WALT].act==IN&&a[WALT].b==TOW&&a[WALT].h==OK&&h==1) continue; // the lab and the tower room have their own locked door
      for(int k=nin[b]-1;k>=0;k--){ if(k>=nin[b]) continue; int j=inb[b][k]; if(a[j].h==ZOM||a[j].imm) continue; if((j==JUNE&&b==HOS)||(j==WALT&&b==TOW)) continue; if(!a[j].aware&&U()<.004f*z) a[j].aware=1; if(U()<s2*Pin*z/(1+.1f*h)*(a[j].aware?1:1.6f)&&a[j].h==OK) bite(j,-1); else if(a[j].aware&&U()<.02f){ leave(j); a[j].act=FLEE; a[j].x=bdx[b]+.5f; a[j].y=bdy[b]+.5f; int bb=-1; float bd=1e9; for(int e=0;e<NB;e++){ if(e==b) continue; int zz=0; for(int r=0;r<nin[e];r++) zz|=a[inb[e][r]].h==ZOM; if(zz) continue; if(dst[e][cell(j)]<bd){ bd=dst[e][cell(j)]; bb=e; } } a[j].to=bb<0?a[j].home:bb; } } }
    if(dump) for(int k=0;k<nd;k++){ int st=(WD[k][0]-1)*DAY+WD[k][1]*TPM; if(t>=st&&t<st+WD[k][2]*TPM){ int16_t r[N][3]; for(int i=0;i<N;i++){ r[i][0]=a[i].act==IN?-1:(int16_t)(a[i].x*100); r[i][1]=(int16_t)(a[i].y*100); r[i][2]=a[i].h|(a[i].imm<<2)|(a[i].act<<4); } fwrite(&k,4,1,dump); fwrite(r,sizeof r,1,dump); } }
    if(t%DAY==DAY-1){ int z=count(ZOM), h=N-z; dN[day+1]=h; dZ[day+1]=z; if(h<lowest){ lowest=h; lowday=day+1; } if(clog) printf("D %d people %d bitten %d zombies %d  stock %.0f  milo %d june %d walt %d nina %d pete %d mayor %d\n",day+1,h,count(BIT),z,stock,a[MILO].h,a[JUNE].h,a[WALT].h,a[NINA].h,a[PETE].h,a[MAYOR].h); if(clog>1&&h<=30&&h<dN[day]){ printf("L %d:",day+1); for(int i=0;i<N;i++) if(a[i].h!=ZOM) printf(" %d%s@%s%d",i,a[i].kid?"k":"",a[i].act==IN?bk[a[i].b]:"street",a[i].act==IN?a[i].b:-1); puts(""); } if(clog>1&&cured&&z<=6){ printf("Z %d:",day+1); for(int i=0;i<N;i++) if(a[i].h==ZOM) printf(" %d bread %d:%02d",i,a[i].bread/60,a[i].bread%60); puts(""); } if(h==0) break; } }
  printf("S %d people %d lowest %d day %d cure %d alarm %d %02d:%02d last %d fate M%d N%d J%d P%d W%d G%d B%d | d1 %d d2 %d d3 %d d4 %d d7 %d d14 %d d21 %d d30 %d d45 %d d60 %d d75 %d d90 %d\n",seed,N-count(ZOM),lowest,lowday,cureday?cureday+1:0,alarm_/DAY+1,alarm_%DAY/TPM/60,alarm_%DAY/TPM%60,day+1,a[MILO].h,a[NINA].h,a[JUNE].h,a[PETE].h,a[WALT].h,a[GARY].h,a[MAYOR].h,dN[1],dN[2],dN[3],dN[4],dN[7],dN[14],dN[21],dN[30],dN[45],dN[60],dN[75],dN[90]); if(dump) fclose(dump); return 0; }
