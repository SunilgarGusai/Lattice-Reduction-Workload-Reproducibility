from pathlib import Path
import json
from collections import Counter
r=Path(__file__).resolve().parent
out=[]
for k in range(3,9):
 m=4**k;h=m//16
 orders=[4**j for j in range(1,k-2)]
 budget=m-20*sum(orders)
 b=budget//h
 assert b>=9
 items=[v for v in orders for _ in range(20)]+[h]*b
 assert sum(items)<=m
 q=lambda t:t*(t-1)//12
 total=0
 for t in items:
  assert q(t)<=total+1
  total+=q(t)
 # Full subset-sum bitset for bounded cases, all increments independently checked.
 if k<=7:
  bits=1
  for t in items:bits|=bits<<q(t)
  assert bits.bit_count()==total+1 and bits.bit_length()==total+1
 # Construct exact matrix identity on each selected block order without creating huge shear.
 assert all(m%t==0 and (int((m//t)**.5))**2==m//t for t in set(items))
 out.append(dict(k=k,m=m,dimension=2*m,h=h,small_orders=orders,top_blocks=b,block_budget=sum(items),levels=total+1,max_workload=m+12*total,bitset_checked=k<=7))
 print(out[-1],flush=True)
(r/"data/workload_fibres.json").write_text(json.dumps(out,indent=2))
