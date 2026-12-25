# Third exact solver for F(N), with DRAT certificates: parity decomposition into 8 sub-problem variants
# (A: even offsets covering odd m, variants by x0=[0 in C], x1=[1 in C]; B: odd offsets covering even m).
# Own CNF writer (Sinz sequential-counter at-most-k), kissat 4.0.5 as solver, drat-trim to check every UNSAT.
# For each variant: witness of size k (checked in Python) and DRAT-verified UNSAT at k-1. Then F(N) = min over (x0,x1) of A+B.
import sys, json, time, subprocess, os
KISSAT='/root/w/80/tools/kissat'; DRAT='/root/w/80/tools/src/drat-trim-master/drat-trim'
def sieve(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
P=sieve(10000)
def cnf(offs,targets,fin,fout,k,fn):
    n=len(offs); var={c:i+1 for i,c in enumerate(offs)}; cls=[]
    for t in targets:
        cl=[var[c] for c in offs if P[t+c]]
        if not cl: return None
        cls.append(cl)
    for c in fin: cls.append([var[c]])
    for c in fout: cls.append([-var[c]])
    top=n
    if k==0: cls+= [[-var[c]] for c in offs]
    elif k<n:
        # Sinz: s[i][j] i=1..n-1, j=1..k
        s=[[0]*(k+1) for _ in range(n)]
        for i in range(1,n):
            for j in range(1,k+1): top+=1; s[i][j]=top
        x=lambda i: i  # x_i = var index i (1-based)
        cls.append([-x(1),s[1][1]])
        for j in range(2,k+1): cls.append([-s[1][j]])
        for i in range(2,n):
            cls.append([-x(i),s[i][1]]); cls.append([-s[i-1][1],s[i][1]])
            for j in range(2,k+1):
                cls.append([-x(i),-s[i-1][j-1],s[i][j]]); cls.append([-s[i-1][j],s[i][j]])
            cls.append([-x(i),-s[i-1][k]])
        cls.append([-x(n),-s[n-1][k]])
    with open(fn,'w') as f:
        f.write('p cnf %d %d\n'%(top,len(cls)))
        for c in cls: f.write(' '.join(map(str,c))+' 0\n')
    return var
def solve(offs,targets,fin,fout,k,tag):
    fn='/tmp/k32_%s.cnf'%tag; pf='/tmp/k32_%s.drat'%tag
    var=cnf(offs,targets,fin,fout,k,fn)
    if var is None: return 'NOCOVER',None
    r=subprocess.run([KISSAT,'-q','--no-binary',fn,pf],capture_output=True,text=True)
    if r.returncode==10:
        lits=set(int(t) for l in r.stdout.split('\n') if l.startswith('v') for t in l.split()[1:] if int(t)>0)
        S=[c for c in offs if var[c] in lits]
        assert len(S)<=k and all(any(P[t+c] for c in S) for t in targets) and all(c in S for c in fin) and not any(c in S for c in fout)
        os.remove(pf); return 'SAT',S
    assert r.returncode==20, r.returncode
    d=subprocess.run([DRAT,fn,pf],capture_output=True,text=True)
    ok=any(l.strip()=='s VERIFIED' for l in d.stdout.split('\n'))
    assert ok, d.stdout[-500:]
    os.remove(pf); return 'UNSAT',None
def opt(offs,targets,fin,fout,tag,k0=5):
    k=k0; st,S=solve(offs,targets,fin,fout,k,tag)
    if st=='NOCOVER': return None,None
    if st=='SAT':
        while True:
            k=len(S)-1
            if k<0: return 0,S
            st2,T=solve(offs,targets,fin,fout,k,tag)
            if st2=='UNSAT': return len(S),S
            S=T
    while st=='UNSAT':
        k+=1; st,S=solve(offs,targets,fin,fout,k,tag)
    return len(S),S   # UNSAT at len(S)-1 = k-1 already verified (S has size <= k; if smaller, loop above would have found SAT earlier)
def F(N,tag):
    H=(N-1)//2; ev=list(range(0,H+1,2)); od=list(range(1,H+1,2)); best=None; det={}
    for x0 in (0,1):
        for x1 in (0,1):
            tA=[m for m in range(1,N+1,2) if not (m==1 and x1)]
            tB=[m for m in range(2,N+1,2) if not (m==2 and x0)]
            a,SA=opt(ev,tA,[0] if x0 else [],[] if x0 else [0],tag)
            b,SB=opt(od,tB,[1] if x1 else [],[] if x1 else [1],tag)
            det['%d%d'%(x0,x1)]=[a,b]
            if a is None or b is None: continue
            if best is None or a+b<best[0]: best=(a+b,sorted(SA+SB))
    C=best[1]; assert all(any(P[m+c] for c in C) for m in range(1,N+1)) and max(C)<=H
    return best[0],C,det
if __name__=='__main__':
    Ns=list(range(int(sys.argv[1]),int(sys.argv[2])+1,int(sys.argv[3]))); out=open(sys.argv[4],'a'); tag=sys.argv[4].replace('/','_')
    for N in Ns:
        t=time.time(); v,C,det=F(N,tag); out.write(json.dumps([N,v,C,det,round(time.time()-t,1)])+'\n'); out.flush()
