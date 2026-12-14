// CAT-01 v01 : recensement des hits abc (rad(abc) < c, pgcd 1, a < b, a + b = c <= H) par paires de radicaux.
// Principe (note de ChatGPT, § 2, d'apres Palenstijn) : dans un hit, les radicaux r < s < t des trois termes
// verifient r s^2 < r s t < c <= H. On parcourt r < s sans carre, premiers entre eux, r s^2 < H ; x de radical r,
// y de radical s ; z = x + y ou |x - y| ; on exige rad(z) > s (proprietaire unique) et r s rad(z) < c.
// usage : cat01 H sortie
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint32_t u32; typedef uint64_t u64;
static u32 *rad; static u32 **L; static u32 *cnt;
static u64 g(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  u64 H=strtoull(argv[1],0,10); FILE*f=fopen(argv[2],"w");
  rad=malloc((H+1)*sizeof(u32)); for(u64 i=0;i<=H;i++)rad[i]=1;
  for(u64 p=2;p<=H;p++) if(rad[p]==1) for(u64 q=p;q<=H;q+=p) rad[q]*=(u32)p;
  u64 S=1; while((S+1)*(S+1)<H) S++;            // s^2 <= r s^2 < H  =>  s <= S
  cnt=calloc(S+2,sizeof(u32)); L=calloc(S+2,sizeof(u32*));
  for(u64 n=1;n<=H;n++) if(rad[n]<=S) cnt[rad[n]]++;
  for(u64 r=1;r<=S;r++){ L[r]=malloc((cnt[r]+1)*sizeof(u32)); cnt[r]=0; }
  for(u64 n=1;n<=H;n++) if(rad[n]<=S) L[rad[n]][cnt[rad[n]]++]=(u32)n;
  u64 npairs=0,ncouples=0,nhits=0;
  for(u64 r=1;r*(r+1)*(r+1)<H;r++){ if(rad[r]!=r) continue;
    for(u64 s=r+1;r*s*s<H;s++){ if(rad[s]!=s||g(r,s)!=1) continue; npairs++;
      for(u32 i=0;i<cnt[r];i++){ u64 x=L[r][i];
        for(u32 j=0;j<cnt[s];j++){ u64 y=L[s][j]; ncouples++;
          u64 z=x+y;
          if(z<=H && rad[z]>s && r*s*(u64)rad[z]<z){ u64 a=x<y?x:y,b=x<y?y:x;
            fprintf(f,"%llu %llu %llu %llu\n",(unsigned long long)a,(unsigned long long)b,(unsigned long long)z,(unsigned long long)(r*s*rad[z])); nhits++; }
          u64 c=x>y?x:y, m=x>y?y:x; z=c-m;
          if(rad[z]>s && r*s*(u64)rad[z]<c){ u64 a=z<m?z:m,b=z<m?m:z;
            fprintf(f,"%llu %llu %llu %llu\n",(unsigned long long)a,(unsigned long long)b,(unsigned long long)c,(unsigned long long)(r*s*rad[z])); nhits++; }
        } } } }
  fclose(f);
  fprintf(stderr,"H=%llu paires_de_radicaux=%llu couples_xy=%llu hits=%llu\n",(unsigned long long)H,(unsigned long long)npairs,(unsigned long long)ncouples,(unsigned long long)nhits);
  return 0; }
