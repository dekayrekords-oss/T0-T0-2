from pathlib import Path
import json,subprocess,sys,os,shutil
root=Path('/Applications/BambuStudio.app/Contents')
settings=root/'Resources/profiles/BBL'
out=Path('work/slice').resolve()
def flatten(folder,name):
 p=settings/folder/(name+'.json')
 d=json.load(open(p));inherit=d.pop('inherits',None)
 if inherit:d={**flatten(folder,inherit),**d}
 return d
for kind,name in [('machine','Bambu Lab X1 Carbon 0.4 nozzle'),('process','0.20mm Standard @BBL X1C'),('filament','Bambu PLA Basic @BBL X1C')]:
 d=flatten(kind,name)
 if kind=='process':d.update(enable_support='1',support_type='normal(auto)',support_on_build_plate_only='0')
 json.dump(d,open(out/(kind+'.json'),'w'),indent=1)
for x in sorted(Path('Print').glob('*/*.stl')):
 if len(sys.argv)>1 and sys.argv[1] not in x.stem:continue
 folder=out/x.stem;folder.mkdir(exist_ok=True)
 with open(folder/'run.log','w') as f:
  p=subprocess.run([str(root/'MacOS/BambuStudio'),'--debug','3','--load-settings',str(out/'machine.json')+';'+str(out/'process.json'),'--load-filaments',str(out/'filament.json'),'--orient','0','--arrange','1','--slice','0','--outputdir',str(folder),str(x.resolve())],cwd=folder,stdout=f,stderr=f)
 print(x.stem,p.returncode,flush=True)
