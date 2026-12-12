from pathlib import Path
import numpy as np,itertools,sys
from path11 import sequence
sys.path.insert(0,'control')
from precision import point_yz,sensitivity
s=['<svg xmlns="http://www.w3.org/2000/svg" width="215.9mm" height="279.4mm" viewBox="0 0 215.9 279.4"><rect width="215.9" height="279.4" fill="white"/><g fill="#172833" font-family="Arial, sans-serif"><text x="18" y="20" font-size="6" font-weight="bold">TOTO    /    R11       Wrist camera</text><text x="18" y="29" font-size="4">Planar reference • millimetres • print actual size</text>']
rows=['label,x_mm,y_mm']
for i,(y,x) in enumerate(itertools.product([-60,0,60],repeat=2)):
 k=chr(65+i);rows.append(f'{k},{x},{y}')
 # desired coordinate frame +Y up
 s.append(f'<g transform="translate({107.95+x},{138-y})"><circle r="6" fill="none" stroke="black" stroke-width="1.5"/><path d="M -4 0 h 8 M 0 -4 v 8" stroke="black" stroke-width=".5"/><text x="8" y="-6" font-size="4">{k}</text></g>')
s+=['<g stroke="black" stroke-width=".25"><path d="M 57.95 226 h 100 M 57.95 223 v 6 M 157.95 223 v 6"/></g><text x="96" y="234" font-size="4">100 mm</text><text x="26" y="249" font-size="4">E is the origin. +X points right. +Y points up.</text><text x="26" y="256" font-size="4">Check 120 mm from G to I and from G to A before use.</text></g></svg>']
Path('control/Target.svg').write_text(''.join(s))
Path('control/Target.csv').write_text('\n'.join(rows)+'\n')
print('Illustrative independent ±0.10 degree errors at each of three axes. All 8 sign corners. No compliance or joint play included.')
for name,n,p in [('Large',22,[10,40]),('Large',130,[0,92+(80**2-67**2)**.5+47/2]),('Tablet',0,[-19.85,1120-(281+174*np.sin(np.radians(2)))])]:
 _,q=list(sequence(name,10))[n]
 angles=np.radians(np.diff([0.,*q[:3]]));nominal=point_yz(angles,p)
 err=max(np.linalg.norm(point_yz(angles+np.radians(d),p)-nominal) for d in itertools.product([-.1,.1],repeat=3))
 print(name,'sample',n,'tool YZ',np.round(p,3),'world YZ',nominal.round(3),'mm, maximum change at sampled error corners',round(err,3),'mm')
