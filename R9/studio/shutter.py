"""Flexible shutter travel. The moving parts describe the exposed sheet, not axial strain."""
import numpy as np, math
from poses import transform
ANG=-math.degrees(math.atan(.175));P=transform(ANG,[0,-141.5,200])
OPEN=178
TRAVEL=199.5
def span(tag,t):
 a=TRAVEL*t; top=148
 if tag==1:return min(-1+a,147.94),top
 if tag==2:return -52+a,min(-1+a,147.90)
 if tag==3:return -56+a,-52+a
 if tag>=4:
  # Printed stripe clips at the slot with the exposed fabric.
  lo,hi={4:(4,136),5:(12,15),6:(20,23),7:(88,121),8:(-42,-35)}[tag]
  # Preserve the order of the ink bands as their exposed area vanishes.
  cut={4:147.40,5:147.30,6:147.50,7:147.65,8:147.1}[tag]
  return min(lo+a,cut),min(hi+a,cut+.025)
 return 0,1
def motion(tag,angle):
 if not tag:return np.eye(4)
 lo,hi=span(tag,0);l,h=span(tag,angle/OPEN)
 m=np.eye(4);m[2,2]=(h-l)/(hi-lo);m[2,3]=l-m[2,2]*lo
 return P@m@np.linalg.inv(P)
