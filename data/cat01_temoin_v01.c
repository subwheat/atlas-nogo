// Temoin CAT-01 : parcours direct de tous les couples a < b, pgcd 1, c = a + b <= H ; hit si rad(a) rad(b) rad(c) < c.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static u64 g(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){ u64 H=strtoull(argv[1],0,10); u64*rad=malloc((H+1)*8);
  for(u64 i=0;i<=H;i++)rad[i]=1;
  for(u64 p=2;p<=H;p++) if(rad[p]==1) for(u64 q=p;q<=H;q+=p) rad[q]*=p;
  for(u64 c=3;c<=H;c++){ u64 rc=rad[c]; if(rc*2>=c) continue;   // rad(a)rad(b) >= 2 sauf a=b=1
    for(u64 a=1;2*a<c;a++){ u64 b=c-a; if(rad[a]*rc>=c) continue; if(rad[a]*rad[b]*rc<c && g(a,b)==1) printf("%llu %llu %llu %llu\n",(unsigned long long)a,(unsigned long long)b,(unsigned long long)c,(unsigned long long)(rad[a]*rad[b]*rc)); } }
  return 0; }
