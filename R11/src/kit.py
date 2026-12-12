"""All dimensions mm. Build from R11. Sketch coordinates (y,z), extrusion along X."""
import cadquery as cq,numpy as np,math,os,json,csv
from pathlib import Path
from path10 import *
from math import pi
Q=cq.Workplane
P={};G={};BOLTS=[];CUT=[];META={}
colors=dict(ink='212b36',slate='455664',alloy='aab9c3',copper='f47729',ice='edf1ef',blue='20a29e',steel='75838e',brass='ffb449')
def dot(x,h,y,z,r):return Q('XY',origin=(0,0,x)).center(y,z).circle(r).extrude(h)
def rect(x,h,l,r,b,t,f=0):
 v=Q('XY',origin=(0,0,x)).center((l+r)/2,(b+t)/2).rect(r-l,t-b).extrude(h)
 return v.edges('|Z').fillet(f) if f else v
def poly(x,h,xy,f=0):
 v=Q('XY',origin=(0,0,x)).polyline(xy).close().extrude(h)
 return v.edges('|Z').fillet(f) if f else v
def ring(x,h,y,z,r,s):return dot(x,h,y,z,r).cut(dot(x-.2,h+.4,y,z,s))
def pat(r,n,a=0,z=0,y=0):
 return [(y+r*cos(radians(w)),z+r*sin(radians(w))) for w in ([a+360*j/n for j in range(n)] if type(n)==int else n)]
def bore(v,pts,diam,x=-110,h=205):
 t=Q('XY',origin=(0,0,x)).pushPoints(pts).circle(diam/2).extrude(h,combine=False)
 return v.cut(t)
def save(k,g,m,v,kind='metal',stock=False,axis=False):
 w=v.val() if hasattr(v,'val') else v
 if stock:l=v.val().BoundingBox()
 if not axis and not k.startswith('Q_'):w=w.rotate((0,0,0),(1,1,1),120)
 assert w.isValid() and len(w.Solids())==1,k
 P[k]=w;G[k]=g
 w.exportStl('CAD/parts/'+k+'.stl',tolerance=.035,angularTolerance=.15,relative=False)
 META[k]=[g,m,kind,round(w.Volume(),4),list(w.Center().toTuple())]
 if stock:
  a=v.translate((-l.xmin,-l.ymin,-l.zmin))
  nm=k+'_'+str(round(l.zlen,3))+'mm'
  if kind=='metal':
   face=a.faces('<Z').val();cq.exporters.export(cq.Workplane(obj=face),'Metal/'+nm+'.dxf')
   CUT.append([k,round(l.zlen,3),round(l.xlen,2),round(l.ylen,2),round(w.Volume()*.0027,1),nm+'.dxf'])
  a.val().exportStl('Print/'+('01_fit/' if kind=='metal' else '02_guards/')+nm+'.stl',tolerance=.025,angularTolerance=.13,relative=False)
def plate(k,g,m,v):save(k,g,m,v,stock=True)
def screw(k,g,pts,x,d,L,sign,stack,limit,style='button'):
 # x is the underside of the head. sign follows the shank toward the metal threads.
 heads={3:(5.7,1.65),4:(7.6,2.2),5:(9.5,2.75)}
 dh,h=heads[d];dep=L-stack
 if k=="D_shoulder":dh,h,style=8.5,5,"socket"
 assert .5<dep<limit-.09,(k,dep,limit)
 BOLTS.append([k,len(pts),'M%d x %g'%(d,L),style,round(stack,2),round(dep,2),limit])
 for i,(y,z) in enumerate(pts):
  pin=dot(x,sign*L,y,z,d/2)
  top=dot(x,-sign*h,y,z,dh/2).edges('>Z' if sign<0 else '<Z').fillet(.36*h)
  socket=Q('XY',origin=(0,0,x-sign*(h+.05))).center(y,z).polygon(6,(4 if k=="D_shoulder" else {3:2,4:2.5,5:3}[d])/.866).extrude(sign*(.63*h+.05))
  save(k+'_%02d'%(i+1),g,'steel',pin.union(top.cut(socket)),'fastener')
def nut(k,g,p,x,d,h):
 for i,(y,z) in enumerate(p):
  a=Q('XY',origin=(0,0,x)).center(y,z).polygon(6,(8 if d==5 else 7)/.866).extrude(h)
  save(k+str(i+1),g,'steel',bore(a,[(y,z)],d+.1,x-1,h+2),'fastener')
def motor(k,g,v):
 save(k,g,'ink',v,'actuator')
def build():
 # Horizontal adapter at the original lower ring. Q components use XYZ.
 top=bore(rect(-162.8,4.75,-154,-66,-53,19,5),rails+foot,5.6,-167,14)
 under=bore(rect(-175.95,4.75,-154,-126,-53,9,5),rails,5.6,-178,9)
 plate('Q_15_bridge','base','alloy',top)
 plate('Q_16_understrap','base','alloy',under)
 for i,(x,y) in enumerate(rails):
  save('Q_sleeve'+str(i),'base','alloy',ring(-171.2,8.4,x,y,4,2.85),'hardware')
 screw('Q_anchor','base',rails,-158.05,5,25,-1,17.90,8);nut('Q_nut','base',rails,-179.95,5,4)
 screw('Q_foot','base',foot,-154.875,5,14,-1,7.925,7);nut('Q_footnut','base',foot,-166.8,5,4)
 # RS04, +X output. Set OEM shaft z0 at -39.5.
 sr=pat(53,10,21);so=pat(18,[45,75,105,165,195,225,285,315,345]);si=pat(17.93,[15,135,255])
 # Fixed mount, braced through the left side to a metal test fixture.
 p=[(y,z) for y in [-49,50] for z in [-48,47]]
 a=rect(-58.25,4.75,-59,59,-59,58,9).union(dot(-58.25,4.75,0,0,59))
 a=bore(bore(bore(a,[(0,0)],95.5),sr,4.5),p,5.6)
 plate('01_reaction','base','alloy',a)
 b=rect(-73,4.75,-59,59,-158.05,57,8)
 b=bore(bore(b,[(0,0)],96),p,5.6)
 b=b.cut(rect(-74,7,-45,55,-123,-68,10))
 ft=[(-42,-143),(9,-143)]
 b=bore(b,ft,5.6)
 plate('02_keel','base','slate',b)
 for i,(y,z) in enumerate(p):save('03_column_'+str(i+1),'base','alloy',ring(-68.25,10,y,z,5,2.7),'hardware')
 screw('A_keel','base',p,-53.5,5,25,-1,19.5,7);nut('A_nut','base',p,-77,5,4)
 screw('B_stator','base',sr,-58.25,4,10,1,4.75,6)
 # Angle 1 x 1 x 1/8 in. Two vertical holes are through the foot only.
 ang=rect(-76.175,3.175,-53,19,-158.05,-132.65).union(rect(-98.4,25.4,-53,19,-158.05,-154.875))
 for y,z in ft:ang=ang.cut(cq.Workplane('XZ',origin=(y,-152,-87)).circle(2.8).extrude(10))
 ang=bore(ang,ft,5.6)
 save('04_fixture_angle','base','alloy',ang,'hardware')
 screw('C_angle','base',ft,-68.25,5,14,-1,7.925,8);nut('C_nut','base',ft,-80.175,5,4)
 h=dot(-66.7,13.2,0,0,47).union(dot(-53.5,39,0,0,60)).union(dot(-14.5,.5,0,0,25))
 h=bore(h,[sr[0]],4.1,-20.5,6.2)
 h=bore(bore(h,sr,4.05,-53.6,6.1),so,5.05,-20.5,7)
 motor('S_RS04','base',h.cut(dot(-21,8,0,0,25)))
 save('S_output','upper','slate',bore(dot(-20.95,6.95,0,0,24.95),so,5.05,-20.5,7),'output')
 # Servo flange to upper link. Through relief for three locating pins.
 a=bore(bore(ring(-14,4.75,0,0,30,9.5),so,5.5),si,6.6)
 plate('05_index','upper','copper',a)
 for i,(y,z) in enumerate(si):save('S_key'+str(i),'upper','steel',dot(-14,3,y,z,3),'hardware')
 es=pat(41,8,22.5,139);eo=pat(12,6,30);ei=pat(12,3,0)
 a=dot(-9.25,4.75,0,0,26).union(rect(-9.25,4.75,-19,19,0,139)).union(ring(-9.25,4.75,0,139,47,28))
 a=bore(bore(bore(bore(a,so,5.5),es,3.4),[(0,139)],56),[(0,0)],18)
 a=a.cut(rect(-10,6,-7,7,32,84,6))
 a=bore(a,[(12,45)],4.15)
 a=bore(a,[(30,149)],3.1)
 plate('06_humerus','upper','ice',a)
 screw('D_shoulder','upper',so,-4.5,5,14,-1,9.5,6.5)
 screw('E_elbow_case','upper',es,-4.5,3,12,-1,4.75,8.5)
 a=dot(-58.25,16,0,139,35).union(dot(-42.25,33,0,139,44)).union(dot(-9.25,1.5,0,139,26))
 a=bore(bore(a,es,3.05,-17.75,9),pat(12,6,30,139),4.06,-13.75,6.3)
 motor('E_RS06','upper',a.cut(dot(-14,7,0,139,26)))
 save('E_output','fore','slate',bore(dot(-13.95,6.2,0,0,25.95),eo,4.06,-13.75,6.3),'output')
 for n in range(2):
  a=bore(bore(ring(-7.75+4.75*n,4.75,0,0,22,6),eo,4.5),ei,4.6)
  plate('07_elbow_ring_'+str(n+1),'fore','copper',a)
 wr=pat(19,4,45,174);wo=pat(13.5,6,30);wi=pat(12.23,3,0)
 a=dot(1.75,4.75,0,0,21).union(rect(1.75,4.75,-16,16,0,174)).union(dot(1.75,4.75,0,174,27))
 a=a.cut(rect(1,6,-6,6,28,140,5.5))
 a=bore(bore(bore(bore(a,eo,4.5),wr,3.4),[(0,0)],12),[(0,174)],25)
 a=bore(a,[(11,31)],4.15)
 plate('08_forearm','fore','ice',a)
 screw('F_elbow','fore',eo,6.5,4,18,-1,14.25,6)
 screw('G_wrist_case','fore',wr,1.75,3,8,1,4.75,4)
 a=dot(6.5,51.1,0,174,28.5).union(dot(57.6,1,0,174,16))
 a=bore(bore(a,wr,3.05,6.4,4.1),pat(13.5,6,30,174),3.05,53.6,6)
 motor('W_RS00','fore',a.cut(dot(53,6,0,174,16)))
 save('W_output','hand','slate',bore(dot(53.05,5.55,0,0,15.95),wo,3.05,53.6,6),'output')
 # Common landing. No tool change disturbs the six RS00 screws.
 a=dot(58.6,4.75,0,0,21).union(rect(58.6,4.75,-17.5,17.5,0,55,4))
 a=bore(bore(bore(bore(a,wo,3.4),[(0,0)],12),[(10,40),(-10,40)],4.4),[(0,50)],4.2)
 a=bore(a,[(-10,30.5)],4.15)
 plate('09_wrist_land','hand','copper',a)
 screw('H_wrist','hand',wo,63.35,3,8,-1,4.75,5)
 save('H_locator','hand','steel',dot(54.35,9,0,50,2),'hardware')
