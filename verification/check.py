"""Independent Pauli counts and exact first-passage calculations."""
from fractions import Fraction as F
from itertools import product

def counts(n,k):
    r=n-k
    span={(0,z) for z in range(1<<r)}
    down=up=0
    for x,z in product(range(1<<n),repeat=2):
        if x==z==0:continue
        if any((x & (1<<j)) for j in range(r)):up+=1
        elif (x,z) not in span:down+=1
    assert down==2**(n+k)-2**(n-k)
    assert up==4**n-2**(n+k)
    return down,up

def solve(n,p):
    # Direct linear equations for the expected total time from each level.
    M=[]
    h=[]
    for i in range(n,0,-1):
        f,g=counts(n,i)
        d=(1-p)*f/(4**n-1)
        b=p*g/(4**n-1)
        h.append((1+b*(h[-1] if h else 0))/d)
        row=[F(0)]*n+[F(1)]
        row[i-1]=d+b
        if i>1:row[i-2]=-d
        if i<n:row[i]=-b
        M.insert(0,row)
    for col in range(n):
        v=M[col][col]
        M[col]=[x/v for x in M[col]]
        for j in range(n):
            if j==col:continue
            t=M[j][col]
            M[j]=[a-t*b for a,b in zip(M[j],M[col])]
    assert M[-1][-1]==sum(h)
    return sum(h)

if __name__=='__main__':
    for n in range(1,7):
        counts(n,0)
        for p in (F(0),F(1,3),F(1,2**n)):
            m=solve(n,p)
            if n==1:assert m==1/(1-p)
        print(n,'qubits, mean at loss 1/3:',solve(n,F(1,3)))
