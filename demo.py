"""Compile a dependency-free browser viewer from the bundled evidence."""
import json
from replay import *
root=Path(__file__).parent
d=root/'data'
p={(k,i):x[:3] for k,i,*x in read(d/'panel.csv')}
payload=[[k,s,int(i),a,b,c,x,p[k,i],p[k,j]] for k,_,s,i,j,a,b,c,_,x,_ in read(d/'cases.csv') if int(i)+1==int(j)]
def encode(x):return json.dumps(x,separators=(',',':'),ensure_ascii=False).replace('<',r'\u003c')
(root/'index.html').write_text((root/'viewer.in').read_text(encoding='utf8').replace('@ROWS@',encode(payload)).replace('@TARGETS@',encode(read(d/'targets.csv'))),encoding='utf8')
