// CAT-03 v01 : hits abc avec LO <= c < 2^63 et rad(ab) <= T, par enumeration des supports.
// Pour chaque m sans carre <= T et chaque partage de ses premiers en deux supports (A, B) : tous les a de support
// exactement A, b de support exactement B, a < b, LO <= a + b < 2^63. Hit si m * rad(a + b) < a + b.
// rad(c) par factorisation complete (division par les premiers < 1000, Miller-Rabin bases 2..37, rho de Pollard-Brent).
// usage : cat03 T tranche ntranches [LO [HI]]  (traite les m dont le rang modulo ntranches vaut tranche ; par defaut LO = 10^18, HI = 2^63 ; hits sur stdout)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static u64 HI=(u64)1<<63; static u64 LO=1000000000000000000ULL;
static u64 mulmod(u64 a,u64 b,u64 n){return (u128)a*b%n;}
static u64 powmod(u64 a,u64 e,u64 n){u64 r=1;a%=n;while(e){if(e&1)r=mulmod(r,a,n);a=mulmod(a,a,n);e>>=1;}return r;}
static int isprime(u64 n){ static const u64 B[12]={2,3,5,7,11,13,17,19,23,29,31,37};
  if(n<2)return 0; for(int i=0;i<12;i++){ if(n%B[i]==0) return n==B[i]; }
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  for(int i=0;i<12;i++){ u64 x=powmod(B[i],d,n); if(x==1||x==n-1)continue; int ok=0;
    for(int k=1;k<s;k++){x=mulmod(x,x,n); if(x==n-1){ok=1;break;}} if(!ok)return 0; }
  return 1; }
static u64 gcd(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
static u64 rho(u64 n){ // n compose impair ; rend un diviseur non trivial
  for(u64 c=1;;c++){ u64 x=2,y=2,d=1;
    while(d==1){ x=(mulmod(x,x,n)+c)%n; y=(mulmod(y,y,n)+c)%n; y=(mulmod(y,y,n)+c)%n; d=gcd(x>y?x-y:y-x,n); }
    if(d!=n) return d; } }
static u64 radbig(u64 n){ // radical d'un entier sans facteur premier < 1000
  if(n==1) return 1; if(isprime(n)) return n;
  u64 d=rho(n); u64 e=n/d; u64 r1=radbig(d), r2=radbig(e); return r1/gcd(r1,r2)*r2; }
static int sp[200],nsp;
static u64 radical(u64 n){ u64 r=1; for(int i=0;i<nsp;i++){ u64 p=sp[i]; if(n%p==0){ r*=p; do n/=p; while(n%p==0);} if(p*p>n)break; }
  if(n>1){ if(n<1000000ULL) r*=n; else r*=radbig(n); } return r; }
static int cmp(const void*a,const void*b){u64 x=*(const u64*)a,y=*(const u64*)b;return x<y?-1:x>y;}
static u64 *gen(const int*ps,int k,size_t*len){ size_t cap=16,n=1; u64*L=malloc(cap*8); L[0]=1;
  for(int i=0;i<k;i++){ size_t cap2=16,n2=0; u64*N=malloc(cap2*8); u64 p=ps[i];
    for(size_t j=0;j<n;j++){ u64 y=L[j]; while(y<=(HI-1)/p){ y*=p; if(n2==cap2){cap2*=2;N=realloc(N,cap2*8);} N[n2++]=y; } }
    free(L); L=N; n=n2; }
  qsort(L,n,8,cmp); *len=n; return L; }
static size_t lb(const u64*L,size_t n,u64 v){size_t lo=0,hi=n;while(lo<hi){size_t m=(lo+hi)/2;if(L[m]<v)lo=m+1;else hi=m;}return lo;} // premier indice avec L >= v
static int PR[2000],npr; static int T,tr,ntr; static u64 rank_=0,ncand=0,nhit=0,nm=0;
static void domain(u64 m,const int*ps,int k){
  for(int mask=0;mask<(1<<k);mask++){ int A[8],B[8],ka=0,kb=0; for(int i=0;i<k;i++){ if(mask>>i&1)A[ka++]=ps[i]; else B[kb++]=ps[i]; }
    size_t na,nb; u64*LA=gen(A,ka,&na),*LB=gen(B,kb,&nb);
    for(size_t j=lb(LB,nb,LO/2);j<nb;j++){ u64 b=LB[j]; u64 lo=b>=LO?1:LO-b; u64 hi=HI-1-b; if(hi>b-1)hi=b-1; if(hi<lo)continue;
      for(size_t i=lb(LA,na,lo);i<na&&LA[i]<=hi;i++){ u64 a=LA[i],c=a+b; ncand++;
        u64 rc=radical(c); if((u128)m*rc<c){ nhit++; unsigned __int128 R=(u128)m*rc; printf("%llu %llu %llu %llu %llu\n",(unsigned long long)a,(unsigned long long)b,(unsigned long long)c,(unsigned long long)R,(unsigned long long)m); } } }
    free(LA);free(LB); } }
static void rec(int i,u64 m,int*ps,int k){ if(m>1){ if((int)(rank_%ntr)==tr){ nm++; domain(m,ps,k);} rank_++; }
  for(int j=i;j<npr;j++){ if(m*PR[j]>(u64)T)break; ps[k]=PR[j]; rec(j+1,m*PR[j],ps,k+1); } }
int main(int argc,char**argv){ T=atoi(argv[1]); tr=atoi(argv[2]); ntr=atoi(argv[3]); if(argc>4) LO=strtoull(argv[4],0,10); if(argc>5) HI=strtoull(argv[5],0,10);
  for(int p=2;p<1000;p++){int ok=1;for(int q=2;q*q<=p;q++)if(p%q==0){ok=0;break;} if(ok)sp[nsp++]=p;}
  for(int p=2;p<=T;p++){int ok=1;for(int q=2;q*q<=p;q++)if(p%q==0){ok=0;break;} if(ok)PR[npr++]=p;}
  int ps[16]; rec(0,1,ps,0);
  fprintf(stderr,"T=%d tranche=%d/%d m_traites=%llu candidats=%llu hits=%llu\n",T,tr,ntr,(unsigned long long)nm,(unsigned long long)ncand,(unsigned long long)nhit); return 0; }
