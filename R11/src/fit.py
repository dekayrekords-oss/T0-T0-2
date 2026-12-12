from kit import dot,ring,pat,bore,rect,Q,save as metal,cq
from world import *
from path10 import *
import csv,math
def export(k,w):
 a=w.val();assert a.isValid() and len(a.Solids())==1,k
 u=a.BoundingBox()
 a.translate((-u.xmin,-u.ymin,-u.zmin)).exportStl('Print/00_dummies/'+k+'.stl',tolerance=.03,angularTolerance=.15,relative=False)
def dummy(code,face,stock,pr,r,case,cd,hp,dd,dow=[],pd=0,back=8):
 # Plane of output is z=face. Remove all power paths; central free turning plastic wheel on M4.
 bottom=face-8
 a=stock.cut(dot(bottom-.3,10,0,0,r+.42))
 a=bore(bore(a,[(0,0)],4.6),case,cd)
 a=bore(a,[(0,0)],12,-1,back+1)
 b=bore(bore(dot(bottom,8,0,0,r),hp,dd),[(0,0)],4.6)
 # Blind id pin locations represented by pockets. Never print locating pins into the mock output.
 if dow:b=bore(b,dow,pd,face-3,4)
 export(code+'_body',a);export(code+'_disc',b)
dummy('S04',52.7,dot(0,13.2,0,0,47).union(dot(13.2,39,0,0,60)),53,24.9,pat(53,10,21),3.3,pat(18,[45,75,105,165,195,225,285,315,345]),4.2,pat(17.93,[15,135,255]),6.2,7.2)
dummy('E06',50.5,dot(0,16,0,0,35).union(dot(16,33,0,0,44)),41,25.9,pat(41,8,22.5),2.5,pat(12,6,30),3.3,pat(12,3,0),4.2,10)
dummy('W00',52.1,dot(0,51.1,0,0,28.5),19,15.95,pat(19,4,45),2.5,pat(13.5,6,30),2.5,back=6.6)
# The extrusion and turned spacers also get unpowered replicas.
a=rect(0,72,0,25.4,0,3.175).union(rect(0,72,0,3.175,0,25.4))
for z in [11,62]:
 a=a.cut(Q('YZ',origin=(-1,15.05,z)).circle(2.8).extrude(6))
 a=a.cut(Q('XZ',origin=(14,5,z)).circle(2.8).extrude(7))
export('04_angle',a)
for k,h,r,R in [('03_column_x4',10,2.7,5),('Q_sleeve_x4',8.4,2.85,4)]:export(k,ring(0,h,0,0,R,r))
# Bridge 222 mm gauge fits a 220 square plate when diagonal.
for f in Path('Print/01_fit').glob('*.stl'):
 a=tm.load_mesh(f)
 if a.extents.max()>218:
  a.apply_transform(tm.transformations.rotation_matrix(math.pi/4,[0,0,1]));a.apply_translation(-a.bounds[0]);a.export(f)
b,l,c=body()
for k,v in c.items():
 assert len(v.decompose())==1
 save(v,'CAD/body/'+k+'.stl')
 # Keep legacy build orientation, except flat ring and relieved front wall.
 if k=='shell_front_plate':v=v.rotate([90,0,0])
 if k=='shell_torso_flank_L' or k=='shell_torso_flank_R':v=v.rotate([0,90,0])
 v=v.translate(-np.array(v.bounding_box()[:3]));save(v,'Print/03_chest/'+k+'.stl')
print('Modified torso',list(c))
