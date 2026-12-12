"""Portable position loop for a bidirectional telescope drive. No physical I/O.
Inputs are output-shaft counts from a homed zero and independent tip travel.
The caller must enforce a motor-driver watchdog and hold when PWM is zero.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Sample:
    t:float
    ticks:int
    tip_mm:float
    amps:float
    retracted:bool
    extended:bool
    referenced:bool=False
    permit:bool=False
    stop:bool=False

@dataclass(frozen=True)
class Drive:
    duty:float
    arrived:bool
    fault:str

class Telescope:
    def __init__(self,counts_per_screw_turn,max_current):
        if not isfinite(counts_per_screw_turn) or counts_per_screw_turn<80 or not isfinite(max_current) or max_current<=0:
            raise ValueError('Configure encoder resolution and current threshold')
        self.counts=counts_per_screw_turn
        self.limit=max_current
        self.fault=''
        self.last=None
        self.u=0
        self.still=0.
        self.wrong=0.
    def halt(self,reason):
        self.u=0.
        self.fault=reason
        return Drive(0.,False,reason)
    def update(self,s,target_mm,now):
        if self.fault:return self.halt(self.fault)
        if s.stop or not s.permit or not s.referenced:return self.halt('inhibited')
        if not all(isinstance(v,(float,int)) and isfinite(v) for v in [now,target_mm,s.t,s.ticks,s.tip_mm,s.amps]):return self.halt('invalid_input')
        if abs(s.amps)>=self.limit:return self.halt('overcurrent')
        dt=s.t-self.last.t if self.last else .01
        if not (0<dt<=.05 and 0<=now-s.t<=.05):return self.halt('stale')
        tip=4*s.ticks/self.counts
        if not (0<=target_mm<=104 and -.2<=tip<=104.2 and -.2<=s.tip_mm<=104.2):return self.halt('travel')
        if abs(s.tip_mm-tip)>1:return self.halt('cable_tracking')
        for on,d in [(s.retracted,tip),(s.extended,104-tip)]:
            if type(on)!=bool or (on and d>.6) or (not on and d<.01):return self.halt('switch')
        delta=0 if not self.last else s.ticks-self.last.ticks
        self.still=self.still+dt if abs(self.u)>.07 and not delta else 0.
        self.wrong=self.wrong+dt if delta*self.u<0 else 0.
        if self.still>.35 or self.wrong>.08:return self.halt('no_progress')
        self.last=s
        error=target_mm-tip
        if target_mm==0:ok=s.retracted
        elif target_mm==104:ok=s.extended
        else:ok=abs(error)<=.12
        if ok:
            self.u=0.
            return Drive(0.,True,'')
        if (error<0 and s.retracted) or (error>0 and s.extended):
            self.u=0.
            return Drive(0.,True,'') if abs(error)<=.15 else self.halt('limit')
        # Proportional position control with slew limit and a zero-duty reversal.
        desired=min(.8,max(.09,abs(error)*.18))*(1 if error>0 else -1)
        if self.u*desired<0:self.u=0.
        else:self.u+=max(-3*dt,min(3*dt,desired-self.u))
        return Drive(self.u,False,'')
