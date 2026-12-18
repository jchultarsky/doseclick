"""DoseClick P0. All dimensions in mm. Run from the repository root."""
import cadquery as cq
import trimesh, json
from pathlib import Path
W=cq.Workplane
days='MON TUE WED THU FRI SAT SUN'.split()
xs=range(-69,70,23)
def block(x,y,z,w,d,h,r=0):
    b=W('XY').box(w,d,h,centered=(True,False,False)).translate((x,y,z))
    return b.edges('|Z').fillet(r) if r else b
def label(s,size,x,y,z):
    return W('XY').text(s,size,0.6,font='Arial',combine=False).translate((x,y,z))
blue='203B51'
gold='FFAE38'
mint='46C5AC'
ivory='F3EFDE'
parts={}
def add(name,obj,color):
    assert obj.val().isValid() and len(obj.solids().vals())==1,name
    parts[name]=(obj,color)
base=block(0,-5,0,165,65,3,2)
bank=block(0,-5,6.5,165,32,26,2)
cover=block(0,-5,32.5,165,32,3,2)
for x,d in zip(xs,days):
    bank=bank.cut(block(x,0,6,15,22,28,2))
    base=base.cut(block(x,-1, -1,17,24,5,2))
    cover=cover.union(block(x,0.6,30.5,13.8,20.8,2,2))
    cover=cover.cut(label(d,5.5,x,11,35))
for j in range(8):
    x=-80.5+j*23
    # The two outer guides are wider, preserving the channel width.
    outside=abs(x)==80.5
    base=base.union(block(x+(1 if x>0 else -1)*0.4*outside,-5,3,3.2 if outside else 2.4,32,3.5))
add('guide',base,blue)
add('hopper',bank,mint)
add('lid',cover,ivory)
gate=block(0,-43,3,19.8,75,3,1).cut(block(0,-27,2,16.6,25,5,1))
gate=gate.union(block(0,-43,6,19.8,12,9,1.5)).union(block(0,27.5,6,19.8,4.5,7,1))
gate=gate.cut(label('PUSH',4.5,0,-37,14.5))
add('button',gate,gold)
foot=block(0,-5,-32,5,65,32,1)
add('leg',foot,blue)
tray=block(0,-13,-32,152,50,17,4).cut(block(0,-10,-29,146,44,16,3))
tray=tray.union(block(0,-23,-32,46,12,5,3)).cut(label('DOSECLICK',5,0,-17,-27.5))
add('tray',tray,ivory)
assembly=cq.Assembly(name='DoseClick')
items=[]
def place(key,x=0,y=0,tag=''):
    b,c=parts[key]
    obj=b.translate((x,y,0))
    items.append((key+tag,obj,c))
    assembly.add(b,loc=cq.Location(cq.Vector(x,y,0)),name=key+tag,color=cq.Color(*[int(c[i:i+2],16)/255 for i in (0,2,4)]))
for k in ['guide','hopper','lid','tray']:place(k)
for x in [-80.0,80.0]:place('leg',x,tag=str(x))
for x,d in zip(xs,days):place('button',x,tag=d)
for k,(b,c) in parts.items():
    p=Path('exports')/(k+'.stl')
    if k=='lid':b=b.rotate((0,0,0),(1,0,0),180)
    if k=='leg':b=b.rotate((0,0,0),(0,1,0),90)
    b=b.translate((0,0,-b.val().BoundingBox().zmin))
    cq.exporters.export(b,str(p),tolerance=.04,angularTolerance=.15)
    m=trimesh.load_mesh(p)
    assert m.is_volume and m.body_count==1,k
    print(k,m.extents,flush=True)
assembly.export('cad/DoseClick.step')
# Check each slider across the same uniform channel, including both end stops.
def overlap(a,b):
    return sum(s.Volume() for s in a.intersect(b).solids().vals())
for i,(name,a,_) in enumerate(items):
    for other,b,_ in items[:i]:
        if a.val().BoundingBox().xmax<=b.val().BoundingBox().xmin or b.val().BoundingBox().xmax<=a.val().BoundingBox().xmin:continue
        assert overlap(a,b)<1e-5,(name,other)
for t in [-.5,0,5,10,15,20,25,26]:
    slide=gate.translate((0,t,0))
    assert overlap(slide,bank)<1e-5 and overlap(slide,base)<1e-5,t
opening=block(0,0,3,15,22,3,2)
assert overlap(opening,gate)>opening.val().Volume()-.001
assert overlap(opening,gate.translate((0,26,0)))<.001
print('Assembly, travel and opening checks passed',flush=True)
# Prearranged print plates. Each disconnected shell is a separate part.
import numpy as np
def plate(number,spec):
    meshes=[]
    for name,x,y in spec:
        m=trimesh.load_mesh('exports/'+name+'.stl')
        if name=="leg":m.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,0,1]))
        m.apply_translation([x-m.bounds[0,0],y-m.bounds[0,1],-m.bounds[0,2]])
        assert np.all(m.bounds[0,:2]>=3.99) and np.all(m.bounds[1]<=176)
        for old in meshes:
            assert np.any(np.maximum(old.bounds[0,:2]-m.bounds[1,:2],m.bounds[0,:2]-old.bounds[1,:2])>=2.99)
        meshes.append(m)
    combined=trimesh.util.concatenate(meshes)
    combined.export(f'exports/plate-{number}.stl')
    print('Plate',number,combined.extents,len(meshes))
plate(1,[('guide',7,5),('hopper',7,73),('lid',7,108),('leg',18,143),('leg',96,143)])
plate(2,[('button',7+24*i,7) for i in range(7)]+[('tray',14,92)])
plate('navy',[('guide',7,39),('leg',18,109),('leg',96,109)])
plate('teal',[('hopper',7,74)])
plate('ivory',[('tray',14,41),('lid',7,107)])
plate('gold',[('button',7+24*i,52) for i in range(7)])
