import sys, json, time, importlib.util, subprocess
spec=importlib.util.spec_from_file_location('k','/tmp/rev32/sat32k.py'); K=importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
log=open('/tmp/rev32/rev/k_calls.log','a')
orig=subprocess.run
def wrapped(args,**kw):
    t=time.time(); r=orig(args,**kw)
    tail=[l for l in r.stdout.split('\n') if l.startswith('s ') or 'VERIFIED' in l or 'trivial' in l]
    hdr=open(args[-2] if 'kissat' in args[0] else args[1]).readline().strip()
    log.write(json.dumps([args[0].split('/')[-1],r.returncode,tail,hdr,round(time.time()-t,1)])+'\n'); log.flush()
    return r
K.subprocess.run=wrapped
out=open(sys.argv[2],'a')
for N in [int(x) for x in sys.argv[1].split(',')]:
    t=time.time(); v,C,det=K.F(N,'rev'+str(N)); out.write(json.dumps([N,v,C,det,round(time.time()-t,1)])+'\n'); out.flush()
