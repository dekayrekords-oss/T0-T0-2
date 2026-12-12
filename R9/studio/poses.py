from math import sin,cos,radians
import numpy as np
S=np.array([0.,-86.5,295.])
shift=5.0
pivot=np.array([-33.0,-88.,0])
def R(a):
 c,s=cos(radians(a)),sin(radians(a))
 return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def transform(a,p):
 m=np.eye(4);m[:3,:3]=R(a);m[:3,3]=p;return m
def turn(z,center):
 c,s=cos(radians(z)),sin(radians(z))
 m=np.eye(4);m[:3,:3]=[[c,-s,0],[s,c,0],[0,0,1]]
 m[:3,3]=np.asarray(center)-m[:3,:3]@center
 return m
def pose(q):
 a,b,w,e,d,j=q[:6]; yaw,spin,roll=q[6:9] if len(q)>6 else (0,0,0);key=q[9] if len(q)>9 else 0.
 E=S+R(a)[:,2]*(139+e);W=E+R(b)[:,2]*(174+d)
 mount=turn(yaw,pivot)@transform(0,[shift,0,0])
 t={'shoulder':transform(0,S),'rail':transform(a,S),'slide':transform(a,E),'arm':transform(b,E),
 'mid':transform(b,E+R(b)[:,2]*(d/2)),'tool':transform(b,W)}
 # Independent display pin travels only after the verified lift endpoint.
 pin=q[10] if len(q)>10 else 0
 t['highpin']=t['arm']@transform(0,[0,-6*pin,0])
 base=19+d/2
 for k,y,z in [('root',14,84),('tip',-14,149+d)]:
  h=transform(0,[16.35,y,base]);h[2,2]=z-base;t['loom_'+k]=t['arm']@h
 t['loom_bend']=t['arm']@transform(0,[16.35,0,base])
 t['lock']=t['arm']@transform(0,[0,-6*key,0])
 t['swivel']=t['tool']@turn(spin,[-1.,0,0])
 t['knuckle']=t['swivel']@transform(w-b,[0,0,0])
 t['hand']=t['knuckle']@turn(roll,[32.,0,0])
 t['pinion']=t['hand']@transform(6*j,[0,-24.5,29])
 t['jaw']=t['hand']@transform(-j,[0,7,29])
 for tag,sign,z,anchor,end in [('out',-1,156,76,-93),('in',1,24,88,-28)]:
  for suffix,y,h in [('outer',sign*8,anchor-sign),('inner',sign*1.5,174+d+end-sign)]:
   start,stop=sorted([z+d/2,h]);m=np.eye(4);m[:3,3]=[9.15,y,start];m[2,2]=stop-start
   t['wire_'+tag+'_'+suffix]=t['arm']@m
 return {**{g:mount@v for g,v in t.items()},'yoke':turn(yaw,pivot),'fixed':np.eye(4)}
# Access through the deepened opening, no side motion until the tool is out.
intro=[('park',(180,4.6,184.6,0,0,0)),('start',(180,19,199,0,0,0)),('rise',(155,44,224,0,0,0)),('cross',(135,65,245,0,0,0)),('clear',(103,90,270,0,0,0)),('upper',(103,90,270,53,0,0)),('unfold',(103,90,90,53,0,0))]
end=[('retract',(103,90,90,53,0,0)),('tuck',(103,90,270,53,0,0)),('short',(103,90,270,0,0,0)),('inside',(135,65,245,0,0,0)),('sink',(155,44,224,0,0,0)),('seat',(180,19,199,0,0,0)),('home',(180,4.6,184.6,0,0,0))]
def pad(seq):return [(k,tuple(q)+(0,)*(10-len(q))) for k,q in seq]
keys=pad(intro+[
 ('extend',(103,90,90,53,104,0)),('reach',(90,90,90,53,104,0)),
 ('open',(90,90,90,53,104,33)),('lower',(110,123,178,53,104,33)),('grasp',(110,123,178,53,104,7)),
 ('lift',(98,117,130,53,73,7)),('carry',(88,86,136,34,32,7)),('present',(88,86,136,34,32,33)),('empty',(90,90,90,53,48,0))]+end)
heavy=pad(intro+[
 ('extend',(103,100,120,53,32,0)),('reach',(102,126,150,32,32,0)),('open',(99,142,156,22,32,33)),
 ('lower',(103,152,178,16,34,33)),('grasp',(103,152,178,16,34,7)),
 ('lift',(100,149,168,6,0,7)),('secure',(100,149,168,6,0,7,0,0,0,1)),('draw',(90,137,173,6,0,7,0,0,0,1)),('curl',(88,90,174,10,0,7,0,0,0,1)),
 ('carry',(89,43,170,13,0,7,0,0,0,1)),('present',(89,43,170,13,0,33,0,0,0,1)),('unlock',(89,43,170,13,0,33)),('empty',(95,81,117,29,0,0))]+end)
art=pad(intro+[
 ('extend',(98,100,120,53,65,0)),('open',(98,100,132,53,65,33)),
 ('lowL',(103,129,178,53,104,33,-33,0,0)),
 ('highL',(98,100,132,53,65,33,-33,0,0)),
 ('left',(98,100,132,53,65,33,-36,-125,125)),
 ('right',(98,100,132,53,65,33,52,125,-125)),
 ('highR',(98,100,132,53,65,33,46,0,0)),
 ('lowR',(103,129,178,53,104,33,46,0,0)),
 ('face',(98,100,132,53,65,33,0,0,0)),
 ('empty',(98,100,132,53,65,0))]+end)
def samples(n,path=keys):
 yield path[0]
 for (name,a),(end,b) in zip(path,path[1:]):
  for i in range(1,n+1):yield (end if i==n else name+'+'+str(i)),np.array(a)+(np.array(b)-a)*i/n
def shown(q,info):return list(info)
exports={'park':keys[0][1],'reach':dict(keys)['reach'],'grasp':dict(heavy)['grasp'],'carry':dict(heavy)['carry'],'left':dict(art)['left'],'right':dict(art)['right'], 'lowL':dict(art)['lowL'], 'lowR':dict(art)['lowR']}
