# Standard library only: checks every witness in table_321_420.json and that, for every N in 321..420, the lower bound 12
# is established by at least two independent methods in the logs.
import json
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
T={int(k):v for k,v in json.load(open('table_321_420.json')).items()}
for N in range(321,421):
    C=T[N]; H=(N-1)//2
    assert len(C)==12 and len(set(C))==12 and all(0<=c<=H for c in C)
    assert all(any(isprime(m+c) for c in C) for m in range(1,N+1)), N
lb={N:set() for N in range(321,421)}
for l in open('logs/sat_321_420.jsonl'):
    r=json.loads(l); assert r[1]==12; lb[r[0]].add('CaDiCaL+totalizer')
for l in open('check_reviewer/bnb_321_420.jsonl'):
    r=json.loads(l); N=r[0]; assert r[1]['no5'] and r[2]['no5']  # no 5 even offsets cover odd m>=3, no 5 odd offsets cover even m>=4
    lb[N].add('referee branch-and-bound')
for f in ('logs/satk_drat_321_362.jsonl','logs/satk_drat_359_360_reviewer_rerun.jsonl'):
    for l in open(f):
        r=json.loads(l); assert r[1]==12 and all(v==[6,6] for v in r[3].values()); lb[r[0]].add('kissat+DRAT')
for l in open('logs/dec_321_360.jsonl'):
    r=json.loads(l); assert r[1]==r[2]==12 and r[3]; lb[r[0]].add('CP-SAT')
for N in lb: assert len(lb[N])>=2, (N,lb[N])
drat=[N for N in lb if 'kissat+DRAT' in lb[N]]
print('witnesses OK for N=321..420 (all F=12); every N has >=2 lower-bound methods; DRAT-certified N:',min(drat),'-',max(drat),len(drat))
open('RESULT.txt','w').write('F(N)=12 for all 321<=N<=420\n'+'\n'.join('%d 12 %s'%(N,', '.join(sorted(lb[N]))) for N in sorted(lb))+'\n')
