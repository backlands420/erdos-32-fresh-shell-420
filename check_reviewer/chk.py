import json
def isp(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def ok(N,C):
    H=(N-1)//2
    return len(set(C))==len(C) and all(0<=c<=H for c in C) and all(any(isp(m+c) for c in C) for m in range(1,N+1))
cov={}
for f,ni,vi,ci in [('../sat_321_420.jsonl',0,1,2),('../satk_0.jsonl',0,1,2),('../satk_1.jsonl',0,1,2),('../satk_2.jsonl',0,1,2),('../dec_321_360.jsonl',0,1,4),('../dec_330_330.jsonl',0,1,4)]:
    for l in open(f):
        r=json.loads(l); N,v,C=r[ni],r[vi],r[ci]
        good=ok(N,C) and len(C)==v
        cov.setdefault(N,[]).append((f.split('/')[-1],v,len(C),good))
        if not good: print('BAD',f,N,v,C)
for N in range(321,361):
    print(N,cov.get(N))
