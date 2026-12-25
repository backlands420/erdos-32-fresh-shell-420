import sys, itertools, importlib.util
spec=importlib.util.spec_from_file_location('k','/tmp/rev32/sat32k.py'); K=importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
from pysat.solvers import Minisat22
from pysat.formula import CNF
bad=0; tests=0
for n in range(1,9):
    offs=list(range(n))
    for k in range(0,n+2):
        fn='/tmp/rev32/rev/t.cnf'
        K.cnf(offs,[],[],[],k,fn)
        f=CNF(from_file=fn)
        s=Minisat22(bootstrap_with=f.clauses)
        for bits in itertools.product([0,1],repeat=n):
            ass=[(i+1) if b else -(i+1) for i,b in enumerate(bits)]
            r=s.solve(assumptions=ass); tests+=1
            if r!=(sum(bits)<=k): bad+=1; print('MISMATCH',n,k,bits,r)
        s.delete()
print('tests',tests,'bad',bad)
