# exact F(N) via parity decomposition (see README): odd offsets only cover even m (except m=1 via c=1),
# even offsets only cover odd m (except m=2 via c=0).
import sys,json,time
from ortools.sat.python import cp_model
def sieve(n):
    s=bytearray([1])*(n+1);s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return s
P=sieve(20000)
def sub(N,par,fix,drop,tl):
    # offsets of parity par in [0,H]; must cover m in [1,N] with m%2!=par, except m in drop
    # fix: offset (0 or 1) forced in (True) / out (False)
    H=(N-1)//2
    offs=[c for c in range(par,H+1,2)]
    md=cp_model.CpModel(); x={c:md.NewBoolVar('') for c in offs}
    if par in fix: md.Add(x[par]==int(fix[par]))
    for m in range(1,N+1):
        if m%2==par or m in drop: continue
        lits=[x[c] for c in offs if P[m+c]]
        if not lits: return None
        md.AddBoolOr(lits)
    md.Minimize(sum(x.values()))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=4
    st=s.Solve(md)
    if st==cp_model.INFEASIBLE: return None
    assert st in (cp_model.OPTIMAL,cp_model.FEASIBLE), s.StatusName(st)
    return (s.StatusName(st),int(s.ObjectiveValue()),int(s.BestObjectiveBound()),[c for c in offs if s.Value(x[c])])
def F(N,tl=600):
    best=None; lb=10**9; allopt=True
    for x0 in (0,1):
        for x1 in (0,1):
            # A: even offsets, cover odd m; m=1 dropped if x1 (c=1 covers it: 1+1=2)
            A=sub(N,0,{0:bool(x0)},{1} if x1 else set(),tl)
            # B: odd offsets, cover even m; m=2 dropped if x0 (c=0 covers it)
            B=sub(N,1,{1:bool(x1)},{2} if x0 else set(),tl)
            if A is None or B is None: continue
            v=A[1]+B[1]; l=A[2]+B[2]; lb=min(lb,l)
            if A[0]!='OPTIMAL' or B[0]!='OPTIMAL': allopt=False
            if best is None or v<best[0]: best=(v,sorted(A[3]+B[3]))
    assert allopt and lb==best[0], ('not proved optimal', N)
    return best[0],lb,allopt,best[1]
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); step=int(sys.argv[3]) if len(sys.argv)>3 else 1
    out=open(f'dec_{a}_{b}.jsonl','a')
    for N in range(a,b+1,step):
        t=time.time(); v,lb,ok,C=F(N)
        out.write(json.dumps([N,v,lb,ok,C,round(time.time()-t,1)])+'\n'); out.flush()
