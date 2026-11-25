"""Exploratory exact binary support checks; not a proof of general claims."""
from itertools import combinations, product
from random import Random

def rank(vecs):
    piv = {}
    for a in vecs:
        while a:
            p=a.bit_length()-1
            if p not in piv:
                piv[p]=a
                break
            a ^= piv[p]
    return len(piv)

def support(planes):
    s={0}
    for a,b in planes:
        s={x^y for x in s for y in (a,b,a^b)}
    return s

def critical(planes,m):
    n=len(planes)
    if rank([a for p in planes for a in p])!=m: return False
    for bits in range(1,1<<n):
        inds=[j for j in range(n) if bits>>j&1]
        if rank([a for j in inds for a in planes[j]])<len(inds)+1:
            return False
    return True

def probe(seed=923, max_m=10, trials=1000):
    rng=Random(seed)
    out=[]
    for m in range(2,max_m+1):
        hist={};examples={};accepted=0
        for _ in range(trials):
            planes=[]
            for j in range(m-1):
                a=rng.randrange(1,1<<m); b=rng.randrange(1,1<<m)
                while b==a: b=rng.randrange(1,1<<m)
                planes.append((a,b))
            if not critical(planes,m): continue
            accepted+=1
            holes=tuple(sorted(set(range(1<<m))-support(planes)))
            hist[len(holes)]=hist.get(len(holes),0)+1
            examples.setdefault(len(holes),(planes,holes))
            if len(holes)>1:
                print('COUNTEREXAMPLE',m,planes,holes,flush=True)
                return
        print({'m':m,'accepted':accepted,'hist':hist,'examples':examples},flush=True)

if __name__=='__main__':
    probe()
