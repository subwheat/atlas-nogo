from cypari import pari
import re,subprocess,sys
sys.set_int_max_str_digits(0)
pari.allocatemem(2*10**9)
pari('B=104977;q=28447;E=ellinit([0,-8*B,0,8*B^2,0]);P=[8*B*9/361,8*B^2*3/6859];Q=[8*B*747^2/2701^2,8*B^2*747*14849/2701^3];R=[17949209/25,2759142077/125];')
out=subprocess.run(['python3','q2.py'],capture_output=True,text=True).stdout
bad=[tuple(map(int,l.split()[2:5])) for l in out.splitlines() if l.startswith('contre')]
print(len(bad),"cas a reprendre en rationnels exacts")
for i,j,k in bad:
    r=pari('my(Z=elladd(E,elladd(E,ellmul(E,P,%d),ellmul(E,Q,%d)),ellmul(E,R,%d)),w=Z[1]/(4*B)-1);[valuation(w,7),valuation(w,q)]'%(i,j,k))
    print((i,j,k),"v7(A), vq(A) =",r)
