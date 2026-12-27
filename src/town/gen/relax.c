// screened smoothing of the height correction: D fixed where m!=0, else pulled gently to 0
#include <stdlib.h>
#include <string.h>
static void lvl(float*d,const float*f,const unsigned char*m,int w,int h,float lam,int it){
  for(int k=0;k<it;k++) for(int c=0;c<2;c++) for(int j=1;j<h-1;j++){ long o=(long)j*w; for(int i=1+((j+c)&1);i<w-1;i+=2){ long q=o+i; if(m[q]) d[q]=f[q]; else { float v=(d[q-1]+d[q+1]+d[q-w]+d[q+w])/(4.f+lam); d[q]+=1.7f*(v-d[q]); } } }
}
void relax(float*d,const float*f,const unsigned char*m,int w,int h,float lam,int it){
  if(w>80&&h>80){ int W=(w+1)/2,H=(h+1)/2; float*D=calloc((size_t)W*H,4),*F=calloc((size_t)W*H,4); unsigned char*M=calloc((size_t)W*H,1);
    for(int j=0;j<H;j++) for(int i=0;i<W;i++){ float s=0;int n=0; for(int b=0;b<2;b++) for(int a=0;a<2;a++){ int x=2*i+a,y=2*j+b; if(x<w&&y<h&&m[(long)y*w+x]){ s+=f[(long)y*w+x]; n++; } } if(n){ M[(long)j*W+i]=1; F[(long)j*W+i]=s/n; } }
    relax(D,F,M,W,H,lam*4,it); for(int j=0;j<h;j++) for(int i=0;i<w;i++){ int x=i/2,y=j/2; d[(long)j*w+i]=D[(long)y*W+x]; } free(D);free(F);free(M); }
  lvl(d,f,m,w,h,lam,it);
}
