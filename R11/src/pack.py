from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib,re,csv,json,xml.etree.ElementTree as ET
def files_in(dirs):
 return sorted(p for top in dirs for p in Path(top).rglob('*') if p.is_file() and '__pycache__' not in str(p) and not p.name.startswith('.'))
workshop=[Path('README.md'),Path('Toto.html')]+files_in(['Print','Metal','CAD','review','control','src'])
prints=files_in(['Print','Metal','control','review'])
for p in workshop:
 if p.suffix=='.svg':ET.parse(p)
 if p.suffix=='.json':json.loads(p.read_text())
 if p.suffix=='.py':compile(p.read_text(),str(p),'exec')
 if p.suffix=='.md':
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if link.startswith(('https://','http://')):continue
   dest=(p.parent/link).resolve()
   assert dest.exists(),(p,link)
   if p in prints:assert any(f.resolve()==dest or dest in f.resolve().parents for f in prints),(p,link)
for group in ['Print','Metal']:
 name='Index' if group=='Print' else 'Plates'
 with open(f'{group}/{name}.csv') as f:rows=list(csv.DictReader(f))
 assert len(rows)==(67 if group=='Print' else 12)
 for row in rows:
  assert (Path(group)/row['file']).exists()
  assert row.get('slice_warning','OK')=='OK'
assert len(list(Path('Print').glob('*/*.stl')))==67
assert len(list(Path('Metal/Patterns').glob('*.svg')))==14
def report(n):return Path('review/'+n+'.txt').read_text()
for n in ['Large','Medium','Small','Bare','Camera','Tablet','Phone','Hook']:
 assert report(n).strip().endswith('Conflicts above 0.005 cubic mm 0')
 if n in ['Large','Medium','Small']:assert 'Arm components 192' in report(n)
 assert 'Reimport OK '+n+' ' in report('Assemblies') or n=='Bare'
assert 'Reimport OK Folded_large 192' in report('Assemblies')
assert report('Fit').count('38 sampled withdrawal')==7
assert report('Fit').count('31 positions to nominal contact')==6
assert report('Final_sweep').count('Conflicts above 0.005 cubic mm 0')==8
assert 'Errors []' in report('Viewer') and report('Precision').count('PASS')==2
assert 'MAG_case_tether' in Path('Toto.html').read_text() and 'Vision_insert_' in Path('Toto.html').read_text()
for label,files in [('prints',prints),('workshop',workshop)]:
 sums=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p)+'\n' for p in files)
 if label=='workshop':Path('SHA256SUMS.txt').write_text(sums)
 name='Toto_R11_'+label+'.zip'
 with ZipFile(name,'w',compression=ZIP_DEFLATED,compresslevel=6) as z:
  for p in files:z.write(p,'R11/'+str(p))
  z.writestr('R11/SHA256SUMS.txt',sums)
 with ZipFile(name) as z:
  assert z.testzip() is None and len(z.namelist())==len(files)+1
  for row in sums.splitlines():
   checksum,p=row.split('  ',1)
   assert hashlib.sha256(z.read('R11/'+p)).hexdigest()==checksum
  print(name,len(files)+1,'entries',round(Path(name).stat().st_size/1e6,2),'MB. CRC and content hashes OK',flush=True)
