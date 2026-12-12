"""Deterministic closed-loop demonstration with synthetic feedback."""
from controller import *
from dataclasses import replace
import json
def feedback(t,p,cloth=True,release=False):
 switches=tuple(d<.02 for i in (3,4) for d in (p[i],HI[i]-p[i]))
 return Feedback(t,p,p[4],max(0,11-p[5])*8 if cloth else 0.,switches,True,True,False,release,p[9]>.99,True)
def run(inject=None,path=keys):
 c=Cycle(path);pos=motors(keys[0][1]);frames=[];wait=0;phase='park';loaded=False
 for i in range(30000):
  t=round(i*.02,3)
  if phase=='lower':loaded=True
  if phase=='present' and pos[5]>25:loaded=False
  f=feedback(t,pos,loaded,wait>=50)
  if path is heavy:f=replace(f,force=f.force*3.125)
  if inject:f=inject(f,phase)
  cmd=c.tick(f,t)
  if cmd.fault:return cmd.fault,frames
  if i%10==0 or cmd.phase!=phase or cmd.phase=='done':
   frames.append(dict(t=t,phase=cmd.phase,q=[round(x,5) for x in drawing(pos)],force=round(f.force,3),turns=[round(x,4) for x in screw_turns(pos)]))
  if cmd.phase=='done':return 'done',frames
  if cmd.phase=='await_release':wait+=1
  phase=cmd.phase;pos=cmd.target # ideal position servos, one 20 ms sample of lag
 raise RuntimeError('simulation timeout')
if __name__=='__main__':
 for name,path in [('trace',keys),('heavy',heavy),('art',art)]:
  result,frames=run(path=path)
  print(name,result,len(frames),frames[-1])
  assert result=='done'
  Path(__file__).with_name(name+'.json').write_text(json.dumps(dict(simulated=True,frames=frames),separators=(',',':')))
