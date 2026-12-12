from pathlib import Path
v=Path('../R9/studio/vendor')
a=Path('src/index.template').read_text()
for k,p in [('THREE',v/'three.min.js'),('ORBIT',v/'OrbitControls.js'),('MODEL',Path('work/assets.json')),('RAW',Path('work/buffers.json'))]:a=a.replace('__'+k+'__',p.read_text())
Path('Toto.html').write_text(a.replace('<!DOCTYPE html>','<!DOCTYPE html>\n<!-- '+(v/'LICENSE.three.txt').read_text()+' -->'))
