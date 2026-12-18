"""Optional sensitivity projection. Does not export URL strings."""
import json
from replay import *
from build import walk, AREAS, VERSIONS

def emit(raw,out):
    urls={}
    for i,v in enumerate(VERSIONS):
        j=json.loads((raw/(v+'-data.json')).read_bytes())
        for area in AREAS:
            for k,c in walk(j[area],area):
                if c.get('mdn_url'):urls[k,str(i)]=c['mdn_url']
        del j
    write(out/'identity.csv',['key','i','j'],((k,i,j) for k,f,s,i,j,a,b,c,x,clean,bal in read(out/'cases.csv')
          if int(j)==int(i)+1 and clean=='1' and (k,i) in urls and urls[k,i]==urls.get((k,j))))
if __name__=='__main__':emit(Path(sys.argv[1]),Path(sys.argv[2]))
