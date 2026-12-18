"""Verify native occurrence mapping, pivots, STEP parity, and plate contents."""
import json,hashlib,zipfile
from math import radians,isclose
from pathlib import Path
import trimesh
from mechanics import test
with zipfile.ZipFile('cad/DoseClick-Assembly.sc') as z:
    doc=json.loads(z.read('document.json'))
    step=Path('cad/DoseClick.step').read_bytes()
    assert z.read('blobs/'+hashlib.sha256(step).hexdigest()+'.step')==step
occ={o['id']:o for o in doc['occurrences'] if o['parent']}
assert len(occ)==24 and len({o['component'] for o in occ.values()})==11
ground,=[i for i,o in occ.items() if o['grounded']]
assert occ[ground]['name']=='hopper'
joints=doc['assembly']['joints']
assert len(joints)==23 and {j['b']['occurrence'] for j in joints}==set(occ)-{ground}
days='MON TUE WED THU FRI SAT SUN'.split()
assert {j['name'] for j in joints if j['kind']=='revolute'}==set(days)
for j in joints:
    assert j['a']['occurrence']==ground
    n=j['name']
    obj=occ[j['b']['occurrence']]
    if n=='Tray':
        assert obj['name']=='tray' and j['kind']=='planar'
        assert j['limits']==[[0,120],[0,1.2],[0,0]] and j['values']==[0,0,0]
        assert j['a']['snap']['x']==[0,-1,0] and j['a']['snap']['z']==[-1,0,0]
    elif n=='Lid':
        assert obj['name']=='lid' and j['kind']=='slider' and j['limits']==[[0,45]]
    elif n in days:
        assert obj['name']=='door'+n and j['values']==[0]
        assert isclose(j['limits'][0][1],radians(89))
        assert j['a']['snap']['origin']==[23*(days.index(n)-3),48,4]
        assert j['a']['snap']['z']==[1,0,0]
    else:
        assert j['kind']=='rigid'
for k,count in dict(navy=6,teal=2,ivory=2,keys=7,doors=7,test=8).items():
    m=trimesh.load_mesh(f'exports/plate-{k}.stl')
    assert m.is_volume and m.body_count==count and max(m.extents)<=172.01
    with zipfile.ZipFile(f'print/{k}.3mf') as p:
        cfg=p.read('Metadata/Slic3r_PE_model.config')
        assert b'key="perimeters"' in cfg and b'key="fill_density"' in cfg
test()
print('Assembly, STEP and layouts passed')
