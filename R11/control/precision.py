"""Offline R11 kinematics and calibration math. No I/O or motor enable routine.
Angles in radians here. Axes X (lateral), Y (rear), Z (up). Positions in mm.
"""
from dataclasses import dataclass
from math import cos,sin,asin,pi,isfinite
import numpy as np
PARK=np.radians([163.,-139.5,199.5])
def checked(values,n):
 a=np.asarray(values,dtype=float)
 if a.shape!=(n,) or not np.isfinite(a).all():raise ValueError('invalid vector')
 return a
def shortest(x):return (x+pi)%(2*pi)-pi
def angle_readback(raw,raw_at_jig,signs,last):
 """Choose nearest continuous branch. Start ONLY with verified jig pose and three home witnesses."""
 raw=checked(raw,3);z=checked(raw_at_jig,3);s=checked(signs,3);last=checked(last,3)
 if not np.all(abs(s)==1):raise ValueError('axis polarity')
 return last+shortest(PARK+s*(raw-z)-last)
def field_correction(target,direction,offset_plus,offset_minus,limit):
 """Offset = independently measured target minus attained angle for each approach direction."""
 target=checked(target,3);d=checked(direction,3);a=checked(offset_plus,3);b=checked(offset_minus,3)
 if not np.isin(d,[-1,1]).all() or not isfinite(limit) or limit<0 or np.max(np.abs([a,b]))>limit:raise ValueError('recalibrate reversal error')
 return target+np.where(d>0,a,b)
def joint_gravity(origins,parts):
 """Signed holding moments about X. Each part is (last moving axis 0..2, kg, world-Y mm)."""
 y=checked(origins,3);m=np.zeros(3)
 for j,kg,pos in parts:
  if j not in (0,1,2) or kg<0 or not np.isfinite([kg,pos]).all():raise ValueError('mass coordinates')
  m[:j+1]+=kg*9.80665*(pos-y[:j+1])/1000
 return m
def opening(size,mm):
 L,hi={'Small':(36,48),'Medium':(55,88),'Large':(80,134)}[size]
 if not 3<=mm<=hi:raise ValueError('outside CAD limits')
 a=asin(mm/(2*L))
 return np.array([a,-a]) # left and right mechanical link rotations, no servo pulse mapping
def squeeze(raw,cal,request,hard_limit):
 """Two independent sensor curves. Advice only, using increasing ADC with pressure."""
 vals=checked(raw,2);f=[]
 if not 0<request<hard_limit or not isfinite(hard_limit) or len(cal)!=2:raise ValueError('uncalibrated')
 for v,pairs in zip(vals,cal):
  p=np.asarray(pairs,float)
  if p.ndim!=2 or p.shape[1]!=2 or len(p)<3 or not np.isfinite(p).all() or np.any(np.diff(p,axis=0)<=0) or p[0,1]!=0 or p[-1,1]<hard_limit:raise ValueError('invalid force table')
  if not p[0,0]<=v<=p[-1,0]:return 'FAULT',None
  f.append(float(np.interp(v,*p.T)))
 if max(f)>=hard_limit:return 'OVERLOAD',f
 if min(f)>=request:return 'BOTH_CONTACT',f
 if max(f)>=request:return 'ONE_CONTACT_PAUSE',f
 return 'BELOW_TARGET',f
def plane_map(fiducials,xy):
 """Least-squares homography. Use lens-corrected pixels on one calibrated plane."""
 uv=np.asarray(fiducials,float);p=np.asarray(xy,float)
 if uv.shape!=p.shape or uv.ndim!=2 or uv.shape[1]!=2 or len(p)<4 or not np.isfinite([uv,p]).all():raise ValueError('bad correspondences')
 A=[];b=[]
 for (u,v),(x,y) in zip(uv,p):
  A.extend([[u,v,1,0,0,0,-u*x,-v*x],[0,0,0,u,v,1,-u*y,-v*y]]);b.extend([x,y])
 m,_,rank,_=np.linalg.lstsq(A,b,rcond=None)
 if rank!=8:raise ValueError('degenerate plane')
 return np.append(m,1).reshape(3,3)
def image_xy(H,pixel):
 a=H@np.append(checked(pixel,2),1)
 if not np.isfinite(a).all() or abs(a[2])<1e-8:raise ValueError('horizon')
 return a[:2]/a[2]
@dataclass(frozen=True)
class Interlocks:
 attachment:str
 homes:tuple
 locks_applied:tuple
 feedback_fresh:bool=False
 stopped:bool=False
 no_payload:bool=False
 jaws_at_minimum:bool=False
 shutter_clear:bool=False
 axis_fault:bool=True
 jig_removed:bool=False
 hook_secured:bool=False
def shutter_review(s,q,tolerance):
 """Offline predicate only. A real safety circuit and independent sensing are still required."""
 if s.attachment not in ['Bare','Hook','Small','Medium','Large']:return False
 if s.attachment=='Hook' and s.hook_secured is not True:return False
 if s.attachment in ['Small','Medium','Large'] and s.jaws_at_minimum is not True:return False
 if s.axis_fault is not False:return False
 for row in (s.homes,s.locks_applied):
  if type(row) is not tuple or len(row)!=3 or not all(x is True for x in row):return False
 if not all(k is True for k in [s.feedback_fresh,s.stopped,s.no_payload,s.shutter_clear,s.jig_removed]):return False
 tol=checked(tolerance,3)
 return bool(np.all(tol>0) and np.all(abs(checked(q,3)-PARK)<=tol))

def point_yz(q, local_yz):
 """World coordinates (mm) in the pitch plane, relative joint angles in radians."""
 a,b,c=np.cumsum(checked(q,3))
 y,z=checked(local_yz,2)
 return np.array([23-139*sin(a)-174*sin(b)+y*cos(c)-z*sin(c),
                  281+139*cos(a)+174*cos(b)+y*sin(c)+z*cos(c)])

def sensitivity(q,local_yz):
 """2 by 3 Jacobian at a point fixed to the tool, in mm/rad."""
 a,b,c=np.cumsum(checked(q,3))
 target=point_yz(q,local_yz)
 shoulder=np.array([23.,281.])
 elbow=shoulder+139*np.array([-sin(a),cos(a)])
 wrist=elbow+174*np.array([-sin(b),cos(b)])
 dy,dz=(target-np.array([shoulder,elbow,wrist])).T
 return np.array([-dz,dy])
