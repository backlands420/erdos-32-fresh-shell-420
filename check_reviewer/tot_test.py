import itertools
from pysat.card import ITotalizer
from pysat.solvers import Solver
bad=0;t=0
for n in range(1,8):
    tot=ITotalizer(lits=list(range(1,n+1)),ubound=n,top_id=n)
    s=Solver(name='cadical195',bootstrap_with=tot.cnf.clauses)
    for k in range(n):
        for bits in itertools.product([0,1],repeat=n):
            ass=[(i+1) if b else -(i+1) for i,b in enumerate(bits)]+[-tot.rhs[k]]
            r=s.solve(assumptions=ass); t+=1
            if r!=(sum(bits)<=k): bad+=1
print(t,bad)
