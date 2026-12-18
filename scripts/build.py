"""DoseClick P4. Rigid parts and the relaxed one-piece button, units mm."""
from pathlib import Path
import math
import cadquery as cq
import numpy as np
import trimesh
W=cq.Workplane
days='MON TUE WED THU FRI SAT SUN'.split()
xs=list(range(-69,70,23))
def block(x,y,z,w,d,h,r=0):
    b=W('XY').box(w,d,h,centered=(True,False,False)).translate((x,y,z))
    return b.edges('|Z').fillet(r) if r else b
def label(s,size,x,y,z):
    return W('XY').text(s,size,0.6,font='Arial',combine=False).translate((x,y,z))
def section(w,pts):
    return W('YZ',origin=(-w/2,0,0)).polyline(pts).close().extrude(w)
def shaft(w,r):
    return W('YZ',origin=(-w/2,48,4)).circle(r).extrude(w)
blue='203B51'
gold='FFAE38'
mint='46C5AC'
ivory='F3EFDE'
parts={}
def add(name,obj,color):
    assert obj.val().isValid() and len(obj.solids().vals())==1,name
    parts[name]=(obj,color)
bank=block(0,-5,6.5,172,48,36,3)
cover=block(0,-5,42.5,165,48,3,4).edges('>Z').fillet(1)
for x,d in zip(xs,days):
    bank=bank.cut(block(x,0,6,15,38,38,2))
    cover=cover.union(block(x,.6,40.5,13.8,36.8,2,2))
    cover=cover.cut(label(d,5.5,x,19,45))
for i in range(8):
    bank=bank.union(block(-80.5+23*i,42,-1,4,12,43.5))
# Teardrop roof faces the print-up direction (-Z when hopper is inverted).
bank=bank.cut(shaft(168,2.45)).cut(section(168,[(45.55,4),(50.45,4),(48,.535)]))
add('hopper',bank,mint)
add('lid',cover,ivory)
# Hinged flap with an integral reset lever and flat-sided printable pivot pin.
door=block(0,-12,3,18,60,3).union(shaft(18,4.25))
door=door.union(section(18,[(47,2),(61,-12),(64,-9),(50,5)])).cut(shaft(20,2.45))
# The lever tip is a half-round across its thickness, with eased sides.
for pt in [(0,61,-12),(0,64,-9)]:
    door=door.edges(cq.selectors.NearestToPointSelector(pt)).fillet(1.9)
door=door.edges(cq.selectors.BoxSelector((-10,56,-14),(10,65,-4))).fillet(.85)
add('door',door,gold)
pin=shaft(164,2).cut(block(0,44,0,166,8,2.5))
add('pin',pin,blue)
# Key, latch and leaf form one extrusion. Print flat on its side.
key=section(16,[(-41,-39),(-14,-39),(-14,-34),(-15.7,-34),
    (-15.7,-1),(-10,-1),(-10,2.2),(-12,3),(-20,3),(-20,8),(-40,8),
    (-40,-1),(-17.3,-1),(-17.3,-34),(-36,-34),(-36,-6),
    (-40,-6),(-40,-34),(-41,-34)])
for y,z in [(-15.7,-34),(-17.3,-34),(-17.3,-1),(-15.7,-1)]:
    key=key.edges(cq.selectors.NearestToPointSelector((0,y,z))).fillet(1.25)
# Round both top shoulders and the two long contact edges. No sharp ribs.
for yy in (-40,-20):
    key=key.edges(cq.selectors.NearestToPointSelector((0,yy,8))).fillet(3.4)
key=key.edges('|Y and >Z').fillet(1.35)
add('key',key,gold)
# Alignment sockets locate the seven flexure roots.
beam=block(0,-46,-47,165,34,8).edges(cq.selectors.NearestToPointSelector((0,-46,-39))).fillet(2)
for x in xs:
    beam=beam.cut(block(x,-41.3,-40,16.6,27.6,2))
# Vertical front rib raises bending stiffness across the full keybed span.
beam=beam.union(block(0,-46,-40,165,3.5,9).edges('|X and >Z').fillet(1.4))
add('keybed',beam,blue)
# The installed key is lowered into the socket. Raise the entire bed 1 mm.
# The front edge of the rear beam arrests the lower face at 89 degrees.
ang=math.radians(89)
stop_y=48-(34*math.cos(ang)-1)/math.sin(ang)
add('backstop',block(0,stop_y,-40,165,10,10),blue)
foot=block(0,-70,-84,25,150,6,5).edges('>Z').fillet(1.5)
# Keep the perimeter, end pads and a continuous 6 mm landing on either edge.
for y in (-56,-9,38):
    foot=foot.cut(block(0,y,-85,12,36,8,5))
add('foot',foot,blue)
# Right-hand runner, in assembly coordinates. Mirror it for the left leg.
right=block(84.25,-60,-78,3.5,134,84.5).edges("|X").fillet(5).edges(">X").fillet(.85)
# Blind pockets leave a 1.2 mm continuous outer skin and retain load posts.
for y,z,dy,dz in [(-52,-36,39,35),(-4,-61,42,60),(46,-24,19,23),(-51,-69,36,13)]:
    pocket=W('XY').box(6,dy,dz,centered=False).translate((78.8,y,z)).edges('|X').fillet(5)
    right=right.cut(pocket)
# Raised lands nest in the drawer when seated. Lift 1.2 mm to clear them.
rail=block(81,-4,-26,3.2,57,3,.6)
stop=block(79.5,53,-27,7,4,10,.5)
bump=W("YZ",origin=(79.5,0,0)).polyline(
    [(-3,-23),(0,-22.2),(2,-22.2),(5,-23)]).close().extrude(3)
right=right.union(rail.union(stop).union(bump).translate((0,0,-46)))
# Stops register the beams. Front shoulders transmit button loads into the legs.
for y,z,depth in [(-46,-46,34),(stop_y,-40,10)]:
    right=right.union(block(79.75,y,z-4,6,depth,4))
    right=right.union(block(79.75,y+depth,z-4,6,2,8))
add('leg-right',right,mint)
add('leg-left',right.mirror('YZ'),mint)
tray=block(0,-13,-30,164,66,17,2).cut(block(0,-10,-27,153,60,16,2)).edges('>Z').fillet(.9)
tray=tray.union(block(0,-66,-30,46,56,5,5).edges(">Z").fillet(1.2)).cut(label('DOSECLICK',5,0,-56,-25.5))
tray=tray.cut(block(0,-47,-32,28,26,9,8))
# The raised lip is outside the extended buttons.
tray=tray.union(block(0,-65,-25,42,4,6,1.9).edges(">Z").fillet(1.6))
slot=W("XZ",origin=(0,55,0)).polyline(
    [(79,-27.7),(83,-27.7),(83,-20.3),(80.3,-23),(79,-23)]).close().extrude(70)
seat=W("YZ",origin=(79,0,0)).polyline(
    [(-4,-23.2),(-4,-23),(-.5,-22),(2.5,-22),(6,-23),(6,-23.2)]).close().extrude(4)
for tool in (slot,seat):
    tray=tray.cut(tool).cut(tool.mirror('YZ'))
tray=tray.translate((0,0,-46))
add('tray',tray,ivory)
items=[]
assembly=cq.Assembly(name='DoseClick')
def place(k,x=0,y=0,z=0,tag=''):
    b,c=parts[k]
    loc=cq.Location(cq.Vector(x,y,z))
    items.append((k+tag,b.translate((x,y,z)),c))
    assembly.add(b,loc=loc,name=k+tag,color=cq.Color(*[int(c[i:i+2],16)/255 for i in (0,2,4)]))
for k in ('hopper','lid','pin','backstop','leg-left','leg-right','tray'):place(k)
place('keybed',z=1)
for x in [-94,94]:place('foot',x,tag='Left' if x<0 else 'Right')
for k in ('key','door'):
    for x,d in zip(xs,days):place(k,x,tag=d)
def overlap(a,b):
    return sum(s.Volume() for s in a.intersect(b).solids().vals())
def check():
    for i,(n,a,c) in enumerate(items):
        for m,b,_ in items[:i]:
            aa,bb=a.val().BoundingBox(),b.val().BoundingBox()
            if any(getattr(aa,k+'max')<=getattr(bb,k+'min')+1e-6 or getattr(bb,k+'max')<=getattr(aa,k+'min')+1e-6 for k in 'xyz'):continue
            assert overlap(a,b)<1e-5,(n,m,overlap(a,b))
    for angle in [0,1,3,5,8,15,25,45,60,75,84,88,89]:
        flap=door.rotate((0,48,4),(1,48,4),angle)
        for k in ['hopper','pin','backstop','tray']:
            assert overlap(flap,parts[k][0])<1e-5,(angle,k)
        if angle>=8:assert overlap(flap,key)<1e-5,angle
        assert flap.val().BoundingBox().zmin>-57.8
    assert overlap(door.rotate((0,48,4),(1,48,4),90),parts['backstop'][0])>.01
    for leg in [right,right.mirror('YZ')]:
        for travel in (0,1,4,8,16,30,45,55,58,60,80):
            assert overlap(tray.translate((0,-travel,1.2)),leg)<1e-5
        assert overlap(tray.translate((0,1,0)),leg)>.1
        assert overlap(tray.translate((0,-5,0)),leg)>.1
def printable(k,b):
    if k in ('hopper','lid'):b=b.rotate((0,0,0),(1,0,0),180)
    if k in ('door','key','leg-left','leg-right'):
        b=b.rotate((0,0,0),(0,1,0),-90 if k=='leg-left' else 90)
    return b.translate((0,0,-b.val().BoundingBox().zmin))
if __name__=='__main__':
    check()
    assembly.export('cad/DoseClick.step')
    for k,(b,c) in parts.items():
        p=Path('exports')/(k+'.stl')
        cq.exporters.export(printable(k,b),str(p),tolerance=.04,angularTolerance=.15)
        m=trimesh.load_mesh(p)
        assert m.is_volume and m.body_count==1,k
        print(k,m.extents,flush=True)
