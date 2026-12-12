from trace import *
def test():
 result,frames=run()
 assert result=='done' and frames[-1]['q']==list(keys[0][1])
 assert max(f['q'][4] for f in frames)==104
 assert max(f['q'][3] for f in frames)==53
 assert max(f['turns'][1] for f in frames)==26
 assert any(f['phase']=='await_release' and 32<=f['force']<=36 for f in frames)
 assert any(f['phase']=='carry' and f['q'][4]<50 for f in frames)
 checks=[
 ('stale','start',dict(t=-1)),('not_homed','start',dict(homed=False)),
 ('portal_not_clear','extend',dict(clear=False)),('force_limit','grasp',dict(force=48)),
 ('emergency_stop','lift',dict(estop=True)),('grip_loss','await_release',dict(force=0)),
 ('missed_grasp','grasp',dict(force=0)),('bad_reading','upper',dict(inner=float('nan'))),
 ('cable_desync','extend',dict(inner=45)),('limit_mismatch','reach',dict(switches=(True,False,True,False))),
 ('release_failed','present',dict(force=10))]
 for fault,stage,fields in checks:
  result,_=run(lambda f,phase:replace(f,**fields) if phase==stage else f)
  assert result==fault,(result,fault)
 c=Cycle()
 for i in range(50):out=c.tick(feedback(i*.02,motors(keys[0][1]),False),i*.02)
 assert out.fault.startswith('stall_') and not out.target
 assert c.tick(feedback(1.,motors(keys[2][1]),False),1.).fault==out.fault
 print('PASS: full cycle, 12 fault cases, latched stop')
if __name__=='__main__':test()

def test_new_axes():
 for path in [heavy,art]:
  result,frames=run(path=path)
  assert result=='done' and frames[-1]['q']==list(path[0][1])
  if path is heavy:
   assert max(f['q'][4] for f in frames)==34
   assert 100<=max(f['force'] for f in frames)<120
   assert all(f['q'][4]==0 for f in frames if f['q'][9]>.001)
   assert all(f['q'][9]==1 for f in frames if f['phase']=='await_release')
  else:
   assert all(abs(f['q'][6])<.1 for f in frames if f['q'][3]<53)
   for i,lo,hi in [(6,-36,52),(7,-125,125),(8,-125,125)]:
    vals=[f['q'][i] for f in frames];assert min(vals)==lo and max(vals)==hi
 for expected,stage,fields in [('drive_inhibit','start',dict(brakes_ready=False)),('drive_inhibit','secure',dict(overload=True)),('drive_inhibit','grasp',dict(hot=True)),('key_mismatch','draw',dict(key_engaged=False))]:
  state,_=run(lambda f,k:replace(f,**fields) if k==stage else f,path=heavy)
  assert state==expected,(state,expected)
 c=Cycle(heavy)
 for index,val,expected in [(6,5,'sweep_inhibit'),(9,1,'key_mismatch')]:
  f=feedback(0,motors(keys[0][1]),False)
  pos=list(f.p);pos[index]=val
  cmd=Cycle().tick(replace(f,p=tuple(pos)),0)
  assert cmd.fault==expected and cmd.apply_brakes and not cmd.target
 print('PASS: articulation and close-lift returns, interlocked retraction, key, drive and brake faults')
if __name__=='__main__':test_new_axes()
