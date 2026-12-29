"""Exact verification of the rational Plummer example. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from collections import Counter
import json

def require(test):
    if not test:
        raise ValueError("certificate failed")

def read_row(row):
    return tuple(map(Q,row))

data = json.loads(Path(__file__).with_name("images.json").read_text())
lenses = list(map(read_row,data["lenses"]))
boxes = list(map(read_row,data["images"]))
source = read_row(data["source"])
delta = Q(data["source_radius"])
require(len(boxes)==data["count"]==21 and len(lenses)==4)
require(len({r[:2] for r in lenses})==4 and delta==Q(1,10**21))
for x,y,m,h in lenses:
    require(0<m<2 and h>Q(19,100))
    require(max(abs(x-source[0]),abs(y-source[1]))>delta)

for (x,y,r),(u,v,t) in combinations(boxes,2):
    require(max(abs(x-u),abs(y-v))>r+t)

def norm(matrix):
    return max(sum(map(abs,row)) for row in matrix)

stats=Counter()
largest=0
for x,y,r in boxes:
    require(r==Q(1,10**12))
    z=[x,y]
    residual=[a-b for a,b in zip(z,source)]
    jac=[[Q(i==j) for j in range(2)] for i in range(2)]
    for a,b,m,h in lenses:
        w=[x-a,y-b]
        d=h+sum(u*u for u in w)
        for i in range(2):
            residual[i]-=m*w[i]/d
            for j in range(2):
                jac[i][j]+=m*(2*w[i]*w[j]/d-(i==j))/d
    (a,b),(c,d)=jac
    det=a*d-b*c
    require(det!=0 and b==c)
    inv=[[d/det,-b/det],[-c/det,a/det]]
    correction=max(abs(sum(t*u for t,u in zip(row,residual))) for row in inv)
    # Each second partial of the lens is bounded by 1400 on the whole plane.
    score=norm(inv)*(5600*r+delta/r)+correction/r
    largest=max(largest,score)
    require(score<Q(1,8))
    stats["saddle" if det<0 else ("minimum" if a>0 else "maximum")]+=1

print("Verified",len(boxes),"simple images",dict(stats))
print("Strict upper bound on maximum score in thousandths:",1+(1000*largest)//1)

