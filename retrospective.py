"""Exploratory comparison on a common six-date panel. Holding the final table fixed."""
from replay import *
from collections import defaultdict, Counter

def evaluate():
    d=Path(__file__).parent/'data'
    p=defaultdict(dict)
    targets=[r[2:] for r in read(d/'targets.csv')]
    for k,i,*r in read(d/'panel.csv'):
        if partition(k)[1]=='test':p[k][int(i)]=r[:3]
    counts=[Counter() for _ in range(5)]
    for k,h in p.items():
        if len(h)!=6: continue
        a=[bits(h[i],t) for i,t in enumerate(targets)]
        b=[bits(h[i+1],t) for i,t in enumerate(targets[:-1])]
        z=[bits(h[5],t) for t in targets]
        if '?' in ''.join(a+b+z):continue
        for i,c in enumerate(counts):
            actual=a[i]!='111' and a[i+1]=='111'
            near=b[i]!='111' and a[i+1]=='111'
            latest=z[i]!='111' and z[i+1]=='111'
            c.update({'rows':1,'gain':actual,'near_miss':actual and not near,
                      'near_false':near and not actual,'last_miss':actual and not latest,
                      'last_false':latest and not actual})
    return counts

if __name__=='__main__':
    counts=evaluate()
    for i,c in enumerate(counts):
        print(i,dict(c))
    print('total',dict(sum(counts,Counter())))
