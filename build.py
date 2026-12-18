"""Extract a minimal, non-textual panel from the CC0 tables."""
import json, csv, re, hashlib, sys
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).parent
VERSIONS=list(json.loads((ROOT/'inputs.json').read_text()))
AREAS=('api','css','html','javascript','svg')
BROWSERS=('chrome','firefox','safari')

def partition(key):
    f='.'.join(key.split('.')[:2 if key.startswith('api.') else 3])
    return f,('dev' if hashlib.sha256(('vintage1/'+f).encode()).digest()[0]<64 else 'test')

def walk(d,k):
    if '__compat' in d:
        yield k,d['__compat']
    for name,val in d.items():
        if not name.startswith('__') and isinstance(val,dict):
            assert '.' not in name
            yield from walk(val,k+'.'+name)

def simple(s):
    if not isinstance(s,dict) or s.keys()-{'version_added','notes'}: return ''
    a=s.get('version_added')
    if a is False: return '-'
    if isinstance(a,str) and re.fullmatch(r'≤?[0-9]+(?:\.[0-9]+)*',a): return a
    return ''

def build(raw,part):
    stats=Counter()
    rows={}
    targets=[]
    for i,v in enumerate(VERSIONS):
        j=json.loads((raw/(v+'-data.json')).read_bytes())
        target=[]
        for b in BROWSERS:
            cur,=[k for k,z in j['browsers'][b]['releases'].items() if z['status']=='current']
            target.append(cur)
        targets.append(target)
        for area in AREAS:
            for k,c in walk(j[area],area):
                fam,p=partition(k)
                if part!='all' and p!=part: continue
                stats[v,p,'keys']+=1
                s=[c['support'].get(b) for b in BROWSERS]
                cells=tuple(map(simple,s))
                if not all(cells): continue
                notes=int(any('notes' in x for x in s))
                status=c.get('status') or {}
                track=int(bool(status.get('standard_track')) and not status.get('deprecated'))
                stats[v,p,'simple']+=1
                rows[k,i]=(*cells,notes,track)
        del j
    return rows,targets,stats

def write(file,header,rows):
    with open(file,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)

def save(raw,part,out):
    out.mkdir(exist_ok=True,parents=True)
    r,t,s=build(raw,part)
    write(out/'panel.csv',['key','vintage',*BROWSERS,'notes','standard'],((*k,*r[k]) for k in sorted(r)))
    write(out/'targets.csv',['vintage','package',*BROWSERS],((i,v,*t[i]) for i,v in enumerate(VERSIONS)))
    write(out/'coverage.csv',['package','split','stage','n'],((*k,s[k]) for k in sorted(s)))
if __name__=='__main__': save(Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]))
