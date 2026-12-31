"""Count (d,n) pairs newly covered relative to P,Q,R only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ROWS

total = 0
for d in range(19,35,2):
    intervals = [(6*d-3,7*d-3),(7*d-3,8*d-4),(8*d-4,9*d-5),
                 (9*d-5,10*d-6),(10*d-5,10*d-5),(10*d-4,10*d-4),
                 (10*d-4,11*d-7),(11*d-7,12*d-10),
                 (12*d-9,12*d-9),(12*d-8,12*d-7)]
    old={}
    new={}
    for (L,C,A,start,end),(lo,hi) in zip(ROWS,intervals,strict=True):
        if d<start:
            continue
        for n in range(lo,hi+1):
            e=L*n-C*d+A+(n in (6*d-3,12*d-7))
            assert new.setdefault(n,e)==e
            if d>end:
                old[n]=e
    added=sorted(set(new)-set(old))
    if added:
        assert len(added)==added[-1]-added[0]+1
        print("d, first n, last n, count",d,added[0],added[-1],len(added))
    total+=len(added)
    if d>=31:
        assert sorted(new)==list(range(6*d-3,12*d-6))
assert total==236
print("additional pairs relative to P,Q,R",total)
