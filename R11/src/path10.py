import numpy as np
from math import cos,sin,radians,degrees,acos
def T(a=0,y=0,z=0,x=0):
 c,s=cos(radians(a)),sin(radians(a));return np.array([[1.,0,0,x],[0,c,-s,y],[0,s,c,z],[0,0,0,1]])
Y,Z=23,281
def pose(q):
 a,b,c,d,u=q
 base=T(0,Y,Z);upper=T(a,Y,Z);fore=upper@T(b-a,0,139);hand=fore@T(c-b,0,174);gate=hand@T(d,0,57)
 return dict(base=base,upper=upper,fore=fore,hand=hand,gate=gate,world=np.eye(4))
keys=[
 ('Park',[163,21,180,0,0]),('Open shutter',[163,21,180,0,1]),
 ('Tip forward',[163,21,146,0,1]),('Lead out',[160,33,123,0,1]),('Clear brow',[140,46,128,0,1]),
 ('Pass sill',[118,65,145,0,1]),('Unfold',[95,89,163,0,1]),
 ('Approach',[97,122,180,0,1]),('Open gate',[97,139,180,-62,1]),
 ('Capture',[97,139,180,0,1]),('Lift clear',[91,124,199,0,1]),('Raise',[86,109,212,0,1])]
def samples(n=10):
 for i,((k,start),(h,stop)) in enumerate(zip(keys,keys[1:])):
  for q in np.linspace(start,stop,n,endpoint=False):yield i,q
 yield i,np.array(stop)

foot=[(-87,-42),(-87,9)]
rails=[(x,y) for x in [-145.5,-134.5] for y in [-42,1]]
