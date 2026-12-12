import trimesh as tm,numpy as np,manifold3d as md,json,sys
from pathlib import Path
sys.path.append('../R9/studio')
from shutter import motion,OPEN
from path10 import rails,Y
M=md.Manifold
def read(p):
 m=tm.load_mesh(p);a=M(md.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32)))
 assert a.status()==md.Error.NoError,p
 return a
def box(x,X,y,Y,z,Z):return M.cube([X-x,Y-y,Z-z]).translate([x,y,z])
def cyl(x,X,y,z,r):return M.cylinder(X-x,r,r,64).rotate([0,90,0]).translate([x,y,z])
def save(m,f):
 r=m.to_mesh();a=tm.Trimesh(vertices=r.vert_properties[:,:3],faces=r.tri_verts,process=False)
 a.export(str(f))
def dims(m):return np.round(m.bounding_box(),2)
def body():
 b={};changed={}
 for p in sorted(Path('../R9/reference').glob('*.stl')):
  if 'brush_bay' in p.name:continue
  k=p.stem[6:];a=read(p);e=a
  if k in ['mech_roomba_clean_lever','mech_electronics_tray']:continue
  if k in ['shell_front_plate','shell_torso_flank_L','shell_torso_flank_R','mech_ring_mid_F','mech_battery_shroud']:
   e=a-box(-74.8,66.4,-80,78,98,342)
   if k=='shell_front_plate':e=e-box(-62,36,-118,-79,133,199)
  if k=='mech_lower_power_shelf':e=a-box(-62,0,42,70,113,123)
  if k=='shell_torso_flank_L':e=e-box(-150,-65,-31,43,117.65,123.6)
  if k in ['mech_ring_lower_RL','mech_ring_lower_FL']:
   for x,y in rails:e=e-M.cylinder(11,4.25,4.25,48).translate([x,y+Y,109])
  if abs(a.volume()-e.volume())>.1:changed[k]=e
  b[k]=e
 door=json.load(open('../R9/Door/layout.json'))
 for k,v in door.items():b[k]=read('../R9/Door/installed/'+k+'.stl')
 for d in ['Body','Bay','Rear']:
  for p in sorted(Path('../R9/'+d+'/installed').glob('*.stl')):
   if d=='Bay' and ('gauge' in p.stem or p.stem.startswith('cm_')):continue
   b[d+'_'+p.stem]=read(p)
 for pat in ["80_","90_"]:
  for p in Path("../R9/Atlas/parts").glob(pat+"*.stl"):b[p.stem]=read(p)
 return b,door,changed
def world(b,door,u):return {k:(v.transform(motion(door[k][0],u*OPEN)[:3]) if k in door and door[k][2] else v) for k,v in b.items()}
