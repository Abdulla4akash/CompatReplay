"""Generate dated questions and oracle labels, no third-party imports."""
from pathlib import Path
import csv,sys
from build import partition, write

def number(s):
    v=list(map(int,s.split('.')))
    while v and v[-1]==0: v.pop()
    return tuple(v)

def bits(cells,target):
    ans=''
    for x,t in zip(cells,target):
        if x=='-': ans+='0'
        elif number(x.lstrip('≤'))<=number(t): ans+='1'
        elif x.startswith('≤'): ans+='?'
        else: ans+='0'
    return ans

def read(path):
    with open(path,encoding='utf-8') as f:
        return list(csv.reader(f))[1:]

def cases(root):
    targets=[r[2:] for r in read(root/'targets.csv')]
    panel={}
    for k,i,*vals in read(root/'panel.csv'):
        panel.setdefault(k,{})[int(i)]=vals
    for k,h in panel.items():
        f,p=partition(k)
        for i in sorted(h):
            a=bits(h[i][:3],targets[i])
            for j in sorted(h):
                if i>=j: continue
                b=bits(h[j][:3],targets[i])
                c=bits(h[j][:3],targets[j])
                if '?' in a+b+c: continue
                code=''.join('1' if x=='111' else '0' for x in (a,b,c))
                assert code[1:]!='10'
                clean=int(h[i][3:]==h[j][3:]==['0','1'] and '≤' not in ''.join(h[i]+h[j]))
                yield k,f,p,i,j,a,b,c,code,clean,int(len(h)==len(targets))

def save(root):
    write(root/'cases.csv','key family split i j old replay new code clean balanced'.split(),cases(root))
if __name__=='__main__': save(Path(sys.argv[1]))
