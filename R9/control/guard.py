"""R9 offline interlock study. Commands are observations for a simulator only."""
from pathlib import Path
import json, math, statistics
from dataclasses import dataclass
ROOT=Path(__file__).resolve().parent.parent
def layout(s):return json.loads((ROOT/s/'layout.json').read_text())
def names(s,predicate):return tuple(k for k,v in layout(s).items() if predicate(k,v))
TOF=names('Body',lambda k,v:v[1]=='sensor')
BODY=names('Body',lambda k,v:v[1]=='sense')
LINK=names('Atlas',lambda k,v:'_touch_' in k)
JAW=names('Atlas',lambda k,v:'FSR' in k)
BRACE=names('Display',lambda k,v:k.startswith('reaction_FSR'))
BACK=names('Display',lambda k,v:k.startswith('back_FSR'))
ALL=BODY+LINK+JAW+BRACE+BACK
assert len(TOF)==11 and len(set(ALL))==30
class Service:
 def __init__(self):self.offsets={}
 def removed(self,socket):
  if socket not in TOF:raise ValueError('socket')
  self.offsets.pop(socket,None)
 def calibrate(self,socket,serial,samples,reference=400):
  self.removed(socket)
  if not serial or not 100<=reference<=1000 or len(samples)!=15 or any(not math.isfinite(v) or v<=0 for v in samples):return False
  med=statistics.median(samples)
  if abs(med-reference)>20 or max(samples)-min(samples)>10:return False
  self.offsets[socket]=(serial,reference-med)
  return True
 def correct(self,now,scans):
  if set(scans)!=set(TOF) or set(self.offsets)!=set(TOF):return None
  out={}
  for k,(serial,t,r,valid) in scans.items():
   known,dx=self.offsets[k]
   if serial!=known or not valid or not 0<=now-t<=.10 or not math.isfinite(r) or min(r,r+dx)<=0:return None
   out[k]=r+dx
  return out
def sense(v,tare,tablet):
 """Synthetic ADC counts only. A separate line monitor detects a broken lead."""
 req=ALL if tablet else BODY+LINK+JAW
 if any(k not in v or k not in tare or not 0<v[k]<4095 or not 0<tare[k]<4095 or v[k]-tare[k]<-80 for k in req):return 'invalid'
 d={k:v[k]-tare[k] for k in req}
 if max(d[k] for k in BODY+LINK)>150:return 'contact'
 if max(d[k] for k in JAW)>1200:return 'jaw_overload'
 if tablet:
  if max(d[k] for k in JAW)>150:return 'blocked_hand'
  if max(d[k] for k in BRACE+BACK)>900 or max(d[k] for k in BRACE)-min(d[k] for k in BRACE)>450:return 'brace_overload'
  if min(d[k] for k in BRACE)<25:return 'loose_brace'
  if max(d[k] for k in BACK)>110:return 'touch'
 return 'normal'
@dataclass(frozen=True)
class Feedback:
 timestamp:float
 shoulder:float
 upper:float
 middle:float
 inner:float
 tilt:float
 stopped:bool
 brakes:bool
 stowed_switch:bool
 seated_switch:bool
 support:bool
 clear:bool
 tether:bool
 power:bool
 attached:bool
 aligned:bool # independent confirmation of all remaining joints and through bores
class Tablet:
 """External supervisor owns slow motion. Never remove support while servicing."""
 def __init__(self):
  self.phase='raising';self.last=None;self.since=None;self.fault=''
 def stop(self,reason):
  self.fault=reason;self.phase='fault';return 'brake_inhibit'
 def step(self,now,f,pressure,ranges,release=False,load_taken=False):
  if self.fault:return 'brake_inhibit'
  if not 0<=now-f.timestamp<=.08 or (self.last is not None and not 0<now-self.last<=.08):return self.stop('stale')
  self.last=now
  if not all((f.power,f.support,f.tether,f.clear,f.attached,ranges)):return self.stop('precondition')
  if pressure not in ('normal','touch') or pressure=='touch' and self.phase!='locked':return self.stop('pressure')
  if f.stowed_switch and f.seated_switch:return self.stop('switch')
  if not (87.7<=f.shoulder<=103.3 and abs(f.upper-53)<.25 and -.15<=f.middle<=52.15 and -.15<=f.inner<=52.15 and abs(f.inner-f.middle)<.25 and abs(f.tilt-12)<1):return self.stop('tracking')
  at_top=abs(f.shoulder-88)<.2 and abs(f.middle-52)<.12 and abs(f.inner-52)<.12
  if self.phase=='raising':
   if not f.stowed_switch or f.seated_switch:return self.stop('premature_lock')
   if not at_top:return 'lift_permitted'
   self.phase='settling';self.since=now
  if not at_top:return self.stop('drift')
  if self.phase=='settling':
   if not f.stowed_switch or f.seated_switch:return self.stop('premature_lock')
   if now-self.since>1:return self.stop('settle_timeout')
   if not(f.stopped and f.brakes and f.aligned):return 'stop_apply_brakes'
   self.phase='inserting';self.since=now
  if not(f.stopped and f.brakes and f.aligned):return self.stop('lost_hold')
  if self.phase=='inserting':
   if now-self.since>1:return self.stop('lock_timeout')
   if not f.seated_switch:return 'engage_pin'
   self.phase='locked'
  if self.phase=='locked':
   if not f.seated_switch:return self.stop('lost_pin')
   if not(release and load_taken and pressure=='normal'):return 'touch' if pressure=='touch' else 'hold'
   self.phase='unlocking';self.since=now
  if not load_taken or not release:return self.stop('unload_lost')
  if now-self.since>1:return self.stop('unlock_timeout')
  if f.stowed_switch:return 'supported_handoff'
  return 'retract_pin'
if __name__=='__main__':
 (ROOT/'Guard/channels.json').write_text(json.dumps({'tof':TOF,'contact':{str(i):k for i,k in enumerate(ALL)}},indent=2))
