"""Generate full-size MINI+ layouts and a separate one-channel dry-fit sample."""
from build import *
def load(name):
    return trimesh.load_mesh('exports/'+name+'.stl')
def plate(name,spec):
    meshes=[]
    for part,x,y,*turn in spec:
        m=load(part) if isinstance(part,str) else part.copy()
        if turn:m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[0,0,1]))
        m.apply_translation([x-m.bounds[0,0],y-m.bounds[0,1],-m.bounds[0,2]])
        assert np.all(m.bounds[0,:2]>=3.99) and np.all(m.bounds[1]<=176.01),(name,m.bounds)
        for other in meshes:
            assert np.any(np.maximum(other.bounds[0,:2]-m.bounds[1,:2],m.bounds[0,:2]-other.bounds[1,:2])>=2.99),name
        meshes.append(m)
    combined=trimesh.util.concatenate(meshes)
    out=f'exports/plate-{name}.stl'
    combined.export(out)
    actual=trimesh.load_mesh(out)
    assert actual.is_volume and actual.body_count==len(spec),name
    print(name,len(spec),actual.extents)
def sample(k,b):
    cq.exporters.export(printable(k,b),'exports/jig-'+k+'.stl',tolerance=.04,angularTolerance=.15)
    return 'jig-'+k
plate('navy',[('hopper',4,4),('keybed',7,66),('backstop',7,103),
              ('foot',15,116,1),('foot',15,144,1),('pin',8,172)])
plate('teal',[('leg-left',4,23),('leg-right',91.5,23)])
plate('ivory',[('tray',8,5),('lid',7,127)])
plate('keys',[('key',12+53*(i%3),36+37*(i//3)) for i in range(7)])
plate('doors',[('door',9+23.5*i,52) for i in range(7)])
# Copy the central lane, keeping 3.5 mm-wide bearing surfaces over its side walls.
clip=block(0,-72,-90,27,160,140)
h=bank.intersect(clip).union(bank.intersect(block(0,-5,6.5,34,48,36)))
wall=right.intersect(block(82,-48,-66,20,110,72.5))
plate('test',[(sample('leg-right',wall),7,5),(sample('leg-left',wall.mirror('YZ')),87,5),
    (sample('hopper',h),5,119,1),('door',69,119,1),('key',69,144),
    (sample('keybed',beam.intersect(clip)),121,144,1),
    (sample('backstop',parts['backstop'][0].intersect(clip)),5,160),
    (sample('pin',pin.intersect(block(0,40,-1,26,20,16))),35,160)])
