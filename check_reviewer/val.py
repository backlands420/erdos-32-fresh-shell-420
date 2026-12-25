import highspy, numpy as np, random, itertools
from bnb import SC, halves, isp
def ilp_min(offs,T):
    h=highspy.Highs(); h.setOptionValue('output_flag',False)
    n=len(offs); h.addVars(n,np.zeros(n),np.ones(n))
    h.changeColsCost(n,np.arange(n),np.ones(n)); h.changeColsIntegrality(n,np.arange(n),np.array([highspy.HighsVarType.kInteger]*n))
    for t in T:
        idx=[i for i,c in enumerate(offs) if isp(t+c)]
        h.addRow(1,np.inf,len(idx),np.array(idx,dtype=np.int32),np.ones(len(idx)))
    h.run(); return round(h.getInfo().objective_function_value)
def full_brute(N):
    H=(N-1)//2
    for k in range(0,H+2):
        for C in itertools.combinations(range(H+1),k):
            if all(any(isp(m+c) for c in C) for m in range(1,N+1)): return k
bad=0
for N in list(range(5,200,7))+[250,300,318,319,320]:
    E,O=halves(N); a=E.minimum(); b=O.minimum()
    ia=ilp_min(E.offs,E.T); ib=ilp_min(O.offs,O.T)
    line=[N,a[0],ia,b[0],ib]
    if a[0]!=ia or b[0]!=ib: bad+=1; line.append('MISMATCH')
    if N<=60: f=full_brute(N); line.append(('F',f)); assert f>=a[0]+b[0]
    print(line)
print('bad',bad)
