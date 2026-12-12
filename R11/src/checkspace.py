from world import *
from path10 import *
import itertools
u=body();B=world(u[0],u[1],1);B0=world(u[0],u[1],0)
def rough(L=36,W=31):
 return {'case':box(9,54,-49,49,43,114),'tip':box(17,63,-14,14,84+L+8,84+L+8+W),'dist':box(52,65,-48,48,84+L-6,84+L+6),'link':box(52,58,-48,48,84,84+L)}
def run(seq,L,W,detail=False):
 hits={}
 for num,(a,b,c) in enumerate(seq):
  q=[a,b,c,0,1];t=pose(q)['hand']
  for k,m in rough(L,W).items():
   p=m.transform(t[:3]);r=np.array(p.bounding_box())
   if r[2]<1:hits[k,'floor']=r[2]
   for j,n in (B0 if num==0 else B).items():
    h=np.array(n.bounding_box())
    if np.min(np.minimum(r[3:],h[3:])-np.maximum(r[:3],h[:3]))<.0001:continue
    z=p^n;vol=z.volume()
    if vol>.01 and vol>hits.get((k,j),[0])[0]:hits[k,j]=[round(vol),num,dims(z)]
 if not detail:return list(hits)
 for k,d in hits.items():print(k,d)
if __name__=='__main__':
 for x in [180,190,200,210,220,230,240,250]:
  print(x,run([[163,21,x]],36,31))
