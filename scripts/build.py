"""DoseClick P2. All dimensions in mm. Run from the repository root."""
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
base=block(0,-5,0,172,96,3,2)
bank=block(0,-5,6.5,165,48,36,2)
cover=block(0,-5,42.5,165,48,3,2)
for x,d in zip(xs,days):
    bank=bank.cut(block(x,0,6,15,38,38,2))
    base=base.cut(block(x,-1, -1,17,40,5,2))
    cover=cover.union(block(x,0.6,40.5,13.8,36.8,2,2))
    cover=cover.cut(label(d,5.5,x,19,45))
for j in range(8):
    x=-80.5+j*23
    # The two outer guides are wider, preserving the channel width.
    outside=abs(x)==80.5
    base=base.union(block(x+(1 if x>0 else -1)*2.15*outside,-5,3,6.7 if outside else 2.4,48,3.5))
add('guide',base,blue)
add('hopper',bank,mint)
add('lid',cover,ivory)
gate=block(0,-59,3,19.8,107,3,1).cut(block(0,-43,2,16.6,41,5,1))
gate=gate.union(block(0,-59,6,19.8,12,9,1.5)).union(block(0,43.5,6,19.8,4.5,7,1))
gate=gate.cut(label('PUSH',4.5,0,-53,14.5))
add('button',gate,gold)
# Right-hand runner, in assembly coordinates. Mirror it for the left leg.
# Raised lands nest in the drawer when seated. Lift 1.2 mm to clear them.
right=block(84.25,-5,-32,3.5,96,32,.65)
rail=block(81,-4,-26,3.2,57,3,.6)
stop=block(79.5,53,-27,7,4,10,.5)
bump=W("YZ",origin=(79.5,0,0)).polyline(
    [(-3,-23),(0,-22.2),(2,-22.2),(5,-23)]).close().extrude(3)
right=right.union(rail).union(stop).union(bump)
add('leg-right',right,blue)
add('leg-left',right.mirror('YZ'),blue)
tray=block(0,-13,-30,164,66,17,2).cut(block(0,-10,-27,153,60,16,2))
tray=tray.union(block(0,-66,-30,46,56,5,3)).cut(label('DOSECLICK',5,0,-56,-25.5))
# The raised lip is outside the extended buttons.
tray=tray.union(block(0,-66,-25,42,4,6,1))
slot=W("XZ",origin=(0,55,0)).polyline(
    [(79,-27.7),(83,-27.7),(83,-20.3),(80.3,-23),(79,-23)]).close().extrude(70)
seat=W("YZ",origin=(79,0,0)).polyline(
    [(-4,-23.2),(-4,-23),(-.5,-22),(2.5,-22),(6,-23),(6,-23.2)]).close().extrude(4)
for tool in (slot,seat):
    tray=tray.cut(tool).cut(tool.mirror('YZ'))
add('tray',tray,ivory)
assembly=cq.Assembly(name='DoseClick')
items=[]
def place(key,x=0,y=0,tag=''):
    b,c=parts[key]
    obj=b.translate((x,y,0))
    items.append((key+tag,obj,c))
    assembly.add(b,loc=cq.Location(cq.Vector(x,y,0)),name=key+tag,color=cq.Color(*[int(c[i:i+2],16)/255 for i in (0,2,4)]))
for k in ['guide','hopper','lid','tray']:place(k)
for side in ('left','right'):place('leg-'+side)
for x,d in zip(xs,days):place('button',x,tag=d)
for k,(b,c) in parts.items():
    p=Path('exports')/(k+'.stl')
    if k=='lid':b=b.rotate((0,0,0),(1,0,0),180)
    if k.startswith('leg-'):b=b.rotate((0,0,0),(0,1,0),90 if k=='leg-right' else -90)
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
for t in [-.5,0,5,10,15,20,25,30,35,40,42]:
    slide=gate.translate((0,t,0))
    assert overlap(slide,bank)<1e-5 and overlap(slide,base)<1e-5,t
opening=block(0,0,3,15,38,3,2)
assert overlap(opening,gate)>opening.val().Volume()-.001
assert overlap(opening,gate.translate((0,42,0)))<.001
print('Assembly, travel and opening checks passed',flush=True)
# Prearranged print plates. Each disconnected shell is a separate part.
import numpy as np
def plate(number,spec):
    meshes=[]
    for name,x,y in spec:
        m=trimesh.load_mesh('exports/'+name+'.stl')
        if name.startswith('leg-'):m.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,0,1]))
        m.apply_translation([x-m.bounds[0,0],y-m.bounds[0,1],-m.bounds[0,2]])
        assert np.all(m.bounds[0,:2]>=3.99) and np.all(m.bounds[1]<=176)
        for old in meshes:
            assert np.any(np.maximum(old.bounds[0,:2]-m.bounds[1,:2],m.bounds[0,:2]-old.bounds[1,:2])>=2.99)
        meshes.append(m)
    combined=trimesh.util.concatenate(meshes)
    combined.export(f'exports/plate-{number}.stl')
    print('Plate',number,combined.extents,len(meshes))
frame=[('guide',4,6),('leg-left',42,105),('leg-right',42,140)]
buttons=[('button',7+24*i,10) for i in range(7)]
catch=[('tray',8,5),('lid',7,127)]
plate(1,frame)
plate(2,buttons+[('hopper',7,121)])
plate(3,catch)
plate('navy',frame)
plate('teal',[('hopper',7,66)])
plate('ivory',catch)
plate('gold',buttons)
# Test contact on each side, including the sloped seat and full withdrawal.
for leg in [right,right.mirror('YZ')]:
    for lift in (0,.4,.8,1.2):
        assert overlap(tray.translate((0,0,lift)),leg)<1e-5
    for travel in (1,2,4,8,16,30,45,50,55,58,60,80):
        assert overlap(tray.translate((0,-travel,1.2)),leg)<1e-5,travel
    assert overlap(tray.translate((0,1,0)),leg)>.1 # stop
    assert overlap(tray.translate((0,-5,0)),leg)>.1 # detent
assert tray.val().BoundingBox().ymax-60<right.val().BoundingBox().ymin
print('Rear stop, detent, lift and withdrawal passed')
