"""Offline baseline and external prediction interface. Python 3.9+."""
import argparse,csv,json
from collections import Counter
from score import *

DATA=Path(__file__).parent/'data'
def load(split):
    return [r for r in read(DATA/'cases.csv') if r[2]==split and int(r[4])==int(r[3])+1]

def export(rows,dest):
    dest.mkdir(exist_ok=False,parents=True)
    t=[r[2:] for r in read(DATA/'targets.csv')]
    panel={(k,i):vals[:3] for k,i,*vals in read(DATA/'panel.csv')}
    write(dest/'questions.csv','key i j early_C early_F early_S late_C late_F late_S added_C added_F added_S'.split(),
          ((r[0],r[3],r[4],*t[int(r[3])],*t[int(r[4])],*panel[r[0],r[4]]) for r in rows))
    def predict():
        for k,i,j,*x in read(dest/'questions.csv'):
            a=int(bits(x[6:],x[:3]),2)
            c=int(bits(x[6:],x[3:6]),2)
            yield k,i,j,''.join(str(gain(a,c,m)) for m in range(1,8))
    write(dest/'lookup.csv',['key','i','j','prediction'],predict())

def evaluate(rows,file):
    expected={(r[0],r[3],r[4]):r for r in rows}
    counts=Counter({'tn':0,'fp':0,'fn':0,'tp':0})
    with open(file,encoding='utf8') as f:
        reader=csv.reader(f)
        if next(reader,None)!=['key','i','j','prediction']: raise ValueError('bad header')
        for k,i,j,p in reader:
            if len(p)!=7 or set(p)-set('01'): raise ValueError('need seven binary digits')
            if (k,i,j) not in expected: raise ValueError('unknown or duplicate row '+k)
            r=expected.pop((k,i,j))
            for m,bit in enumerate(p,1):
                y=gain(int(r[5],2),int(r[7],2),m)
                counts[('tn','fp','fn','tp')[2*y+int(bit)]]+=1
    if expected: raise ValueError('incomplete predictions')
    return dict(counts)

def check():
    import tempfile,shutil,hashlib
    from score import run
    from replay import save as replay
    manifest=DATA.parent/'SHA256SUMS'
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            h,f=line.split('  ')
            if hashlib.sha256((DATA.parent/f).read_bytes()).hexdigest()!=h:raise ValueError(f)
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)
        for file in ('panel.csv','targets.csv'):shutil.copy(DATA/file,path/file)
        replay(path)
        for s in ('dev','test'):
            run(path,s)
            rows=load(s)
            export(rows,path/s)
            if evaluate(rows,path/s/'lookup.csv')!=json.loads((DATA/(s+'.json')).read_text())['benchmark']['lookup']:
                raise ValueError(s)
            print(s,group(rows))
            identical={tuple(r) for r in read(DATA/"identity.csv")}
            print("same URL",group([r for r in rows if (r[0],r[3],r[4]) in identical]))
        for f in path.iterdir():
            if f.is_file() and f.read_bytes()!=(DATA/f.name).read_bytes():raise ValueError(f)
    print('PASS replay, subset scores, patches and external prediction interface')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['check','export','score'])
    parser.add_argument('path',nargs='?',type=Path)
    parser.add_argument('--split',choices=['dev','test'],default='dev')
    args=parser.parse_args()
    if args.action=='check':check()
    elif not args.path:parser.error('path required')
    elif args.action=='export':export(load(args.split),args.path)
    else:print(json.dumps(evaluate(load(args.split),args.path),sort_keys=True))
