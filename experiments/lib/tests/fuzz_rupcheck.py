"""Differential fuzz test for experiments/lib/rupcheck.cpp.

Written by the session-1 adversarial reviewer; header handling fixed after the
checker's reader became strict.  For random small CNFs and candidate lemmas it
compares rupcheck's accept/reject decision with a naive reference RUP checker,
checks that every accepted lemma is semantically implied, and that VERIFIED is
printed only for unsatisfiable formulas.

Usage (from any scratch directory; it writes f2.cnf, p2.drat, e.cnf, e.drat
there):  python3 fuzz_rupcheck.py SEED N /path/to/rupcheck
Expected: disagree = 0 and unsound = 0.
"""
# Differential fuzz: rupcheck vs a naive reference RUP checker, lemma by lemma,
# plus semantic soundness check (every accepted lemma implied; VERIFIED only if unsat).
import random, subprocess, os, sys
from pysat.solvers import Solver
seed=int(sys.argv[1]); N=int(sys.argv[2]); BIN=sys.argv[3]
random.seed(seed)
def norm(c):
    s=set(c)
    if any(-l in s for l in s): return None
    return frozenset(s)
class Ref:
    def __init__(self): self.cls=[]; self.conf=False
    def up(self,assume):
        val={}
        def setl(l):
            v=val.get(abs(l))
            if v is None: val[abs(l)]=(l>0); return True
            return v==(l>0)
        for l in assume:
            if not setl(l): return True
        ch=True
        while ch:
            ch=False
            for c in self.cls:
                un=[]; sat=False
                for l in c:
                    v=val.get(abs(l))
                    if v is None: un.append(l)
                    elif v==(l>0): sat=True;break
                if sat: continue
                if not un: return True
                if len(un)==1: setl(un[0]); ch=True
        return False
    def add(self,c):
        n=norm(c)
        if n is None: return
        self.cls.append(n)
        if self.up([]): self.conf=True
    def rup(self,lem):
        if self.conf: return True
        s=set(lem)
        if any(-l in s for l in s): return True
        return self.up([-l for l in s])
def run(cls,proof_lines):
    with open('f2.cnf','w') as fh:
        nv=max([abs(l) for c in cls for l in c]+[abs(int(t)) for pl in proof_lines for t in pl.split() if t not in ('d',)]+[1])
        fh.write("p cnf %d %d\n"%(nv,len(cls)))
        for c in cls: fh.write(" ".join(map(str,list(c)+[0]))+"\n")
    open('p2.drat','w').write("".join(l+"\n" for l in proof_lines))
    r=subprocess.run([BIN,'f2.cnf','p2.drat'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if r.returncode not in (0,1): raise SystemExit("ODD RC %d %s"%(r.returncode,r.stderr[:300]))
    if False: print("ODD RC",r.returncode,r.stderr[:500]); os.system("cp f2.cnf odd.cnf; cp p2.drat odd.drat")
    return r.returncode,r.stdout
def implied(cls,lem):
    s=set(lem)
    if any(-l in s for l in s): return True
    with Solver(name='minisat22',bootstrap_with=[list(c) for c in cls]) as sv:
        return not sv.solve(assumptions=[-l for l in s])
st=dict(runs=0,lemmas_acc=0,lemmas_rej=0,disagree=0,unsound=0,verified=0,sat_formulas=0,unsat_formulas=0)
for it in range(N):
    nv=random.randint(5,14)
    ratio=random.uniform(2.5,5.5)
    cls=[]
    for _ in range(int(nv*ratio)):
        k=random.choice([1,2,2,3,3,3,3,4]) if random.random()<0.3 else 3
        c=[random.choice([-1,1])*random.randint(1,nv) for _ in range(k)]   # may contain dups/tautologies
        cls.append(c)
    if random.random()<0.03: cls.insert(random.randint(0,len(cls)),[])
    with Solver(name='minisat22',bootstrap_with=[c for c in cls if c]) as sv: sat=sv.solve() and all(len(c)>0 for c in cls)
    st['sat_formulas' if sat else 'unsat_formulas']+=1
    ref=Ref()
    for c in cls: ref.add(c)
    # candidate lemmas: from cadical proofs of formula(+random extra clauses), mutated
    cands=[]
    ext=[c for c in cls]
    if sat:
        for _ in range(nv*3): ext.append([random.choice([-1,1])*random.randint(1,nv) for _ in range(3)])
    with open('e.cnf','w') as fh:
        fh.write("p cnf %d %d\n"%(nv,len(ext)))
        for c in ext: fh.write(" ".join(map(str,c+[0]))+"\n")
    if os.path.exists('e.drat'): os.remove('e.drat')
    subprocess.run(['cadical','-q','--no-binary','e.cnf','e.drat'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if os.path.exists('e.drat'):
        for line in open('e.drat'):
            if line.startswith('d'): 
                if random.random()<0.3: cands.append(('raw',line.strip()))
                continue
            lem=[int(x) for x in line.split()][:-1]
            cands.append(('lem',lem))
            if lem and random.random()<0.5:
                m=list(lem); m.pop(random.randrange(len(m))); cands.append(('lem',m))
            if random.random()<0.3:
                m=list(lem); m.append(random.choice([-1,1])*random.randint(1,nv+1)); cands.append(('lem',m))
    for _ in range(15):
        k=random.choice([0,1,1,2,2,3,3,4,5])
        cands.append(('lem',[random.choice([-1,1])*random.randint(1,nv+1) for _ in range(k)]))
    random.shuffle(cands)
    cands=cands[:40]
    accepted=[]  # proof lines accepted so far
    for kind,x in cands:
        if kind=='raw': accepted.append(x); continue
        line=" ".join(map(str,x+[0]))
        rc,out=run(cls,accepted+[line]); st['runs']+=1
        nl=sum(1 for l in accepted if not l.startswith('d'))+1
        chk_acc = not ('FAILED: lemma %d is not RUP'%nl in out)
        if 'FAILED: lemma' in out and chk_acc: print("unexpected earlier failure",out)
        ref_acc = ref.rup(x)
        if chk_acc!=ref_acc:
            st['disagree']+=1; print("DISAGREE it=%d lemma=%s checker=%s ref=%s"%(it,x,chk_acc,ref_acc)); os.system("cp f2.cnf dis_%d.cnf; cp p2.drat dis_%d.drat"%(it,it))
        if chk_acc:
            if not implied([c for c in cls if True] ,x) and all(len(c)>0 for c in cls):
                st['unsound']+=1; print("UNSOUND lemma",it,x)
            accepted.append(line); ref.add(x); st['lemmas_acc']+=1
            ver=(rc==0 and 'VERIFIED' in out)
            if ver!=ref.conf:
                st['disagree']+=1; print("DISAGREE on final verdict",it,out,ref.conf)
            if ver:
                st['verified']+=1
                if sat: st['unsound']+=1; print("UNSOUND VERIFIED on SAT formula",it); os.system("cp f2.cnf uns_%d.cnf; cp p2.drat uns_%d.drat"%(it,it))
                break
        else: st['lemmas_rej']+=1
print(st)
