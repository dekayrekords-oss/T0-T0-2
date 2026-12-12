from path11 import *
from pathlib import Path
import json,csv,sys
sys.path.insert(0,'control')
from precision import joint_gravity
def calculate(n):
 info=json.load(open('CAD/core.json'))
 if n!='Bare':info.update(json.load(open('CAD/Tools/'+n+'.json')))
 mass={'S_RS04':1.44,'E_RS06':.624,'W_RS00':.313,'PAD_Air5_fit':.462,'MAG_phone_fit':.24,'MAG_A2140_fit':.055,'Vision_IMX415':.03,'Vision_glass':.001,'Vision_barrel':.005,'MAG_lead':.015}
 chunks=[]
 for k,(g,c,m,v,p) in info.items():
  if m=='output' or 'key' in k:continue
  kg=mass.get(k,.055 if m=='servo' else .004 if m=='sensor' else v*1e-6*(7.85 if m in ['fastener','brake','hardware','magnet'] else 1.25 if m=='print' else 2.70))
  chunks.append((g,kg,np.array(p+[1.])))
 chunks.extend([('upper',.05,np.array([0.,0.,100.,1.])),('fore',.05,np.array([0.,0.,145.,1.])),('hand',.03,np.array([30.,0.,50.,1.]))])
 rows=[];vals=[];edge=-130.
 for idx,(i,q) in enumerate(sequence(n,25)):
  t=motion11(q,n);orig=[t[g][1,3] for g in ['upper','fore','hand']]
  bits=[({'base':-1,'upper':0,'fore':1}.get(g,2),kg,(t[g]@p)[1]) for g,kg,p in chunks]
  loaded=n=='Hook' and i>=14
  for seat in ([-6,6] if loaded else [0]):
   a=list(bits)
   if loaded:a.append((2,4.5359237,(t['hand']@np.array([56.225,seat,102.,1.]))[1]))
   g=joint_gravity(orig,[(j,m,y) for j,m,y in a if j>=0])
   tipping=sum(m*max(0,edge-y) for j,m,y in a)
   resisting=sum(m*max(0,y-edge) for j,m,y in a)
   need=max(0,(1.5*tipping-resisting)/-edge)
   rows.append([n,idx,*q,int(loaded),seat,*g,need]);vals.append([*abs(g*1.5),need])
 print(n,'model mass incl devices, kg',round(sum(m for g,m,p in chunks),3),'factored |Nm| S E W and other centered kg for hypothetical support at -130 mm:',np.max(vals,axis=0).round(3))
 return rows
if __name__=='__main__':
 print('Offline only. These are static model estimates. 10 lb on the hook during final lift only. Other grippers empty. Camera deck empty. Phone 240g + puck 55g, tablet 462g.')
 with open('control/Gravity.csv','w') as f:
  w=csv.writer(f);w.writerow('tool index A B C gap_mm shutter hook_load seat_mm S_hold_Nm E_hold_Nm W_hold_Nm extra_centered_kg'.split())
  for n in TOOLS:w.writerows(calculate(n))
 print('CAD centers, maker upper actuator mass, 0.13 kg wiring, 1.25 g/cc printed parts, aluminum stock, steel hardware proxy. Independent axis maxima. Excludes actual cable drag, hardware variation, accelerations, touch and side tipping.')
