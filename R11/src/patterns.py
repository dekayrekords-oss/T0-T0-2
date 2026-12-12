"""Full-size print references for quoting and checking hardware, no kerf correction."""
import ezdxf,math,csv
from pathlib import Path
# Merge the auxiliary hook cut list and apply uniform headers on regeneration.
import json,trimesh
ledger=Path('Metal/Plates.csv')
rows=list(csv.reader(ledger.open()))
rows=[r for r in rows if not r[0].startswith('HOOK_')]
for f in sorted(Path('Metal').glob('HOOK_*.dxf')):
 part=f.stem.split('_4.75')[0]
 v=trimesh.load_mesh('Print/01_fit/'+f.stem+'.stl')
 rows.append([part,4.75,round(float(v.extents[0]),2),round(float(v.extents[1]),2),round(float(v.volume)*.0027,1),f.name])
with ledger.open('w') as fh:csv.writer(fh).writerows(rows)
head=Path('Metal/Fasteners.csv').read_text().splitlines()[0]
for file in Path('Metal').glob('*_screws.csv'):
 body=file.read_text()
 if not body.startswith(head):file.write_text(head+chr(10)+body)
def line(a,b,c,d):return '<path d="M %g %g L %g %g"/>'%(a,b,c,d)
def circ(x,y,r):return '<circle cx="%g" cy="%g" r="%g"/>'%(x,y,r)
def cross(x,y):return line(x-1,y,x+1,y)+line(x,y-1,x,y+1)
def page(name,w,h,body,stock):
 assert w<=183 and h<=224
 s='<svg xmlns="http://www.w3.org/2000/svg" width="215.9mm" height="279.4mm" viewBox="0 0 215.9 279.4">'
 s+='<g font-family="Arial, sans-serif" fill="#162737"><text x="13" y="15" font-size="5.4" font-weight="bold">TOTO   /   R11      '+name.replace('_',' ')+'</text><text x="13" y="22" font-size="3.6">'+stock+'     •     Print at 100% on US Letter. Verify the scale before use.</text></g>'
 s+='<g stroke="#172633" stroke-width=".17" fill="none" transform="translate(%f %f) scale(1 -1)">'%((215.9-w)/2,26+(220+h)/2)+body+'</g>'
 s+='<g fill="none" stroke="#ec6529" stroke-width=".22">'+line(13,255,113,255)+line(13,253,13,257)+line(113,253,113,257)+'</g>'
 s+='<text x="13" y="263" font-family="Arial" font-size="3.6">100 mm check     •     Fit reference only. Use the DXF for cutting flat plates.</text></svg>'
 Path('Metal/Patterns/'+name+'.svg').write_text(s)
for row in csv.DictReader(open('Metal/Plates.csv')):
 a=ezdxf.readfile('Metal/'+row['file']);body=''
 for item in a.modelspace():
  d=item.dxf
  if item.dxftype()=='LINE':body+=line(d.start.x,d.start.y,d.end.x,d.end.y)
  if item.dxftype()=='ARC':
   u,v=item.start_point,item.end_point
   body+='<path d="M %g %g A %g %g 0 %d 1 %g %g"/>'%(u.x,u.y,d.radius,d.radius,int((d.end_angle-d.start_angle)%360>180),v.x,v.y)
  if item.dxftype()=='CIRCLE':body+=circ(d.center.x,d.center.y,d.radius)+cross(d.center.x,d.center.y)
 page(row['part'],float(row['width_mm']),float(row['height_mm']),body,row['stock_mm']+' mm 6061-T6')
for side,x in [('vertical',15.05),('base',14)]:
 body='<rect x="0" y="0" width="25.4" height="72"/>'+line(3.175,0,3.175,72)
 for y in [11,62]:body+=circ(x,y,2.8)+cross(x,y)
 page('04_angle_'+side,25.4,72,body,'Left edge at outside heel. Two holes, Ø5.6 mm.')
