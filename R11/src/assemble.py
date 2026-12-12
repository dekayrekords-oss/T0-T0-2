from tools11 import *
from devices import device
import os
# Temporary generator root avoids touching the released sources during placement.
home=Path.cwd();root=home/'work/placed';root.mkdir(exist_ok=True);os.chdir(root)
for s in ['CAD/parts','Print/01_fit','Print/02_guards','Print/04_palm','Print/05_tools','Metal']:Path(s).mkdir(parents=True,exist_ok=True)
build();precision();base=list(P)
for name in ['Large','Medium','Small','Camera','Phone','Tablet','Hook']:
 for table in [P,G,META]:
  for key in list(table):
   if key not in base:del table[key]
 if name in SIZES:palm();fingers(name)
 else:device(name)
 for stage,label in ([(-1,name),(0,'Folded_large')] if name=='Large' else [(-1,name)]):
  q=frames(name)[stage]
  step(label,P,motion11(q,name))
  dst=home/'CAD/Assemblies'/(label+'.step')
  os.replace('CAD/'+label+'.step',dst)
  items=cq.importers.importStep(str(dst)).solids().vals()
  assert len(P)==len(items) and all(i.isValid() and i.Volume()>0 for i in items)
  print('Reimport OK',label,len(items),flush=True)
