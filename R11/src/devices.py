from tools11 import *
def axisY(x,y,Y,z,r):
 return Q('XZ',origin=(x,Y,z)).circle(r).extrude(Y-y)
def tab():return mounts().union(cube(37,51,-11,11,38,55,2))
def device(n):
 if n=='Camera':
  a=tab().union(cube(14,51,-21,21,55,62,4,'Z')).cut(vert(50,66,29,0,3.4))
  a=a.union(cube(35,49,-11,11,45,56,1)).cut(vert(47,56,29,0,9.4))
  for j in [-15,15]:a=a.cut(cube(18,34,j-2,j+2,54,65,1.7,'Z'))
  toolplate('CAM_14_20_deck',a)
  put('CAM_quarter_20','tool','steel',vert(55,67,29,0,3.175).union(vert(50.5,55,29,0,8.6)),'fastener')
  press('CAM_rubber','tool','grip',cube(14,50,-10,10,62,63.5,3,'Z').cut(vert(61,65,29,0,4)),rot=0)
 elif n=='Phone':
  # A2140 puck. Side-facing cable leaves toward +X via slot. Eyelet on left.
  a=tab().union(cube(13,50,-7,4,47,124,3,'Y'))
  a=a.union(axisY(30,-7,4,143,33))
  a=a.union(cube(-27,9,-7,4,134,152,6,'Y')).cut(axisY(-18,-8,6,143,3.4))
  a=a.cut(axisY(30,-9,-2,143,28.35)).cut(axisY(30,-9,5,143,17))
  a=a.cut(cube(54,67,-9,1,139,147))
  a=a.union(cube(51,61,1,5,134,152,2,'Y'))
  a=a.cut(axisY(56,0,6,137,1.3)).cut(axisY(56,0,6,149,1.3))
  toolplate('MAG_puck_carrier',a)
  put('MAG_A2140_fit','tool','ice',axisY(30,-7.3,-2,143,27.95),'device')
  put('MAG_lead','tool','slate',rod(58,89,-4.2,143,1.6),'device')
  phone=cube(-9,69,-16.3,-7.3,63,223,9,'Y')
  eye=cube(-25,-5,-15.5,-9,119,133,6,'Y').cut(axisY(-18,-17,-8,126,3.4))
  put('MAG_phone_fit','tool','screen',phone.union(eye),'device')
  # Envelope of purchased 2.2 mm lanyard threaded through the phone case loop and the outboard eye.
  path=(Q('YZ',origin=(-18,0,0)).moveTo(-17,126).lineTo(6,126)
        .radiusArc((10,130),-4).lineTo(10,139).radiusArc((6,143),-4)
        .lineTo(-17,143).radiusArc((-21,139),-4).lineTo(-21,130)
        .radiusArc((-17,126),-4).close())
  loop=Q('XZ',origin=(-18,-17,126)).circle(1.1).sweep(path)
  put('MAG_case_tether','tool','copper',loop,'lanyard')
 elif n=='Tablet':
  # 20x20x1.5 square tube. M4 through hardware. Center at 1120 mm with R11 display pose.
  center=1120-(281+174*sin(radians(2)))
  a=tab().union(cube(16,44,-14,14,48,110,3))
  a=a.cut(cube(19.65,40.35,-10.35,10.35,52,115))
  tube=cube(20,40,-10,10,52,center+110,1.6,'Z').cut(cube(21.5,38.5,-8.5,8.5,51,center+111,.8,'Z'))
  pts=[(0,66),(0,96)]
  a=drill(a,pts,4.5);tube=drill(tube,pts,4.5)
  toolplate('PAD_socket',a)
  screw('PAD_saddle','tool',pts,44,4,35,-1,28,8);nut('PAD_saddle_nut','tool',pts,12.8,4,3.2)
  for sign,lab in [(-1,'base'),(1,'cap')]:
   def Z(r,s):return sorted((center+sign*r,center+sign*s))
   # Clip section retains the edges. Do not squeeze the glass.
   a=cube(-32,92,-16,-10,*Z(67,96),3,'Y').union(cube(-32,92,-27,-10,*Z(90,96),2,'Y'))
   a=a.union(cube(-32,92,-27,-23.5,*Z(84,96),2,'Y'))
   a=a.union(cube(16,44,-12,14,*Z(63,107),2,'X')).cut(cube(19.65,40.35,-10.35,10.35,*Z(60,110)))
   for x in [-21,81]:a=a.cut(cube(x-5,x+5,-19,-8,*Z(72,77),1.5,'Y'))
   pts=[(0,center+sign*p) for p in (72,96)]
   a=drill(a,pts,4.5);tube=drill(tube,pts,4.5)
   screw('PAD_'+lab,'tool',pts,44,4,35,-1,28,8);nut('PAD_'+lab+'_nut','tool',pts,12.8,4,3.2)
   press('PAD_'+lab+'_clip','tool','slate',a,rot=0)
   press('PAD_'+lab+'_liner','tool','blue',cube(-31.5,91.5,-23.35,-16.1,*Z(89.35,90)),rot=0)
  put('PAD_tube','tool','alloy',tube,'metal')
  put('PAD_Air5_fit','tool','screen',cube(-93.8,153.8,-22.9,-16.8,center-89.25,center+89.25,10,'Y'),'device')
 elif n=='Hook':
  # Manual through-gate, separate metal pattern
  a=rect(53.85,4.75,-17,17,34,58,2).cut(dot(53,7,0,0,37.2))
  a=a.union(rect(53.85,4.75,-18,-10,49,117,3)).union(rect(53.85,4.75,-18,19,106,117,3)).union(rect(53.85,4.75,10,19,86,117,3))
  a=bore(bore(a,[(10,40),(-10,40)],4.35),[(0,50)],4.25)
  # removable web across throat using two transverse M3 bolts 
  a=bore(a,[(-14,91),(14,91)],3.4)
  plate('HOOK_frame','tool','copper',a)
  for label,pts in [('HOOK_Q',[(-10,40),(10,40)]),('HOOK_bar',[(-14,91),(14,91)])]:
   screw(label,'tool',pts,63.35,3 if label.endswith('bar') else 4,14,-1,9.5,6)
   for i,(y,z) in enumerate(pts):
    d=3 if label.endswith('bar') else 4
    put(label+'_nut'+str(i),'tool','steel',yz(ring(50.65,3.2,y,z,3.2 if d==3 else 4,d/2+.1)))
  plate('HOOK_keeper','tool','alloy',bore(rect(58.6,4.75,-18,18,87,95,2),[(-14,91),(14,91)],3.4))
