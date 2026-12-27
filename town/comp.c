// sprite compositor: premultiplied BGRA sprites over a BGR frame, tested against the depth of the background picture
#include <stdint.h>
#include <stdlib.h>
typedef unsigned char u8;
static inline int cl(int v){return v<0?0:v>255?255:v;}
// m: ax bx ay by  (background pixel = a + b * frame pixel)
void blits(u8*F,int W,int H,const uint16_t*Z,int PW,int PH,const double*m,int n,const int64_t*S,const int*sw,const int*sh,const int*x0,const int*y0,const double*zf,const double*yf,double up,double dn,const int*tint,const int*op){
  for(int k=0;k<n;k++){ const u8*s0=(const u8*)S[k]; int w=sw[k],h=sh[k],o=op[k]; const int*t=tint+6*k; if(o<=0)continue;
    for(int j=0;j<h;j++){ int Y=y0[k]+j; if(Y<0||Y>=H)continue; const u8*s=s0+(size_t)j*w*4; const uint16_t*zl=0; double zs=0;
      if(Z){int py=(int)(m[2]+m[3]*Y); if(py>=0&&py<PH)zl=Z+(size_t)py*PW; double d=yf[k]-Y; zs=zf[k]-(d>0?d*up:-d*dn);}
      int i0=x0[k]<0?-x0[k]:0,i1=x0[k]+w>W?W-x0[k]:w; u8*p=F+((size_t)Y*W+x0[k]+i0)*3; s+=i0*4;
      for(int i=i0;i<i1;i++,p+=3,s+=4){ int a=s[3]; if(!a)continue; if(zl){int px=(int)(m[0]+m[1]*(x0[k]+i)); if(px>=0&&px<PW&&zl[px]<zs)continue;}
        int ia=65280-a*o; for(int c=0;c<3;c++){ int v=(p[c]*ia+((s[c]*t[c]>>8)+(a*t[3+c]>>8))*o*255+32640)/65280; p[c]=v>255?255:v<0?0:v; } } } } }
// soft dark mask on the ground only. g0+gy*Y = depth of the flat ground on that line
void shades(u8*F,int W,int H,const uint16_t*Z,int PW,int PH,const double*m,int n,const int64_t*S,const int*sw,const int*sh,const int*x0,const int*y0,const double*g0,double gy,double tol,const int*k_){
  for(int k=0;k<n;k++){ const u8*s0=(const u8*)S[k]; int w=sw[k],h=sh[k],o=k_[k]; if(o<=0)continue;
    for(int j=0;j<h;j++){ int Y=y0[k]+j; if(Y<0||Y>=H)continue; const u8*s=s0+(size_t)j*w; const uint16_t*zl=0; double g=0; if(Z){int py=(int)(m[2]+m[3]*Y); if(py>=0&&py<PH)zl=Z+(size_t)py*PW; g=g0[k]+gy*Y;}
      int i0=x0[k]<0?-x0[k]:0,i1=x0[k]+w>W?W-x0[k]:w; u8*p=F+((size_t)Y*W+x0[k]+i0)*3;
      for(int i=i0;i<i1;i++,p+=3){ int a=s[i]; if(!a)continue; if(zl){int px=(int)(m[0]+m[1]*(x0[k]+i)); if(px>=0&&px<PW){double d=zl[px]-g; if(d>tol||d<-tol)continue;}} int q=65280-a*o; p[0]=p[0]*q/65280; p[1]=p[1]*q/65280; p[2]=p[2]*q/65280; } } } }
// frame * map (vignette, one channel) and per channel tint
void mulmap(u8*F,int n,const u8*M,const int*t){ for(int i=0;i<n;i++,F+=3){ int m=M?M[i]:255; for(int c=0;c<3;c++){int v=F[c]*m/255*t[c]>>8; F[c]=v>255?255:v;} } }
