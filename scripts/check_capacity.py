"""Static fit of 70 inert discs in the exported, closed STEP assembly."""
from pathlib import Path
import cadquery as cq
from itertools import combinations
from math import pi

# Discs touch their supporting surfaces but may not overlap any solid.
solids=cq.importers.importStep(str(Path('cad/DoseClick.step'))).solids().vals()
assert len(solids)==24
centers=[(x,y,6+5*k) for x in range(-69,70,23)
         for y,count in [(7,4),(19,3),(31,3)] for k in range(count)]
assert len(centers)==70
for (x,y,z),(u,v,w) in combinations(centers,2):
    assert abs(w-z)>=5 or (x-u)**2+(y-v)**2>=100
for x,y,z in centers:
    disc=cq.Solid.makeCylinder(5,5,cq.Vector(x,y,z))
    for part in solids:
        b=part.BoundingBox()
        if b.zmax<z or b.zmin>z+5 or b.xmax<x-5 or b.xmin>x+5:continue
        assert disc.intersect(part).Volume()<1e-6,(x,y,z)
print('70 dummy discs fit statically. Approximate clear volume per pocket:',
      round((15*38-(4-pi)*2**2)*34/1000,1),'mL')
