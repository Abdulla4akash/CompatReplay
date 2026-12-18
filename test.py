"""Known answers and finite exhaustive proof checks."""
from itertools import product
from score import *
from build import simple,partition
assert simple({'version_added':False})=='-'
assert not any(map(simple,[{'version_added':None},{'version_added':True},[{'version_added':'1'}],{'version_added':'1','flags':[]},{'version_added':'1','version_removed':'5'}]))
assert bits(['≤15','15.10','-'],['14.9','15.9','100'])=='?00'
assert bits(['≤15','15.10','2.0'],['15','15.11','2'])=='111'
assert partition('api.Document')==partition('api.Document.id')
assert partition('css.properties.color')==partition('css.properties.color.red')
assert patch(4,7,7)==3 and gain(4,7,7) and not gain(7,7,7)
n=0
for a,b,c in product(range(8),repeat=3):
    def truth(x):
        return tuple(gain(x,c,m) for m in range(1,8))
    # Enumerate every row-local flip mask and intersect all feasible masks.
    req=7
    for d in range(8):
        if truth(b^d)==truth(a): req &= d
    assert req==patch(a,b,c) and truth(b^req)==truth(a)
    assert patch(a,a,c)==0
    if b&c==b:
        n+=1
        assert gain(a,c,7)-gain(b,c,7)==int(a!=7 and b==7)-int(a==c==7 and b!=7)
assert n==216
print('PASS fixtures and 512 triples x 8 candidate patches x 7 subsets, 216 monotone triples')
