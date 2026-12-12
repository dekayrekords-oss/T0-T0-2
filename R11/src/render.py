import bpy as b,mathutils as mu,os,sys,json,math
from mathutils import Vector,Matrix
a=json.load(open('work/assets.json'))
for name in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene;s.render.engine='CYCLES'
 s.cycles.samples=7;s.cycles.use_denoising=True;s.cycles.max_bounces=4
 s.render.resolution_x=1520;s.render.resolution_y=1120;s.render.resolution_percentage=85
 s.world=b.data.worlds.new('Soft studio');s.world.color=(.38,.43,.5)
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 def mat(key,c,m=.62,r=.34):
  a=b.data.materials.new(key);a.use_nodes=True;t=a.node_tree;p=t.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
  return a
 M={k:mat(k,tuple((int(v[i:i+2],16)/255)**2.1 for i in [0,2,4]),.22 if k in ['chalk','grip','ice','foam'] else .66) for k,v in a['colors'].items()}
 def aim(o,point):o.rotation_euler=(Vector(point)*.01-o.location).to_track_quat('-Z','Y').to_euler()
 def cam(target,v,span):
  p=Vector(target)+Vector(v).normalized()*span*2.8
  b.ops.object.camera_add(location=p*.01);s.camera=b.context.object;aim(s.camera,target);s.camera.data.lens=100
 def light(pt,v,w,size,sy,c):
  b.ops.object.light_add(type='AREA',location=(Vector(pt)+Vector(v))*.01);o=b.context.object;aim(o,pt);o.data.energy=w;o.data.shape='RECTANGLE';o.data.size=size;o.data.size_y=sy;o.data.color=c
 current={'tablet':'Tablet','phone':'Phone','camera':'Camera','jig':'Bare','hook':'Hook'}.get(name,'Large')
 tr=a['anim'][current][0 if name in ['fold','closed','jig'] else -1][0]
 alltools=set(k for ks in a['tools'].values() for k in ks)
 def add(k,g,c,m):
  b.ops.wm.stl_import(filepath=os.path.abspath('work/assets/'+k+'.stl'));o=b.context.object
  o.data.transform(Matrix.Scale(.01,4)@m);o.data.materials.append(M[c])
  if k.startswith(('S_RS','E_RS','W_RS')):
   for f in o.data.polygons:
    if f.area<.003:f.use_smooth=True
  elif len(o.data.polygons)<7000 and not g.startswith('web') and g not in ('world','door','datum'):
   e=o.modifiers.new('edge','BEVEL');e.width=.002;e.segments=3;e.limit_method='ANGLE';e.angle_limit=.44;e.harden_normals=True
 if name=='line':
  for t,ypos in zip(['Small','Medium','Large'],[-194,-20,198]):
   v=a['anim'][t][-1][0];mx=Matrix(v['hand']).inverted()
   for key in a['tools'][t]:
    g,c=a['parts'][key]
    add(key,g,c,Matrix.Translation((0,ypos,0))@mx@Matrix(v[g]))
 else:
  for k,(g,c) in a['parts'].items():
   if k in alltools and k not in a['tools'][current]:continue
   if g in ('door','world') or g.startswith('web'):
    if name not in ('robot','closed','tablet'):continue
   if g=='datum' and name!='jig':continue
   if name in ['hand','phone','camera'] and not (k in a['tools'][current] or g=='hand' or k.startswith(('W_','G_wrist','08_fore'))):continue
   add(k,g,c,Matrix(tr[g]))
 if name=='arm':pt=(-10,-199,228);cam(pt,(1.7,-.92,.72),737);s.render.resolution_y=967
 if name=='fold':pt=(-22,-6,214);cam(pt,(.72,-1,.46),440)
 if name=='jig':pt=(-8,-8,224);cam(pt,(1,-.6,.5),447)
 if name=='robot':pt=(0,-91,231);cam(pt,(.9,-1,.4),846)
 if name=='closed':pt=(0,-10,230);cam(pt,(.25,-1,.22),758)
 if name=='hand':pt=(35,-391,251);cam(pt,(1.3,-.58,.58),337)
 if name=='line':pt=(35,26,122);cam(pt,(1,-.18,.33),716);s.render.resolution_y=720
 if name=='tablet':pt=(14,-110,616);cam(pt,(.68,-1,.26),1550);s.render.resolution_y=2040
 if name=='phone':pt=(31,-284,416);cam(target=(31,-284,416),v=(.62,1,.36),span=389)
 if name=='camera':pt=(35,-288,313);cam(pt,(.63,-1,.72),173)
 if name=='hook':pt=(-26,-90,216);cam(pt,(1.6,-.81,.83),548)
 b.ops.mesh.primitive_plane_add(size=2000,location=(0,0,.885 if name in ['fold','arm','reverse','drive'] else 0));floor=b.context.object;floor.data.materials.append(mat('floor',(.166,.192,.222),.02,.61))
 light(pt,(-260,60,430),460,4.7,3.8,(1,.93,.84))
 light(pt,(190,-280,225),350,3.2,2.8,(.82,.93,1))
 light(pt,(-165,-340,40),132,3,1.4,(.88,.92,1))
 light(pt,(195,190,95),285,3.4,1,(1,.9,.75))
 if name=='tablet':
  light((30,-310,1115),(175,-240,70),180,2,1.6,(.86,.94,1))
  light((30,-310,1115),(-170,85,155),175,2,2,(1,.91,.82))
 s.render.filepath=os.path.abspath('review/'+name+'.png');b.ops.render.render(write_still=True)
