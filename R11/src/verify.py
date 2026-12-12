from world import *
from path11 import *
import itertools,sys
from collections import Counter
def run(n,name):
 meta=json.load(open('CAD/core.json'))
 if name!='Bare':meta.update(json.load(open('CAD/Tools/'+name+'.json')))
 arm={k:read('CAD/parts/'+k+'.stl') for k in meta}
 b,l,ch=body();objs={**arm,**b}
 keys=list(objs);groups=[meta[k][0] if k in arm else ('web'+str(l[k][0]) if k in l and l[k][2] else 'world') for k in keys]
 data=list(objs.values());count=len(arm)
 ii,jj=np.array([(i,j) for i in range(count) for j in range(i+1,len(data))]).T
 bounds=np.array([a.bounding_box() for a in data]);mid=(bounds[:,:3]+bounds[:,3:])/2;rad=bounds[:,3:]-mid
 seen=set();worst={};floor=(1000,);num=0;park=[];mx=0
 for step,(stage,q) in enumerate(sequence(name,n)):
  t=motion11(q,name)
  for s in range(1,9):t['web'+str(s)]=motion(s,q[4]*OPEN)
  trans=np.stack([t[g][:3] for g in groups])
  p=trans[:,:,:3];midp=(p@mid[:,:,None])[:,:,0]+trans[:,:,3];rp=(abs(p)@rad[:,:,None])[:,:,0]
  lo=midp-rp;hi=midp+rp
  mask=np.all(np.minimum(hi[ii],hi[jj])-np.maximum(lo[ii],lo[jj])>1e-4,axis=1)
  done={};rel={}
  def get(i):
   if i not in done:done[i]=data[i].transform(trans[i])
   return done[i]
  for i in np.where(lo[:count,2]<floor[0])[0]:
   h=get(i).bounding_box()[2]
   if h<floor[0]:floor=(h,keys[i],step)
  if step==0:
   a=np.array([get(i).bounding_box() for i in range(count)])
   print('Initial XYZ mm:',a[:,:3].min(0).round(2),a[:,3:].max(0).round(2),flush=True)
  for i,j in zip(ii[mask],jj[mask]):
   g,h=groups[i],groups[j]
   if (g,h) not in rel:rel[g,h]=(np.linalg.inv(t[g])@t[h]).round(5).tobytes() if g!=h else 1
   key=(i,j,rel[g,h])
   if key in seen:continue
   seen.add(key)
   v=get(i)^get(j);vol=v.volume()
   if vol>.005:
    k=(keys[i],keys[j])
    if k not in worst:print('overlap',step,k,round(vol,3),dims(v),flush=True)
    if vol>worst.get(k,(0,))[0]:worst[k]=(vol,dims(v),step)
  if step%100==0:print('pose',step,len(seen),'distinct checks',flush=True)
 print('Arm components',count,'body and shutter',len(b),'samples',step+1,'minimum z',floor)
 print('Conflicts above 0.005 cubic mm',len(worst))
 for k,v in worst.items():print(*k,round(v[0],3),v[1],v[2])
 if worst:sys.exit(1)
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2])
