from hatch import *
from trace import feedback
def state(t,a):
 return DoorState(t,a,a,(a>=177.95,)*2,(a<=.05,)*2,True)
def test():
 pos=motors(keys[0][1]);a=0.;gate=DoorCycle();seen=set();cloth=False;hold=0
 for i in range(10000):
  t=i*.02;d=state(t,a)
  out=gate.tick(t,feedback(t,pos,cloth,hold>=5),d)
  assert not out.fault,(out.fault,t,out.phase)
  seen.add(out.phase)
  if out.phase=='done':break
  if out.arm.phase=='lower':cloth=True
  if out.arm.phase=='present' and pos[5]>25:cloth=False
  if out.arm.phase=='await_release':hold+=1
  if out.direction:
   assert not out.arm.target and out.arm.apply_brakes
   a=max(0,min(178,a+out.direction*1.45))
  else:
   assert a==178 and out.arm.target
   pos=out.arm.target
 assert a==0 and seen=={'opening','arm','closing','done'}
 for why,fields in [('obstructed',dict(jam=True)),('skew',dict(left=8)),('switch',dict(both_closed=(False,True))),('feedback',dict(timestamp=-2)),('remove_display',dict(display_attached=True))]:
  c=DoorCycle();f=feedback(0,pos,False);x=c.tick(0,f,replace(state(0,0),**fields))
  assert x.fault==why and x.direction==0 and x.arm.apply_brakes
  assert c.tick(.02,f,state(.02,0)).fault==why
 c=DoorCycle()
 for i in range(202):
  t=i*.02;x=c.tick(t,feedback(t,pos,False),state(t,0))
 assert x.fault=='timeout'
 c=DoorCycle()
 for i,ang in enumerate([0.,178.,170.]):
  t=i*.02;x=c.tick(t,feedback(t,pos,False),state(t,ang))
 assert x.fault=='lost_open'
 print('PASS gated open, pickup, return and close. Jam, skew, false switch, stale, display, timeout and lost-open faults.')
if __name__=='__main__':test()
