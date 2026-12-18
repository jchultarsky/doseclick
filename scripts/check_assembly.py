"""Verify the closed SolidCraft assembly and the expected joint graph."""
from pathlib import Path
import json, zipfile
with zipfile.ZipFile(Path('cad/DoseClick-Assembly.sc')) as archive:
    doc = json.loads(archive.read('document.json'))
occ = {o['id']:o for o in doc['occurrences'] if o['parent']}
assert len(occ)==13 and len({o['component'] for o in occ.values()})==7
guide, = [i for i,o in occ.items() if o['grounded']]
assert occ[guide]['name']=='guide'
joints=doc['assembly']['joints']
assert len(joints)==12 and {j['b']['occurrence'] for j in joints}==set(occ)-{guide}
days='MON TUE WED THU FRI SAT SUN'.split()
axes={day:([0,1,0],42) for day in days}
axes.update(Lid=([0,0,1],45))
for j in joints:
    assert j['a']['occurrence']==guide
    n=j['name']
    obj=occ[j['b']['occurrence']]
    if n=='Tray':
        assert obj['name']=='tray' and j['kind']=='planar'
        assert j['limits']==[[0,80],[0,1.2],[0,0]] and j['values']==[0,0,0]
        assert j['a']['snap']['x']==[0,-1,0] and j['a']['snap']['z']==[-1,0,0]
        assert obj['transform'][3][:3]==[0,0,0]
    elif n in axes:
        z,dist=axes[n]
        assert j['kind']=='slider' and j['limits']==[[0,dist]] and j['values']==[0]
        assert j['a']['snap']['z']==z
        assert obj['name']==('button'+n if n in days else n.lower())
        x=23*(days.index(n)-3) if n in days else 0
        assert obj['transform'][3][:3]==[x,0,0]
    else:
        assert j['kind']=='rigid' and obj['name'].startswith(('hopper','leg'))
assert set(axes)=={j['name'] for j in joints if j['kind']=='slider'}
print('13 placements, 7 definitions, 3 fixed joints, 8 sliders and a lift-out tray verified.')
