from world import *
from path11 import *
import base64,os
dest=Path('work/assets')
meta=json.load(open('CAD/core.json'));pal=json.load(open('CAD/palette.json'))
pal.update(chalk='eceee8',dark='394858',titanium='889aa5',foam='159e9d',glass='152130',grip='1c252e')
doc=json.load(open('../R9/Atlas/layout.json'))
bodycol=json.load(open('../R9/Body/layout.json'))
front=json.load(open('../R9/Front/layout.json'))
b,door,ch=body()
mats={};records=[];html=[]
def put(k,g,c,m):
 if isinstance(m,M):
  raw=m.to_mesh();m=tm.Trimesh(raw.vert_properties[:,:3],raw.tri_verts,process=False)
 if isinstance(m,tm.Trimesh):m.export(dest/(k+'.stl'))
 else:m=tm.load_mesh(m)
 mats[k]=[g,c]
 def enc(a):return base64.b64encode(a.tobytes()).decode('ascii')
 html.append([k,g,c,enc(np.round(m.vertices*24).astype('<i2')),enc(m.faces.astype('<u2' if len(m.vertices)<65536 else '<u4'))])
def motor(code,orig,g,h,x,z,d,r,depth):
 a=tm.load_mesh('../R10/work/'+code+'.stl')
 v=a.vertices.copy()
 if code=='EL05':v[:,:2]-=[-12.632,3.642]
 # Separate face region for animation only. OEM file is the mechanically authoritative static reference.
 w=v[a.faces].mean(axis=1);sel=(np.hypot(w[:,0],w[:,1])<=r)&(d*w[:,2]>depth)
 t=np.array([x+d*v[:,2],v[:,0],d*v[:,1]]).T
 for name,group,ix,offset,c in [(orig,g,~sel,z,'ink'),(orig+'_flange',h,sel,0,'steel')]:
  a1=tm.Trimesh(t+[0,0,offset],a.faces[ix],process=False);a1.remove_unreferenced_vertices();put(name,group,c,a1)
motor('RS04','S_RS04','base','upper',-39.5,0,1,29,21.9)
motor('RS06','E_RS06','upper','fore',-9.25,139,-1,24,-2.51)
motor('RS00','W_RS00','fore','hand',52.6,174,-1,16.2,2.5)
for k,(g,c,kind,*_) in meta.items():
 if kind in ['output','actuator'] or 'key' in k:continue
 m=tm.load_mesh('CAD/parts/'+k+'.stl');put(k,g,c,m)
for k,w in b.items():
 group='world';c='chalk'
 if k in door:
  tag,c,moving,_=door[k];group='web'+str(tag) if moving else 'door'
 elif k.startswith('Body_'):c=bodycol[k[5:]][0]
 elif k in doc:c=doc[k][1]
 elif k.startswith(('mech','Bay_','Rear_')):c='dark' if not ('screw' in k or 'bolt' in k) else 'steel'
 elif k in front:c=front[k]
 elif k.startswith('shell_skirt'):c='slate'
 if k=='drive_keepout' or k=='roll_space' or k.endswith('_fit'):continue
 put(k,group,c,w)
pal.update(glass='152735',screen='28435a',red='b43924')
partMap={}
def scene(q,n):
 t=motion11(q,n);t['door']=np.eye(4);t['datum']=np.eye(4)
 for i in range(1,9):t['web'+str(i)]=motion(i,q[4]*OPEN)
 return {k:np.round(a,7).tolist() for k,a in t.items()}
anim={}
for name in TOOLS:
 data={} if name=='Bare' else json.load(open('CAD/Tools/'+name+'.json'))
 partMap[name]=list(data)
 for k,(g,c,*_) in data.items():
  if k not in mats:put(k,g,c,tm.load_mesh('CAD/parts/'+k+'.stl'))
 anim[name]=[[scene(q,name),np.round(q,3).tolist()] for i,q in sequence(name,14)]
put('Clocking_bridge','datum','blue',tm.load_mesh('CAD/Datum_installed.stl'))
print(len(mats),'objects',flush=True)
json.dump(dict(colors=pal,parts=mats,anim=anim,tools=partMap),open('work/assets.json','w'),separators=(',',':'))
json.dump(html,open('work/buffers.json','w'),separators=(',',':'))
