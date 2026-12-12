from world import *
from path11 import *
import math,csv,ezdxf
def arm(name):
 info=json.load(open('CAD/Tools/'+name+'.json'))
 return {k:(v[0],read('CAD/parts/'+k+'.stl')) for k,v in info.items()}
def hit(a,b):
 u=np.array(a.bounding_box());v=np.array(b.bounding_box())
 return min(np.minimum(u[3:],v[3:])-np.maximum(u[:3],v[:3]))>1e-5 and (a^b).volume()>.005
def gauges():
 for name,targets in zip(SIZES,[(40,32),(80,66),(125,90)]):
  parts=arm(name);L,H,maximum=SIZES[name]
  for typ,size in zip(('flat','round'),targets):
   # Object referenced to the final center of the TPU, in hand coordinates.
   Z=92+math.sqrt(L**2-(size/2)**2)+H/2+(5 if typ=="round" else 0)
   obj=box(14,69,-size/2,size/2,Z-H*.38,Z+H*.38) if typ=='flat' else cyl(14,69,0,Z,size/2)
   tests=0
   for gap in np.linspace(maximum,size,31):
    t=motion11([0,0,0,gap,1],name)
    for k,(g,w) in parts.items():
     b=w.transform((np.linalg.inv(t['hand'])@t[g])[:3])
     assert not hit(obj,b),(name,typ,size,gap,k)
    tests+=1
   print(name,typ,size,'mm across jaws',tests,'positions to nominal contact, no interference. No compliance or grip test.',flush=True)
def index():
 out=[]
 for p in sorted(Path('Print').glob('*/*.stl')):
  a=tm.load_mesh(p)
  assert a.is_volume and a.body_count==1 and max(a.extents)<=256 and abs(a.bounds[0,2])<.01,(p,a.bounds,a.is_volume,a.body_count)
  s=json.load(open('work/slice/'+p.stem+'/result.json'))
  assert s['return_code']==0 and len(s['sliced_plates'])==1,p
  q=s['sliced_plates'][0];assert q['total_predication']>0
  count=4 if 'x4' in p.stem else 2 if 'x2' in p.stem else 1
  out.append([str(p.relative_to('Print')),count,*a.extents.round(2),round(sum(e['total_used_g'] for e in q['filaments']),1),round(q['total_predication']/60),q['warning_message'] or 'OK'])
 with open('Print/Index.csv','w') as f:
  w=csv.writer(f);w.writerow(['file','qty','X_mm','Y_mm','Z_mm','PLA_g_each','minutes_each','slice_warning']);w.writerows(out)
 print('Single-volume, bed zero, Bambu X1C 0.4 PLA Basic / 0.20 Standard, auto support, one part per job:',len(out),'successful files. Warnings',sum(row[-1]!='OK' for row in out))
 for category in ['00','01','03','04','05','06']:
  print(category,'grams incl repeats',round(sum(row[1]*row[5] for row in out if row[0].startswith(category))))
 n=0
 for f in sorted(Path('Metal').glob('*.dxf')):
  d=ezdxf.readfile(f);assert d.units==4 and not d.audit().errors
  n+=1
 print('Millimetre DXFs audited',n)
def service():
 base=json.load(open('CAD/core.json'))
 for n in TOOLS[1:]:
  q=frames(n)[-1] if n not in [*SIZES,'Hook'] else [90,88,110,3,1]
  t=motion11(q,n);iv=np.linalg.inv(t['hand'])
  fixed=[(k,read('CAD/parts/'+k+'.stl').transform((iv@t[g])[:3])) for k,(g,*_) in base.items()]
  moving=[(k,v.transform((iv@t[g])[:3])) for k,(g,v) in arm(n).items() if not k.startswith(('K_change','HOOK_Q_'))]
  for v in [(x,0,0) for x in np.linspace(0,-7,15)]+[(-7,0,z) for z in np.linspace(1,62,23)]:
   for k,f in moving:
    m=f.translate(v)
    for j,b in fixed:
     assert not hit(b,m),(n,j,k,v)
  print(n,'38 sampled withdrawal steps vs arm, change fasteners removed. External support assumed.',flush=True)
if __name__=='__main__':
 index();gauges();service()
