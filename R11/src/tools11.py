from main import *
import sys
colors.update(grip='23313b',red='c25238',amber='f1b52e',glass='0e3240',screen='283f53')
# All tools share this interface. Installed X is axial. Rear side is the service face.
def mounts():
 a=cube(50.6,58.6,-17,17,34,55,2).cut(rod(50,59,0,0,37.2))
 a=drill(a,[(0,50)],4.45)
 holes=[(-10,40),(10,40)]
 a=drill(a,holes,6.05)
 for i,(y,z) in enumerate(holes):
  put('K_insert_'+str(i),'tool','brass',yz(ring(52.6,6,y,z,3,2.06)),'hardware')
 screw('K_change','tool',holes,63.35,4,12,-1,4.75,8)
 return a
def toolplate(name,block):
 press(name,'tool','slate',block)
def ps(k,g,c,v,rot=-90):press(k,g,c,v,'04_palm',rot)
def palm():
 a=mounts().union(cube(35,51,-6,6,43,54))
 # Slide both servos in from the output side. Back is open during wiring.
 b=cube(32.3,36.3,-49,49,43,104,4)
 for j in (-18,18):b=b.cut(cube(31,37,j-10.5,j+10.5,52.6,94.6,1))
 for j in (-42,42):
  b=b.union(rod(36.3,52.35,j,84,6.5))
  b=drill(b,[(j,84)],4.55)
 # Wire channels through back, frame and side walls
 for j in [-1,1]:
  b=b.union(cube(7.5,32.3,j*32-1.5,j*32+1.5,44,103))
 b=b.union(cube(7.5,32.3,-31,31,44,46.5))
 b=b.union(cube(7.5,32.3,-31,31,101,104))
 b=b.union(cube(7.5,9.5,-31,31,45,103))
 for j in [-18,18]:
  b=b.cut(cube(6.5,13,j-5,j+5,49,60))
  for z in (65,76,87):b=b.cut(cube(6.5,10,j-7,j+7,z,z+5,1.8))
 for side,j in [('L',-18),('R',18)]:
  holes=[(j+dy,z) for dy in (-5,5) for z in (49.7,97.7)]
  b=drill(b,holes,3.45)
  for i,(y,z) in enumerate(holes):
   put(side+'_ear_insert'+str(i),'case','brass',yz(ring(32.3,4,y,z,1.69,1.05)))
  case=cube(9.5,46.5,j-10,j+10,53.1,94,1.4)
  case=case.union(cube(36.3,38.8,j-10,j+10,46.55,100.55,1))
  case=case.union(rod(46.5,48.6,j,84,6.6))
  case=drill(case,holes,2.5)
  put(side+'_MG996R','case','ink',case,'servo')
  for i,(y,z) in enumerate(holes):
   put(side+'_ear_M2x6_'+str(i),'case','steel',rod(32.8,38.8,y,z,1).union(rod(38.8,40.3,y,z,2)),'fastener')
  g=side+'drive'
  put(side+'_spline_25T',g,'steel',yz(ring(48.6,3.25,j,84,2.95,1.53)))
  horn=rod(49,52.6,j,84,5).union(rod(50.5,52.6,j,84,10.5))
  horn=drill(horn,[(j,84)],6.05,48,51.95)
  horn=drill(horn,[(j,84)],3.2)
  horn=drill(horn,[(j-7.5,84),(j+7.5,84)],3.05)
  put(side+'_disc_horn',g,'brass',horn)
  put(side+'_spline_retainer',g,'steel',rod(48.7,52.6,j,84,1.5).union(rod(52.6,54.6,j,84,2.95)),'fastener')
  screw(side+'_horn_M3',g,[(j-7.5,84),(j+7.5,84)],57.35,3,7,-1,4.75,3.1)
  v=42*(1 if j>0 else -1)
  screw(side+'_idler','case',[(v,84)],57.65,3,30,-1,25.35,6)
  put(side+'_pivot_sleeve','case','alloy',yz(ring(32.3,25.35,v,84,2.2,1.55)))
  put(side+'_pivot_nut','case','steel',yz(ring(29.9,2.4,v,84,3.18,1.55)))
 # 38 mm wrist alignment module with four short standoffs
 b=b.union(cube(9,52,-21,21,102,104,0))
 for X in (14,46):
  for j in (-16,16):
   b=b.union(vert(104,108,X,j,3.35)).cut(vert(101,109,X,j,1.05))
   b=b.cut(vert(104,108.2,X,j,1.725))
   put('Vision_insert_'+str(X)+'_'+str(j),'case','brass',vert(104,108,X,j,1.69).cut(vert(103,109,X,j,1.05)),'hardware')
   put('Vision_M2_'+str(X)+'_'+str(j),'case','steel',vert(103.6,109.6,X,j,1).union(vert(109.6,111.1,X,j,2)),'fastener')
 board=cube(11,49,-19,19,108,109.6,1,'Z')
 for X in [14,46]:
  for j in [-16,16]:board=board.cut(vert(107,111,X,j,1.2))
 put('Vision_IMX415','case','blue',board,'camera')
 put('Vision_barrel','case','ink',vert(109.6,122,30,0,8.4),'camera')
 put('Vision_glass','case','glass',vert(122,123,30,0,6),'camera')
 ps('10_twin_servo_palm','case','ice',a.union(b))
def fingers(n):
 L,H,span=SIZES[n]
 for side,j in [('L',-1),('R',1)]:
  for phase,y in [('drive',18),('follow',42)]:
   g=side+phase;yy=j*y
   a=rect(52.6,4.75,yy-4.5,yy+4.5,84,84+L).union(dot(52.6,4.75,yy,84+L,5.8))
   a=a.union(dot(52.6,4.75,yy,84,10.75 if phase=='drive' else 5.9))
   if phase=='drive':
    a=bore(bore(a,[(yy,84)],7),[(yy-7.5,84),(yy+7.5,84)],3.4)
   else:a=bore(a,[(yy,84)],4.65)
   a=bore(a,[(yy,84+L)],4.65)
   if side=='R':ps(n+'_'+phase+'_link_x2',g,'copper' if phase=='drive' else 'alloy',yz(a))
   else:put(n+'_'+side+phase,g,'copper' if phase=='drive' else 'alloy',yz(a),'print')
  g=side+'shoe'
  def sym(a,b):return sorted([a*j,b*j])
  a=cube(57.65,62.15,*sym(3.8,48),78,90,3)
  a=a.union(cube(57.65,62.15,*sym(3.8,14),84,97,2))
  # Behind the pad: channel for the force sensor flex and replaceable elastomer.
  a=a.union(cube(19,62.15,*sym(3.8,12),92,92+H,2,'Y'))
  a=a.cut(cube(18,36.5,*sym(3.7,5.2),90+H/2,94+H/2))
  for y in (18*j,42*j):
   a=drill(a,[(y,84)],3.45)
   screw(n+'_'+side+str(y)+'_pivot',g,[(y,84)],62.15,3,14,-1,9.8,5)
   put(n+'_'+side+str(y)+'_bush',g,'steel',yz(ring(52.35,5.3,y,84,2.2,1.55)))
   put(n+'_'+side+str(y)+'_nut',g,'steel',yz(ring(49.95,2.4,y,84,3.18,1.55)))
  ps(n+'_'+side+'_carrier',g,'slate',a,90)
  # pad anchored on both outer margins. FSR and button work at mid-height.
  pad=cube(19,62.15,*sym(0,2.25),92,92+H,1.5,'Y')
  for z in [92,92+H-3]:pad=pad.union(cube(19,62.15,*sym(2.25,3.8),z,z+3))
  for z in [96,88+H]:
   pad=pad.cut(cube(24,57,*sym(-.5,.85),z,z+1.4))
  ps(n+'_'+side+'_TPU_pad',g,'blue',pad,0)
  def disc(y,Y,r):
   l,h=sym(y,Y)
   return Q('XZ',origin=(40,h,92+H/2)).circle(r).extrude(h-l)
  put(n+'_'+side+'_FSR400',g,'amber',disc(3.32,3.8,3.6),'sensor')
  ps(n+'_'+side+'_button',g,'grip',disc(2.25,3.32,2.3),0)
def dump(n):
 json.dump(META,open('CAD/Tools/'+n+'.json','w'),indent=1)
 t=motion11(frames(n)[-1],n)
 step('Tools/'+n,P,t)
 with open('Metal/'+n+'_screws.csv','w') as f:csv.writer(f).writerows(BOLTS)
def clean():
 for x in [P,G,META,CUT,BOLTS]:x.clear()
if __name__=='__main__':
 for n in sys.argv[1:]:
  clean()
  if n in SIZES:palm();fingers(n)
  else:
   import devices;device=devices.device
   device(n)
  dump(n)
