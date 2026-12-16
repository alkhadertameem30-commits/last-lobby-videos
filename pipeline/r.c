/* tiny deferred triangle rasterizer. tri = 27 floats:
   cam[9] world[9] normal[3] color[3] emissive alpha material */
#include <math.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define T 27
typedef struct { float c[3], w[3]; } V;
static inline float cl(float x){ return x<0?0:x>1?1:x; }
static const float bayer[16]={0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5};

void render(int W,int H,float focal,int n,const float*tri,
            int nl,const float*L,const float*amb,const float*sdir,const float*scol,
            const float*fogc,float f0,float f1,int ns,const float*S,
            const float*top,const float*bot,uint8_t*out,uint8_t*glow,const uint8_t*sky,int skw,int skh,int ox,int oy)
{
    static float *iz=0,*wp=0; static int *id=0; static int cap=0;
    int N=W*H;
    if(N>cap){ iz=realloc(iz,N*4); wp=realloc(wp,N*12); id=realloc(id,N*4); cap=N; }
    memset(iz,0,N*4); memset(id,0xff,N*4);
    for(int t=0;t<n;t++){
        const float*p=tri+t*T;
        V in[3],ov[6]; int m=0;
        for(int i=0;i<3;i++){ memcpy(in[i].c,p+i*3,12); memcpy(in[i].w,p+9+i*3,12); }
        const float near=0.15f;
        for(int i=0;i<3;i++){           /* clip against near plane */
            V a=in[i],b=in[(i+1)%3];
            float da=-a.c[2]-near, db=-b.c[2]-near;
            if(da>=0) ov[m++]=a;
            if((da>=0)!=(db>=0)){ float k=da/(da-db); V v;
                for(int j=0;j<3;j++){ v.c[j]=a.c[j]+(b.c[j]-a.c[j])*k; v.w[j]=a.w[j]+(b.w[j]-a.w[j])*k; }
                ov[m++]=v; }
        }
        float alpha=p[25]; int a16=(int)(alpha*16.f+0.5f);
        if(a16<=0) continue;
        for(int q=1;q+1<m;q++){
            V *v[3]={&ov[0],&ov[q],&ov[q+1]};
            float x[3],y[3],z[3];
            for(int i=0;i<3;i++){ z[i]=1.f/(-v[i]->c[2]); x[i]=W*0.5f+v[i]->c[0]*z[i]*focal; y[i]=H*0.5f-v[i]->c[1]*z[i]*focal; }
            float area=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]);
            if(fabsf(area)<1e-6f) continue;
            float minx=fminf(x[0],fminf(x[1],x[2])),maxx=fmaxf(x[0],fmaxf(x[1],x[2]));
            float miny=fminf(y[0],fminf(y[1],y[2])),maxy=fmaxf(y[0],fmaxf(y[1],y[2]));
            int X0=minx<0?0:(int)minx, X1=maxx>W-1?W-1:(int)maxx+1;
            int Y0=miny<0?0:(int)miny, Y1=maxy>H-1?H-1:(int)maxy+1;
            if(X1>W-1)X1=W-1; if(Y1>H-1)Y1=H-1;
            float ia=1.f/area;
            for(int Y=Y0;Y<=Y1;Y++){
                float py=Y+0.5f;
                for(int X=X0;X<=X1;X++){
                    float px=X+0.5f;
                    float b0=((x[1]-px)*(y[2]-py)-(x[2]-px)*(y[1]-py))*ia;
                    float b1=((x[2]-px)*(y[0]-py)-(x[0]-px)*(y[2]-py))*ia;
                    float b2=1.f-b0-b1;
                    if(b0<-1e-5f||b1<-1e-5f||b2<-1e-5f) continue;
                    float w=b0*z[0]+b1*z[1]+b2*z[2];
                    int k=Y*W+X;
                    if(w<=iz[k]) continue;
                    if(a16<16 && bayer[((Y/2)&3)*4+((X/2)&3)]>=a16) continue;
                    iz[k]=w; id[k]=t;
                    float r=1.f/w;
                    for(int j=0;j<3;j++) wp[k*3+j]=(b0*z[0]*v[0]->w[j]+b1*z[1]*v[1]->w[j]+b2*z[2]*v[2]->w[j])*r;
                }
            }
        }
    }
    for(int Y=0;Y<H;Y++){
        float g=(float)Y/H;
        for(int X=0;X<W;X++){
            int k=Y*W+X; float c[3]; float gl[3]={0,0,0};
            if(id[k]<0 && sky){ int sx=(X+ox)%skw, sy=Y+oy; sy=sy<0?0:sy>=skh?skh-1:sy; for(int j=0;j<3;j++) c[j]=sky[(sy*skw+sx)*3+j]/255.f; }
            else if(id[k]<0){ for(int j=0;j<3;j++) c[j]=top[j]+(bot[j]-top[j])*cl(g*1.6f); }
            else{
                const float*p=tri+id[k]*T; const float*w=wp+k*3,*nr=p+18,*col=p+21;
                float em=p[24]; int mat=(int)p[26];
                float base[3]={col[0],col[1],col[2]};
                if(mat==1){ int a=((int)floorf(w[0]/2.f)+(int)floorf(w[2]/2.f))&1; float s=a?1.f:0.86f;
                    float fx=w[0]/2.f-floorf(w[0]/2.f), fz=w[2]/2.f-floorf(w[2]/2.f);
                    if(fx<0.025f||fz<0.025f) s*=0.75f;
                    for(int j=0;j<3;j++) base[j]*=s; }
                else if(mat==3){ float an[3]={fabsf(nr[0]),fabsf(nr[1]),fabsf(nr[2])};
                    int ax=an[0]>an[1]&&an[0]>an[2]?0:(an[1]>an[2]?1:2);
                    int q[3]; for(int j=0;j<3;j++) q[j]=(j==ax)?0:(int)floorf(w[j]*8.f+1000.f);
                    unsigned h=(unsigned)(q[0]*73856093u)^(unsigned)(q[1]*19349663u)^(unsigned)(q[2]*83492791u); h^=h>>13; h*=0x5bd1e995u; h^=h>>15;
                    float s=0.80f+0.34f*((h&255)/255.f);
                    float fx=w[(ax+1)%3]*8.f, fy=w[(ax+2)%3]*8.f; fx-=floorf(fx); fy-=floorf(fy);
                    for(int j=0;j<3;j++) base[j]*=s; }
                else if(mat==2){ float u=w[0]+w[2]; float row=floorf(w[1]/0.8f);
                    float fy=w[1]/0.8f-row, fu=u/1.8f+((int)row&1)*0.5f; fu-=floorf(fu);
                    if(fy<0.07f||fu<0.03f) for(int j=0;j<3;j++) base[j]*=0.62f; }
                if(em>0.f){ for(int j=0;j<3;j++){ c[j]=base[j]*em; gl[j]=base[j]*cl(em); } }
                else{
                    float lit[3]; float nd=nr[0]*sdir[0]+nr[1]*sdir[1]+nr[2]*sdir[2]; if(nd<0) nd=0;
                    float hemi=0.82f+0.18f*nr[1];
                    for(int j=0;j<3;j++) lit[j]=amb[j]*hemi+scol[j]*nd;
                    for(int l=0;l<nl;l++){
                        const float*q=L+l*7; float d[3]={q[0]-w[0],q[1]-w[1],q[2]-w[2]};
                        float d2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2]; float R2=q[6]*q[6];
                        if(d2>=R2) continue;
                        float inv=1.f/sqrtf(d2+1e-4f);
                        float dot=(nr[0]*d[0]+nr[1]*d[1]+nr[2]*d[2])*inv; if(dot<0) continue;
                        float a=1.f-d2/R2; a*=a;
                        for(int j=0;j<3;j++) lit[j]+=q[3+j]*a*(0.25f+0.75f*dot);
                    }
                    float sh=1.f;
                    if(nr[1]>0.9f && w[1]<0.06f) for(int s=0;s<ns;s++){
                        const float*q=S+s*4; float dx=w[0]-q[0],dz=w[2]-q[1];
                        float d=sqrtf(dx*dx+dz*dz)/q[2];
                        if(d<1.f){ float f=cl((1.f-d)*1.8f); sh*=1.f-q[3]*f; } }
                    for(int j=0;j<3;j++) c[j]=base[j]*lit[j]*sh;
                }
                float dist=1.f/iz[k];
                float f=cl((dist-f0)/(f1-f0)); if(em>0) f*=0.25f;
                for(int j=0;j<3;j++){ c[j]+= (fogc[j]-c[j])*f; gl[j]*=1.f-f; }
            }
            for(int j=0;j<3;j++){ out[k*3+j]=(uint8_t)(cl(c[j])*255.f+0.5f); glow[k*3+j]=(uint8_t)(cl(gl[j])*255.f); }
        }
    }
}
