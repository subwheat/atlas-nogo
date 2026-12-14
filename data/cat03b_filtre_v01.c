// CAT03B : filtre la table ABC@home (lignes "c a") ; garde les lignes avec rad(a) * rad(c - a) <= T. Sortie : "a b c".
// usage : zcat abctriples_below_1018.gz | cat03b_filtre T
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int pr[4000],np;
static u64 radsmooth(u64 n,u64 T){ // radical de n si n n'a que des facteurs premiers <= T et rad <= T ; 0 sinon
  u64 r=1; for(int i=0;i<np&&n>1;i++){ u64 p=pr[i]; if(n%p==0){ r*=p; if(r>T) return 0; do n/=p; while(n%p==0);} }
  return n==1?r:0; }
int main(int argc,char**argv){ u64 T=strtoull(argv[1],0,10); unsigned long long c,a; u64 n=0,k=0;
  for(int p=2;p<=(int)T;p++){int ok=1;for(int q=2;q*q<=p;q++)if(p%q==0){ok=0;break;} if(ok)pr[np++]=p;}
  while(scanf("%llu %llu",&c,&a)==2){ n++; u64 b=c-a; u64 ra=radsmooth(a,T); if(!ra) continue; u64 rb=radsmooth(b,T); if(!rb||ra*rb>T) continue;
    k++; u64 x=a<b?a:b,y=a<b?b:a; printf("%llu %llu %llu\n",(unsigned long long)x,(unsigned long long)y,c); }
  fprintf(stderr,"lignes=%llu gardees=%llu\n",(unsigned long long)n,(unsigned long long)k); return 0; }
