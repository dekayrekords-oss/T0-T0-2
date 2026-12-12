"""Closed-loop bench simulation. The motor parameters below are test fixtures."""
from dataclasses import replace
from telescope import *
def read(t,x):
    return Sample(t,round(x*100),x,.11,x<=.05,x>=103.95,True,True)
def trial():
    c=Telescope(400,.5)
    x=0.; t=0.
    for target in [104,48,0]:
        for step in range(1800):
            s=read(t,x); cmd=c.update(s,target,t)
            assert not cmd.fault,(x,t,cmd)
            assert not(s.extended and cmd.duty>0 or s.retracted and cmd.duty<0)
            if cmd.arrived:break
            x+=cmd.duty*20*.01
            t+=.01
        assert cmd.arrived and abs(x-target)<.15
        print('target',target,'measured',round(x,3),'mm at',round(t,2),'s')
        t+=.01
    for err,changes in [('overcurrent',dict(amps=.6)),('switch',dict(extended=True)),
       ('inhibited',dict(stop=True)),('inhibited',dict(referenced=False)),
       ('stale',dict(t=-1)),('cable_tracking',dict(tip_mm=15))]:
        c=Telescope(400,.5)
        d=c.update(replace(read(0,0),**changes),104,0)
        assert d.fault==err and d.duty==0
        assert c.update(read(.01,0),104,.01).fault==err
    c=Telescope(400,.5)
    for i in range(65):d=c.update(read(i*.01,0),104,i*.01)
    assert d.fault=='no_progress' and d.duty==0
    print('PASS: automatic extension, intermediate stop, home, 7 motor-side fault cases')
if __name__=='__main__':trial()
