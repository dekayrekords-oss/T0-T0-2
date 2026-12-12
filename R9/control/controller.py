"""Feedback-gated simulation core for R9. No device IO or motor enable output."""
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'studio'))
from poses import keys,heavy,art
AXES=('shoulder','elbow','wrist','upper','middle','jaw','yaw','fore_roll','tool_roll','key')
LO=(70,-176,0,0,0,0,-36,-125,-125,0)
HI=(180,50,180,53,52,33,52,125,125,1)
SPEED=(2.3,4.3,12,10,8,18,16,25,25,1.8) # degrees/s or mm/s. Planning values only.
def motors(q):
 a,b,w,e,d,j=q[:6]
 return (a,b-a,w-b,e,d/2,j,*q[6:])
def drawing(p):
 a,r,u,e,m,j=p[:6]
 return [a,r+a,u+r+a,e,m*2,j,*p[6:]]
def screw_turns(p):
 # Upper screw carries a fixed nut, so the driven screw moves opposite the nut.
 return (-p[3]/2,p[4]/2)
@dataclass(frozen=True)
class Feedback:
 t: float
 p: tuple
 inner: float # independently measured inner travel relative to the middle sleeve
 force: float # normal load at pad, N
 switches: tuple # upper home, upper extended, middle home, middle extended
 homed: bool=False
 clear: bool=False
 estop: bool=False
 release: bool=False
 key_engaged: bool=False
 brakes_ready: bool=False
 overload: bool=False
 hot: bool=False
@dataclass(frozen=True)
class Order:
 phase: str
 target: tuple
 fault: str=''
 apply_brakes: bool=False
class Cycle:
 """Construct for one explicit simulated start. Faults latch until replacement."""
 def __init__(self,path=keys):
  self.path=path
  self.n=0;self.goal=motors(path[0][1]);self.last=None;self.error=''
  self.still=[0.]*len(AXES);self.elapsed=0.;self.hold=None;self.waiting=False;self.armed=False
 def stop(self,msg):
  self.error=msg
  return Order('fault',(),msg,True)
 def tick(self,f,now):
  if self.error:return self.stop(self.error)
  if f.estop:return self.stop('emergency_stop')
  if not f.homed:return self.stop('not_homed')
  if not f.clear:return self.stop('portal_not_clear')
  if not f.brakes_ready or f.overload or f.hot:return self.stop('drive_inhibit')
  if len(f.p)!=len(AXES) or len(f.switches)!=4 or any(type(s)!=bool for s in f.switches):return self.stop('missing_input')
  if not all(isinstance(x,(float,int)) and isfinite(x) for x in (*f.p,f.t,f.inner,f.force,now)):return self.stop('bad_reading')
  dt=f.t-self.last.t if self.last else .02
  if not 0<dt<=.1 or not 0<=now-f.t<=.1:return self.stop('stale')
  if not 0<=f.force<=(120 if self.path is heavy else 45):return self.stop('force_limit')
  if any(x<l-.1 or x>h+.1 for x,l,h in zip(f.p,LO,HI)):return self.stop('travel_limit')
  if not -.1<=f.inner<=52.1 or abs(f.inner-f.p[4])>1:return self.stop('cable_desync')
  for k,i in enumerate((3,4)):
   for j,delta in enumerate((f.p[i],HI[i]-f.p[i])):
    hit=f.switches[k*2+j]
    if (hit and delta>.55) or (not hit and delta<.02):return self.stop('limit_mismatch')
  if f.p[9]>.01 and (max(f.p[4],f.inner)>.05 or not f.switches[2]):return self.stop('key_out_of_position')
  if (f.p[9]>.99)!=f.key_engaged:return self.stop('key_mismatch')
  if any(abs(x)>.1 for x in f.p[6:9]) and (f.p[3]<52.8 or f.p[4]<30 or f.p[0]>104):return self.stop('sweep_inhibit')
  if not self.last and any(abs(x-y)>.15 for x,y in zip(self.goal,f.p)):return self.stop('not_parked')
  if self.n==len(self.path):return Order('done',self.goal,apply_brakes=True)
  phase=self.path[self.n][0]
  if self.hold is not None and phase in ('lift','secure','draw','curl','carry') and f.force<(75 if self.path is heavy else 24):return self.stop('grip_loss')
  if f.force>5 and self.hold is None and phase not in ('grasp','present'):return self.stop('unexpected_contact')
  for i,(g,x) in enumerate(zip(self.goal,f.p)):
   if self.last and abs(g-x)>.08 and abs(self.last.p[i]-x)<.001:self.still[i]+=dt
   else:self.still[i]=0.
   if self.still[i]>.45:return self.stop('stall_'+AXES[i])
  self.last=f
  if self.waiting:
   if not f.release:self.armed=True
   if not (self.armed and f.release):return Order('await_release',self.goal)
   self.waiting=False; self.n+=1;self.elapsed=0
   phase=self.path[self.n][0]
  if self.n==0:
   self.n=1;self.origin=self.goal;self.progress=0.
   phase=self.path[1][0]
  self.elapsed+=dt
  target=list(motors(self.path[self.n][1]))
  if phase in ('draw','curl') and not f.key_engaged:return self.stop('key_unconfirmed')
  if phase=='grasp':target[5]=0 # force stops closure
  if phase in ('lift','secure','draw','curl','carry'):target[5]=self.hold
  duration=max(.02,max(abs(a-b)/v for a,b,v in zip(target,self.origin,SPEED)))*(1.55 if self.path is heavy and self.hold is not None else 1)
  if self.elapsed>duration*3+2:return self.stop('timeout_'+phase)
  if phase=='grasp' and f.force>=(100 if self.path is heavy else 32):
   self.hold=f.p[5];self.goal=f.p
   if not 1<=self.hold<=20:return self.stop('bad_grasp')
   return self.advance(phase)
  # Require the encoders to follow the common interpolant before advancing.
  if max(abs(x-g) for x,g in zip(f.p,self.goal))<.035:
   if self.progress>=1:
    if phase=='grasp':return self.stop('missed_grasp')
    if phase=='present':
     if f.force>1:return self.stop('release_failed')
     self.hold=None
    if phase=='carry':
     self.waiting=True;self.armed=False;self.origin=self.goal;self.progress=0.
     return Order('await_release',self.goal)
    return self.advance(phase)
   self.progress=min(1,self.progress+dt/duration)
   self.goal=tuple(a+(b-a)*self.progress for a,b in zip(self.origin,target))
  return Order(phase,self.goal)
 def advance(self,phase):
  self.n+=1;self.elapsed=0.;self.progress=0.;self.origin=self.goal
  return Order('done' if self.n==len(self.path) else phase,self.goal,apply_brakes=self.n==len(self.path))
