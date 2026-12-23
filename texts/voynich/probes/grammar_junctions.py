#!/usr/bin/env python3
"""Grammar without a key (user 2026-12-23: "is there anything we can learn from the grammar at all?"):
1 junction test: does the last letter of a unit predict the first letter of the next, beyond shuffling within the line?
  Tibetan grammar words change with the preceding final (pa/ba, gyi/kyi/gi), Chinese has no such sandhi
2 allomorph pairs: one-letter pairs of frequent units whose preceding endings are disjoint (pa/ba: 0.62, gyi/kyi: 0.98)
3 where okar (一箇, numeral + classifier) stands and what surrounds it
calibrated on Latin words, Tibetan syllables, Chinese read in Hakka (chunks of 10 units)
usage: PYTHONPATH=. python3 grammar_junctions.py > grammar_junctions.out"""
import math, random
from collections import Counter
from entropy_languages import tibetan, body, HAN, latin
from bath_homophones import TEXTS
from chinese_varieties import CORE, readings
from voynich_corpus import tokens
random.seed(1)
def mi(pairs):
    n=len(pairs); a=Counter(x for x,_ in pairs); b=Counter(y for _,y in pairs); j=Counter(pairs)
    return sum(c/n*math.log2(c*n/(a[x]*b[y])) for (x,y),c in j.items())
def junction(lines, first=lambda w: w[0], last=lambda w: w[-1]):
    pairs=[(last(p),first(q)) for L in lines for p,q in zip(L,L[1:])]
    real=mi(pairs); sh=[]
    for _ in range(5):
        S=[random.sample(L,len(L)) for L in lines]
        sh.append(mi([(last(p),first(q)) for L in S for p,q in zip(L,L[1:])]))
    return real, sum(sh)/5, len(pairs)
# Tibetan: syllables in chunks of 10
tib=''.join(tibetan()).replace('_',' ')
ts=tib.split(); tlines=[ts[i:i+10] for i in range(0,len(ts),10)]
# Chinese in Hakka readings, lines = clauses
hak=readings(CORE["Hakka (Meixian, 1900s)"])
cs=[hak[c] for n in ("黃帝內經","傷寒論","本草") for run in HAN.findall(body(TEXTS[n])) for c in run if c in hak]; clines=[cs[i:i+10] for i in range(0,len(cs),10)]
by={}
for t in tokens(): by.setdefault((t.folio,t.line),[]).append(t.word)
vlines=[l for l in by.values() if len(l)>1]
lw="".join(latin()).split(); llines=[lw[i:i+10] for i in range(0,len(lw),10)]
for name,L in [("Latin words",llines),("Tibetan syllables",tlines),("Chinese (Hakka) syllables",clines),("Voynich words",vlines)]:
    r,s,n=junction(L); print(f"{name:28} junctions {n:6}  MI(last letter → next first letter) {r:.3f} bits, shuffled within line {s:.3f}, excess {r-s:+.3f}")
# okar context
prev,nxt,pos=Counter(),Counter(),[]
for L in by.values():
    for i,w in enumerate(L):
        if w=="okar":
            pos.append(i/(len(L)-1) if len(L)>1 else .5)
            if i: prev[L[i-1]]+=1
            if i<len(L)-1: nxt[L[i+1]]+=1
tot=sum(1 for L in by.values() for w in L if w=="okar")
print("okar",tot,"× ; mean relative line position",round(sum(pos)/len(pos),2),"(0 start, 1 end); line-final",sum(1 for L in by.values() if L[-1]=="okar"),"line-initial",sum(1 for L in by.values() if L[0]=="okar"))
print(" before:",prev.most_common(8)," distinct",len(prev))
print(" after: ",nxt.most_common(8)," distinct",len(nxt))
def contributions(lines, first, last, k=10):
    pairs=[(last(p),first(q)) for L in lines for p,q in zip(L,L[1:])]
    n=len(pairs); a=Counter(x for x,_ in pairs); b=Counter(y for _,y in pairs); j=Counter(pairs)
    rows=sorted(((c/n*math.log2(c*n/(a[x]*b[y])), x, y, c, c*n/(a[x]*b[y])) for (x,y),c in j.items()), reverse=True)[:k]
    return [f"-{x}|{y}- ×{c} ({r:.1f}× chance)" for _,x,y,c,r in rows]
EVA_FIRST=lambda w: "qo" if w.startswith("qo") else w[:2] if w[:2] in ("ch","sh") else w[0]
print("Voynich:", contributions(vlines, EVA_FIRST, lambda w: w[-1]))
print("Tibetan:", contributions(tlines, lambda w: w[0], lambda w: w[-1]))
def preceding(lines):
    d={}
    for L in lines:
        for p,q in zip(L,L[1:]): d.setdefault(q,Counter())[p[-1]]+=1
    return d
def jsd(a,b):
    na,nb=sum(a.values()),sum(b.values()); keys=set(a)|set(b); js=0
    for k in keys:
        p,q=a[k]/na,b[k]/nb; m=(p+q)/2
        js+= (p*math.log2(p/m) if p else 0)/2 + (q*math.log2(q/m) if q else 0)/2
    return js
def pairs_report(lines, name, min_count=80, shown=10, given=()):
    d=preceding(lines); freq={w:sum(c.values()) for w,c in d.items() if sum(c.values())>=min_count}
    out=[]
    for a in freq:
        for b in freq:
            if a<b and len(a)==len(b) and sum(x!=y for x,y in zip(a,b))==1:
                out.append((jsd(d[a],d[b]),a,b,freq[a],freq[b]))
    out.sort(reverse=True)
    print(f"{name}: one-letter pairs, distance of the preceding endings (JSD bits, 0 same … 1 disjoint)")
    for g in given:
        if all(w in d for w in g): print("   calibration", g, round(jsd(d[g[0]],d[g[1]]),2))
    for r in out[:shown]: print(f"   {r[1]:8} {r[2]:8} {r[0]:.2f}  (×{r[3]}, ×{r[4]})")
    print("   median over all pairs", round(sorted(o[0] for o in out)[len(out)//2],3) if out else None, "of", len(out))
pairs_report(tlines,"Tibetan",given=(("pa","ba"),("pa'i","ba'i"),("gyi","kyi"),("gyis","kyis"),("du","tu"),("du","su")))
pairs_report(vlines,"Voynich")
