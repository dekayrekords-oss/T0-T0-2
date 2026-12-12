from precision import *
from dataclasses import replace
def rejects(f):
 try:f()
 except ValueError:return
 raise AssertionError('invalid sample was accepted')
raw=np.array([.32,1.2,-2.9]);signs=[1,-1,-1]
assert np.allclose(angle_readback(raw,raw,signs,PARK),PARK)
a=angle_readback(raw+[0,.1,2*pi-.2],raw,signs,PARK)
assert np.allclose(a,PARK+[0,-.1,.2])
assert np.allclose(field_correction([0]*3,[1,-1,1],[.001]*3,[-.001]*3,.002),[.001,-.001,.001])
rejects(lambda:field_correction(PARK,[1]*3,[.003]*3,[.01]*3,.005))
assert np.allclose(joint_gravity([0,-100,-200],[(2,1,-300)]),-9.80665*np.array([.3,.2,.1]))
for name,L,hi in [('Small',36,48),('Medium',55,88),('Large',80,134)]:
 for span in np.linspace(3,hi,101):
  l,r=opening(name,span);assert l==-r and abs(2*L*sin(l)-span)<1e-8
 rejects(lambda:opening(name,hi+1))
cal=[[(100,0),(200,1),(350,3)]]*2
for raw,lab in [([99,100],'FAULT'),([201,100],'ONE_CONTACT_PAUSE'),([201,205],'BOTH_CONTACT'),([300,240],'OVERLOAD'),([140,122],'BELOW_TARGET')]:
 assert squeeze(raw,cal,1,2)[0]==lab
rejects(lambda:squeeze([110,120],[],1,2))
m=plane_map([[0,0],[0,100],[100,100],[100,0]],[[0,0],[0,50],[50,50],[50,0]])
assert np.allclose(image_xy(m,[50,20]),[25,10])
rejects(lambda:plane_map([[0,0]]*4,[[0,0]]*4))
s=Interlocks('Large',(True,)*3,(True,)*3,True,True,True,True,True,False,True)
t=[.001]*3
assert shutter_review(s,PARK,t)
for f in ['feedback_fresh','stopped','no_payload','jaws_at_minimum','shutter_clear','jig_removed']:
 assert not shutter_review(replace(s,**{f:False}),PARK,t)
for d in [dict(homes=(1,1,0)),dict(locks_applied=(1,0,1)),dict(axis_fault=True)]+[dict(attachment=n) for n in ['Tablet','Phone','Camera','unknown','Hook']]:
 assert not shutter_review(replace(s,**d),PARK,t)
assert not shutter_review(s,PARK+2*pi,t)
print('PASS synthetic tests only: zero offsets, wrap, polarity, direction-dependent compensation and bounds, signed static gravity, 303 jaw openings and limits, two force channels and errors, planar calibration, home and lock disagreement, stale data, jig and tool restrictions. No hardware commands.')
for a in [PARK,np.radians([90,-2,-88]),np.radians([77,4,36])]:
 r=[-12,203];h=1e-6
 fd=np.stack([(point_yz(a+e*h,r)-point_yz(a-e*h,r))/(2*h) for e in np.eye(3)],axis=1)
 assert np.max(np.abs(fd-sensitivity(a,r)))<1e-5
assert np.allclose(point_yz([0,0,0],[0,0]),[23,594])
for val in [float('nan'),float('inf')]:
 rejects(lambda:point_yz([0,0,val],[0,0]))
assert shutter_review(replace(s,attachment='Hook',hook_secured=True),PARK,t)
assert not shutter_review(replace(s,homes=(1,1,1)),PARK,t)
assert not shutter_review(replace(s,locks_applied=(True,True)),PARK,t)
print('PASS tool center positions, finite-difference Jacobian, invalid inputs, keeper and strict interlock channels.')
