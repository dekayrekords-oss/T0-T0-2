from main import *
# Same pilot clearances and through openings as the complete palm.
case=rect(0,4,-15,15,-30,30,2)
case=case.cut(rect(-1,6,-10.5,10.5,-21,21,1))
case=bore(case,[(dy,dz) for dy in (-5,5) for dz in (-23.9,24.1)],3.45)
for tag,v in [('Servo_ear_check',case),('Horn_check',bore(ring(0,4.75,0,0,10.75,3.5),[(-7.5,0),(7.5,0)],3.4))]:
 a=v.val();b=a.BoundingBox();a.translate((-b.xmin,-b.ymin,-b.zmin)).exportStl('Print/06_precision/'+tag+'.stl',tolerance=.025,angularTolerance=.13,relative=False)
# Dry palm surrogate. Center screw loosely retains the dummy disc and lets it pivot.
def surrogate(name,w,rot=-90):
 a=trim(w).rotate((0,0,0),(0,1,0),rot);b=a.BoundingBox()
 a.translate((-b.xmin,-b.ymin,-b.zmin)).exportStl('Print/00_dummies/'+name+'.stl',tolerance=.025,angularTolerance=.13,relative=False)
servo=cube(9.5,46.5,-10,10,53.1,94,1.4).union(cube(36.3,38.8,-10,10,46.55,100.55,1))
servo=drill(servo.union(rod(46.5,48.6,0,84,6.6)),[(i,j) for i in (-5,5) for j in (49.7,97.7)],2.5)
surrogate('MG996R_fit_x2',drill(servo,[(0,84)],2.5,38,49))
disc=rod(48.6,52.6,0,84,5).union(rod(50.5,52.6,0,84,10.5))
surrogate('MG996R_disc_x2',drill(drill(disc,[(0,84)],3.4),[(-7.5,84),(7.5,84)],2.5))
camera=cube(11,49,-19,19,108,109.6,1,'Z').union(vert(109.6,122,30,0,8.4)).union(vert(122,123,30,0,6))
for x in (14,46):
 for y in (-16,16):camera=camera.cut(vert(107,111,x,y,1.2))
surrogate('Vision_fit',camera,0)
