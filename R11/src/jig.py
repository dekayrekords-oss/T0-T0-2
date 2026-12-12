from world import *
from path11 import *
meta=json.load(open('CAD/core.json'));tr=motion11(frames('Bare')[0],'Bare')
parts={k:read('CAD/parts/'+k+'.stl').transform(tr[g][:3]) for k,(g,*_) in meta.items()}
def pos(k):
 v=parts[k]
 x,y,z,X,Y,Z=v.bounding_box()
 return (y+Y)/2,(z+Z)/2,X
edges={'E_elbow_case':(-4.5,2.85),'A_keel':(-53.5,4.75),'D_shoulder':(-4.5,4.25),'F_elbow':(6.5,3.8),'H_wrist':(63.35,2.85)}
def test(k):
 y,z,X=pos(k);start,r=edges[k[:-3]]
 od=r+1.55
 v=cyl(start+.12,70.1,y,z,od)-cyl(start-.1,X+.55,y,z,r+.27)
 hits=[]
 for name,w in parts.items():
  a=np.array(v.bounding_box());b=np.array(w.bounding_box())
  if min(np.minimum(a[3:],b[3:])-np.maximum(a[:3],b[:3]))>.001 and (v^w).volume()>.001:hits.append(name)
 return hits
if __name__=='__main__':
 for k in meta:
  if k[:-3] in edges:print(k,np.round(pos(k)[:2],1),test(k))
def fixture():
 names=['A_keel_02','A_keel_03','E_elbow_case_05','E_elbow_case_01','F_elbow_03','F_elbow_06','H_wrist_01','H_wrist_04']
 centers=np.array([pos(k)[:2] for k in names])
 jig=M()
 for i,j in [(0,1),(1,2),(2,5),(5,4),(4,3),(0,6),(6,7),(7,0),(0,4),(4,6)]:
  jig+=M.hull_points(np.array([[x,y+dy,z+dz] for x in [70,76] for y,z in centers[[i,j]] for dy,dz in [(-4,-4),(-4,4),(4,-4),(4,4)]]))
 for k in names:
  y,z,X=pos(k);start,r=edges[k[:-3]]
  assert not test(k)
  post=cyl(start+.12,76,y,z,r+1.55)-cyl(start-.1,X+.55,y,z,r+.27)
  jig+=post
  jig-=cyl(start-.1,77,y,z,r-1)
 print('Locations in mm, bench only. Slip over heads from +X with wrist bare.')
 for k in names:print(k,np.round(pos(k),3))
 assert len(jig.decompose())==1
 assert all((v^jig).volume()<.005 for v in parts.values())
 print('No interference with parked arm. Remove before motion.')
 save(jig,'CAD/Datum_installed.stl')
 j=jig.rotate([0,90,0]);save(j.translate(-np.array(j.bounding_box()[:3])),'Print/06_precision/Clocking_bridge.stl')
if __name__=='__main__':fixture()
