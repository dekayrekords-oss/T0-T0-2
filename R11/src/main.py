import kit as k
from kit import *
from path11 import *
from copy import deepcopy
FN=Path('Print')
def trim(v):
 if isinstance(v,cq.Workplane):v=v.val()
 assert v.isValid() and len(v.Solids())==1
 return v
def put(key,g,c,a,kind='hardware',folder=None,rot=0):
 v=trim(a)
 save(key,g,c,v,kind,axis=True)
 if folder:
  if rot:v=v.rotate((0,0,0),(0,1,0),rot)
  b=v.BoundingBox()
  v=v.translate((-b.xmin,-b.ymin,-b.zmin))
  v.exportStl(str(FN/folder/(key+'.stl')),tolerance=.025,angularTolerance=.13,relative=False)
def yz(a):return a.val().rotate((0,0,0),(1,1,1),120)
def cube(x,X,y,Y,z,Z,r=0,axis='X'):
 v=Q('XY').box(X-x,Y-y,Z-z).translate(((X+x)/2,(Y+y)/2,(Z+z)/2))
 return v.edges('|'+axis).fillet(r) if r else v
def rod(x,X,y,z,r):return Q('YZ',origin=(x,y,z)).circle(r).extrude(X-x)
def vert(z,Z,x,y,r):return Q('XY',origin=(x,y,z)).circle(r).extrude(Z-z)
def drill(a,pts,d,x=0,X=90):
 for y,z in pts:a=a.cut(rod(x,X,y,z,d/2))
 return a
def press(k,g,c,v,folder='05_tools',rot=-90):put(k,g,c,v,'print',folder,rot)
def mag(k,g,x,y,z):put(k,g,'brass',rod(x,x+2,y,z,2),'magnet')
def brake(id,g,ref,x,r,w,a):
 # Formed open steel band and lining, sprung-latch and anchor space. Released geometry.
 y,z=ref
 def rot(v):return v.rotate((0,y,z),(1,y,z),a)
 for n,c,inner,outer in [('liner','grip',r+.32,r+.92),('strap','steel',r+.92,r+1.42)]:
  b=rod(x,x+w,y,z,outer).cut(rod(x-.1,x+w+.1,y,z,inner)).cut(cube(x-.1,x+w+.1,y,y+outer+1,z-6,z+6))
  if n=='strap':
   edge=math.sqrt((r+.92)**2-36)
   end=r+7
   for lo,hi in [(-7.8,-6),(6,7.8)]:
    b=b.union(cube(x,x+w,edge,end,z+lo,z+hi))
   if id=='S_brake':
    b=b.union(cube(x,x+w,r+6,r+9,z-2,z+7.8))
   elif id=='E_brake':
    b=b.union(cube(x,x+w,r+6,r+12,z-2.4,z+7.8)).cut(rod(x-1,x+w+1,30*cos(radians(a))+10*sin(radians(a)),z-30*sin(radians(a))+10*cos(radians(a)),1.56))
   else:
    b=b.union(cube(x,x+w,r+5.5,r+7,z-2,z+7.8))
    b=b.union(cube(x+w-.1,58.6,35.5,35.88,z-1.5,z+1.5))
  if id=='W_brake':b=b.intersect(rod(45,60,0,0,36.2))
  put(id+'_'+n,g,c,rot(b),'brake')
 # axial spring and cable guide envelopes between the two return tabs
 put(id+'_spring_space',g,'amber',rot(vert(z-6,z+6,x+w/2,r+3.0,1.4)),'reserve')
 put(id+'_cable_space',g,'blue',rot(vert(z-6,z+6,x+w/2,r+4.95,.48)),'reserve')
def precision():
 colors['grip']='2a3540';colors['amber']='f1b52e';colors['glass']='0e3240';colors['red']='c25238'
 # Magnets recessed in moving output and fixed Hall pickup at parked alignment.
 for label,g,ref,y,z,angle,x,X,z0 in [('S','upper','base',12,45,163,-9.25,-14.5,0),('E','fore','upper',11,31,-139.5,1.75,-4.5,139)]:
  mag(label+'_home_target',g,x,y,z)
  _,Y,Z,_=T(angle)@np.array([0,y,z,1])
  put(label+'_home_sensor',ref,'blue',rod(X,x-1.8,Y,Z+z0,3.25),'sensor')
 mag('W_home_target','hand',58.6,-10,30.5)
 _,y,z,_=T(199.5)@np.array([0,-10,30.5,1])
 # Thin collar on wrist housing, with Hall pickup bonded to the outside.
 put('W_stator_collar','fore','steel',yz(ring(46,9,0,174,30,28.55)))
 put('W_home_sensor','fore','blue',rod(55,56.8,y,174+z,3.15),'sensor')
 brake('S_brake','base',(0,0),-14.45,30,4.35,21)
 brake('E_brake','upper',(0,139),-4.45,22,4.3,18)
 brake('W_brake','hand',(0,0),46.6,30,4.0,90)
 # Links from band release keep-outs to carrier, front face fixing positions.
 a=rect(-14.5,4.2,39,57,-4,4,2).rotate((0,0,0),(0,0,1),21)
 a=bore(a,[pat(53,10,21)[0]],4.4)
 save('S_reaction_lug','base','alloy',a,'brake')
 screw('S_lug_bolt','base',[pat(53,10,21)[0]],-10.3,4,8,-1,4.2,6)
 # Elbow lock has a tapped M3 anchor at the plate.
 put('E_lug_pin','upper','steel',rod(-9.1,.25,30,149,1.49),'fastener')
 # Wrist reaction tab attached at the upper edge of the rotor carrier.
 # Ring guarding and lug detail are fit representations, not certified braking hardware.
def ledger(tag):
 json.dump(META,open('CAD/parts.json','w'),indent=1)
 json.dump(colors,open('CAD/palette.json','w'))
 for name,rows,header in [('Fasteners',BOLTS,['group','qty','size','head','stack_mm','penetration_or_projection_mm','depth_or_allowance_mm']),('Plates',CUT,['part','stock_mm','width_mm','height_mm','mass_g','file'])]:
  with open('Metal/'+name+'.csv','w') as f:
   w=csv.writer(f);w.writerow(header);w.writerows(rows)
def step(file,names,t,origin=False):
 a=cq.Assembly(name='R11_'+file)
 for name in names:
  v=P[name];mat=t[G[name]]
  if not origin:v=v.rotate((0,0,0),(1,0,0),math.degrees(math.atan2(mat[2,1],mat[1,1]))).translate(tuple(mat[:3,3]))
  rgb=colors[META[name][1]]
  a.add(v,name=name,color=cq.Color(*[int(rgb[i:i+2],16)/255 for i in [0,2,4]]))
 a.save('CAD/'+file+'.step')
 print(file,len(names),flush=True)
def core():
 build();precision()
 ledger('core')
 json.dump(META,open("CAD/core.json","w"))
 step('Core',P,motion11(frames('Bare')[0],'Bare'))
if __name__=='__main__':core()
