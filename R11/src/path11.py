from path10 import *
# Servo center, link length, working depth and design span
SIZES={'Small':(36,27,48),'Medium':(55,37,88),'Large':(80,47,134)}
TOOLS=['Bare',*SIZES,'Camera','Tablet','Phone','Hook']
def frames(name):
 a=[[163,23.5,223],[163,23.5,223],[160,33,246],[140,46,257],[118,65,260],[95,89,264],[86,83,261],[86,78,249],[86,54,228],[86,50,190],[86,78,160],[90,88,128],[90,88,110]]
 r=[[x,y,z,0,float(i>0)] for i,(x,y,z) in enumerate(a)]
 if name in ['Camera','Tablet','Phone']:return [[90.,88.,0.,0.,1.]]
 if name=='Bare':return r+[[90,88,0,0,1]]
 if name=='Hook':return r+[[*x[:3],0.,1.] for k,x in keys[8:]]
 if name in SIZES:r+=[[90,88,110,SIZES[name][2],1]]
 return r
def motion11(q,name):
 a,b,c,span,u=q
 t=pose([a,b,c,0,u]);t['tool']=t['hand'];t['case']=t['hand']
 if name in SIZES:
  L=SIZES[name][0]
  y=max(span,3)/2;z=math.sqrt(L*L-y*y)
  for sign,side in [(1,'R'),(-1,'L')]:
   h=-sign*math.degrees(math.asin(y/L))
   for key,offset in [('drive',18),('follow',42)]:
    t[side+key]=t['hand']@T(h,sign*offset,84)@T(0,-sign*offset,-84)
   t[side+'shoe']=t['hand']@T(0,y*sign,z)
 return t
import math
def sequence(name,n=12):
 f=frames(name)
 if len(f)==1:yield 0,np.array(f[0]);return
 for i,(p,b) in enumerate(zip(f,f[1:])):
  for a in np.linspace(p,b,n,endpoint=False):yield i,a
 yield i,np.array(f[-1],float)
