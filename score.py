"""One primary family endpoint and descriptive benchmark breakdowns."""
from replay import *
from collections import Counter,defaultdict
from hashlib import sha256
import json, math

def patch(a,b,c):
    return (a^b)&c

def gain(a,c,m):
    return int(c&m==m and a&m!=m)

def group(rows):
    freq=Counter()
    fam=defaultdict(set)
    per=Counter()
    for r in rows:
        freq[r[8]]+=1
        fam[r[1]].add(r[8])
        if r[8]=='011': per[r[1]]+=1
    n=len(fam)
    affected=len(per)
    gaining=sum(bool(s&{'001','011'}) for s in fam.values())
    return dict(rows=len(rows),families=n,affected=affected,gaining=gaining,
                largest=max(per.values(),default=0),codes=dict(sorted(freq.items())))

def bench(rows,patchfile=None):
    data=[]
    for r in rows:
        a,b,c=[int(v,2) for v in r[5:8]]
        d=patch(a,b,c)
        data.append((a,b,c,d))
    selected=[i for i,(_,_,_,d) in enumerate(data) if d]
    if patchfile:
        write(patchfile,['key','i','j','xor'],((rows[i][0],*rows[i][3:5],format(data[i][3],'03b')) for i in selected))
    # Same number of inspected rows, within each transition. Priority control
    # visits potential gains (new green on any browser) in hash order.
    strata=defaultdict(list)
    for i,r in enumerate(rows):
        if data[i][2]: strata[r[3],r[4]].append(i)
    order=lambda i:sha256(('placebo1/'+rows[i][0]).encode()).digest()
    lucky=set()
    for ids in strata.values():
        lucky.update(sorted(ids,key=order)[:sum(bool(data[i][3]) for i in ids)])
    assert len(lucky)==len(selected)
    counts={k:Counter() for k in ('carry','lookup','placebo','patch')}
    for i,(a,b,c,d) in enumerate(data):
        for name,x in [('carry',c),('lookup',b),('placebo',a if i in lucky else b),('patch',b^d)]:
            for m in range(1,8):
                y,p=gain(a,c,m),gain(x,c,m)
                counts[name][('tn','fp','fn','tp')[2*y+p]]+=1
                if name=='patch': assert p==y
    return dict(exception_rows=len(selected),masked_out=sum(a!=b and not d for a,b,c,d in data),
                **{k:dict(sorted(v.items())) for k,v in counts.items()})

def run(root,part):
    r=[x for x in read(root/'cases.csv') if x[2]==part]
    adj=[x for x in r if int(x[4])-int(x[3])==1]
    result={'primary':group(adj),'clean':group([x for x in adj if x[9]=='1']),
            'balanced':group([x for x in adj if x[10]=='1']),
            'by_gap':[group([x for x in r if int(x[4])-int(x[3])==g]) for g in range(1,6)],
            'by_date':[group([x for x in adj if int(x[3])==g]) for g in range(5)],
            'by_area':{k:group([x for x in adj if x[0].startswith(k+'.')]) for k in sorted(set(x[0].split('.')[0] for x in adj))},
            'all':group(r),'benchmark':bench(adj,root/(part+'-patch.csv'))}
    (root/(part+'.json')).write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')

if __name__=='__main__': run(Path(sys.argv[1]),sys.argv[2])
