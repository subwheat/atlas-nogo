// Controle du radical de cat03.c : lit des entiers sur stdin, ecrit "n rad(n)".
#define main cat03_main
#include "cat03_v01.c"
#undef main
int main(void){ for(int p=2;p<1000;p++){int ok=1;for(int q=2;q*q<=p;q++)if(p%q==0){ok=0;break;} if(ok)sp[nsp++]=p;}
  unsigned long long n; while(scanf("%llu",&n)==1) printf("%llu %llu\n",n,(unsigned long long)radical(n)); return 0; }
