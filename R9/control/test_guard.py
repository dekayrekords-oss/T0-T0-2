from guard import *
from dataclasses import replace
ref={k:200 for k in ALL}
data=dict(ref);data.update({k:300 for k in BRACE})
assert sense(ref,ref,False)=='normal'
for group,v,why in [(BODY+LINK,380,'contact'),(JAW,1500,'jaw_overload'),(BRACE,200,'loose_brace'),(BACK,320,'touch'),(BRACE+BACK,1400,'brace_overload')]:
 for k in group:assert sense(dict(data,**{k:v}),ref,True)==why
for k in ALL:assert sense({j:d for j,d in data.items() if k!=j},ref,True)=='invalid'
s=Service();scans={k:(k,0,402,True) for k in TOF}
for k in TOF:assert s.calibrate(k,k,[402]*15)
assert set(s.correct(.04,scans).values())=={400}
assert s.correct(.2,scans) is None
s.removed(TOF[0]);assert s.correct(.04,scans) is None
assert not s.calibrate(TOF[0],'replacement',[402]*14+[500])
assert s.calibrate(TOF[0],'replacement',[403]*15)
assert s.correct(.04,scans) is None
scans[TOF[0]]=('replacement',0,403,True)
assert s.correct(.05,scans)[TOF[0]]==400
print('PASS 30 channels, sensor loss, overload, touch, all 11 range baselines, panel swap, rejection and requalification')
f=Feedback(0,88,53,52,52,12,True,True,True,False,True,True,True,True,True,True)
g=replace(f,seated_switch=True,stowed_switch=False)
a=Tablet()
for i in range(101):
 t=i*.05;v=replace(f,timestamp=t,shoulder=103-15*i/100,middle=52*i/100,inner=52*i/100,stopped=i==100,brakes=i==100)
 assert a.step(t,v,'normal',True)==('engage_pin' if i==100 else 'lift_permitted')
for i in range(1,22):
 t=5+i*.036
 assert a.step(t,replace(g,timestamp=t,seated_switch=i==21),'normal',True)==('hold' if i==21 else 'engage_pin')
for i,(p,l,r,want) in enumerate([('touch',True,True,'touch'),('normal',False,True,'hold'),('normal',True,True,'retract_pin'),('normal',True,True,'supported_handoff')]):
 t+=.04;assert a.step(t,replace(g if i<3 else f,timestamp=t),p,True,r,l)==want
for key,val in [('tether',False),('power',False),('support',False),('clear',False),('brakes',False),('aligned',False),('stopped',False),('seated_switch',False),('shoulder',89),('inner',51)]:
 a=Tablet();a.step(0,f,'normal',True);a.step(.02,g,'normal',True)
 assert a.step(.04,replace(g,**{key:val}),'normal',True)=='brake_inhibit',key
 assert a.step(.06,g,'normal',True)=='brake_inhibit'
for p,r in [('contact',True),('normal',False),('brace_overload',True)]:assert Tablet().step(0,f,p,r)=='brake_inhibit'
a=Tablet()
for i in range(22):a.step(.05*i,replace(f,timestamp=.05*i),'normal',True)
assert a.fault=='lock_timeout'
assert Tablet().step(.4,f,'normal',True)=='brake_inhibit'
print('PASS lift, auto-lock, touch, supported unlock, timeouts, stale data, misalignment, brake loss, power loss, cable disconnect and latched inhibit')
