"""Offline supervisory interlock. No actuator I/O. One roller with independent left and right sensing in normalized counts from 0 to 178."""
from dataclasses import dataclass,replace
from math import isfinite
from controller import Cycle,Order,keys,motors

@dataclass(frozen=True)
class DoorState:
 timestamp:float
 left:float
 right:float
 both_open:tuple
 both_closed:tuple
 clear:bool
 jam:bool=False
 display_attached:bool=False
@dataclass(frozen=True)
class Request:
 phase:str
 direction:int=0 # +1 open, -1 close, 0 hold
 arm:Order=Order('inhibit',(),apply_brakes=True)
 fault:str=''

class DoorCycle:
 def __init__(self,path=keys):
  self.cycle=Cycle(path)
  self.phase='start';self.fault='';self.since=0.;self.last=None
 def stop(self,why):
  self.fault=why
  return Request('fault',fault=why)
 def tick(self,now,f,d):
  if self.fault:return self.stop(self.fault)
  if not all(map(isfinite,(now,d.timestamp,f.t,d.left,d.right,*f.p))) or not 0<=now-d.timestamp<=.08 or not 0<=now-f.t<=.08 or (self.last is not None and not 0<now-self.last<=.08):return self.stop('feedback')
  self.last=now
  if f.estop or not f.brakes_ready or not f.homed or f.hot or f.overload:return self.stop('drive')
  if not d.clear or d.jam:return self.stop('obstructed')
  if d.display_attached:return self.stop('remove_display')
  if len(d.both_open)!=2 or len(d.both_closed)!=2 or len(f.p)!=10:return self.stop('inputs')
  if abs(d.left-d.right)>5:return self.stop('skew')
  for angle,opened,closed in zip((d.left,d.right),d.both_open,d.both_closed):
   if not -.2<=angle<=178.2 or opened!=(angle>=177.95) or closed!=(angle<=.05):return self.stop('switch')
  parked=all(abs(x-z)<=.12 for x,z in zip(f.p,motors(keys[0][1])))
  if self.phase!='arm' and not parked:return self.stop('unparked')
  if self.phase=='start':
   if not all(d.both_closed):return self.stop('start_open')
   self.phase='opening';self.since=now
  if self.phase in ('opening','closing') and now-self.since>4:return self.stop('timeout')
  if self.phase=='opening':
   if not all(d.both_open):return Request('opening',1)
   self.phase='arm'
  if self.phase=='arm':
   if not all(d.both_open):return self.stop('lost_open')
   cmd=self.cycle.tick(replace(f,clear=f.clear and all(d.both_open)),now)
   if cmd.fault:return self.stop(cmd.fault)
   if cmd.phase!='done':return Request('arm',0,cmd)
   if not parked or not cmd.apply_brakes:return self.stop('not_seated')
   self.phase='closing';self.since=now
  if self.phase=='closing':
   if not all(d.both_closed):return Request('closing',-1)
   self.phase='done'
  if not all(d.both_closed):return self.stop('lost_closed')
  return Request('done')
