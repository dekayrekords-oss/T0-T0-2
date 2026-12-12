from world import *
from path11 import *
import itertools
meta={**json.load(open('CAD/core.json')),**json.load(open('CAD/Tools/Large.json'))};arm={k:read('CAD/parts/'+k+'.stl') for k,(g,*_) in meta.items() if g not in ['base']}
b,door,_=body()
pairs=[(k,j) for k in arm for j in b];count=len(arm)
names=list(arm)+list(b);boxs=np.array([v.bounding_box() for v in [*arm.values(),*b.values()]])
centers=(boxs[:,:3]+boxs[:,3:])/2;radius=boxs[:,3:]-centers
groups=[meta[k][0] for k in arm]+[str(door[k][0]) if k in door and door[k][2] else 'world' for k in b]
ii,jj=np.meshgrid(range(count),range(count,len(names)));ii=ii.flatten();jj=jj.flatten()
worst={}
for step,(seg,q) in enumerate(sequence('Large',10)):
 t=motion11(q,'Large')
 for k in range(1,9):t[str(k)]=motion(k,q[4]*OPEN)
 w=np.stack([t[g][:3] for g in groups]);a=w[:,:,:3];r=(abs(a)@radius[:,:,None])[:,:,0];m=(a@centers[:,:,None])[:,:,0]+w[:,:,3]
 idx=np.where(np.max(abs(m[ii]-m[jj])-r[ii]-r[jj],axis=1)<5)[0]
 cache={}
 for i,j in zip(ii[idx],jj[idx]):
  k,h=names[i],names[j];label=('parked' if step==0 else 'opening' if seg==0 else 'deploy' if seg<12 else 'open jaws','shutter' if h in door else 'chest')
  lim=worst.get(label,(5,))[0]
  if i not in cache:cache[i]=arm[k].transform(w[i])
  if j not in cache:cache[j]=b[h] if groups[j]=='world' else b[h].transform(w[j])
  d=cache[i].min_gap(cache[j],lim)
  if d<lim-1e-6:worst[label]=(d,k,h,step)
print('131 large-hand samples. Moving cartridge parts vs torso, shutter, docks and lower modules. 5 mm search. Internal interfaces and fixed mount excluded.')
for p in ['parked','opening','deploy','open jaws']:
 for g in ['chest','shutter']:
  d,k,h,i=worst.get((p,g),(5,'>=5','',''))
  print(p,g,'%.3f mm'%d,k,h,i)
