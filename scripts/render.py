import vtk
r=vtk.vtkRenderer()
r.SetBackground(.91,.935,.95)
win=vtk.vtkRenderWindow()
win.SetOffScreenRendering(1)
win.AddRenderer(r)
win.SetSize(1560,960)
def put(name,xyz,col,rot=(0,0,0)):
    src=vtk.vtkSTLReader();src.SetFileName('exports/'+name+'.stl');src.Update()
    m=vtk.vtkPolyDataMapper();m.SetInputData(src.GetOutput())
    a=vtk.vtkActor();a.SetMapper(m);a.SetPosition(*xyz);a.SetOrientation(*rot)
    a.GetProperty().SetColor(*[int(col[i:i+2],16)/255 for i in (0,2,4)])
    a.GetProperty().SetAmbient(.28);a.GetProperty().SetDiffuse(.77)
    r.AddActor(a)
put('guide',(0,0,0),'254157')
put('hopper',(0,0,6.5),'24AE9C')
put('lid',(0,0,45.5),'FFF5D9',(180,0,0))
put('tray',(0,0,-30),'FFF5D9')
for sign,side in [(-1,'left'),(1,'right')]:put('leg-'+side,(86*sign,0,0),'254157',(0,-90*sign,0))
for i in range(7):put('button',(-69+i*23,42 if i==2 else 0,3),'FFA528')
cam=r.GetActiveCamera();cam.SetPosition(105,-290,215);cam.SetFocalPoint(0,1,0);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(84)
from PIL import Image,ImageDraw,ImageFont
import os, numpy as np, math,trimesh
from vtk.util.numpy_support import vtk_to_numpy
def font(size):
    for f in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf','DejaVuSans-Bold.ttf'):
        try:return ImageFont.truetype(f,size)
        except OSError:pass
    return ImageFont.load_default(size=size)
def capture_frame():
    cam.Modified();r.ResetCameraClippingRange();win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.Update()
    w,h=win.GetSize()
    return Image.fromarray(vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(h,w,3)[::-1])
def title(im,num,msg):
    draw=ImageDraw.Draw(im)
    draw.rectangle((0,0,im.width,54),fill='#183649')
    draw.text((23,15),num,font=font(20),fill='#6CE4CF')
    draw.text((145,15),msg,font=font(20),fill='white')
def ease(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def gif(frames,name):
    frames[0].save('renders/'+name+'.gif',save_all=True,append_images=frames[1:],duration=[90]*(len(frames)-1)+[1900],loop=0,disposal=2,optimize=True)
actors=list(r.GetActors())
capture_frame().save('renders/DoseClick.png')
win.SetSize(920,620)
cam.SetPosition(110,-300,185);cam.SetFocalPoint(0,0,19);cam.SetParallelScale(114)
frames=[]
for j in range(64):
    for i,a in enumerate(actors):
        if i>=6:
            a.SetVisibility(j>=8)
            a.SetPosition(-69+(i-6)*23,0,3+43*(1-ease((j-8)/10)))
        if i in [1,2]:
            start=21 if i==1 else 48
            a.SetVisibility(j>=start)
            a.SetPosition(0,0,(6.5 if i==1 else 45.5)+27*(1-ease((j-start)/10)))
        if i==3:
            a.SetVisibility(j>=34);a.SetPosition(0,-62*(1-ease((j-34)/9)),-30+1.2*(1-ease((j-43)/2)))
        if i in [4,5]:a.SetPosition((-86 if i==4 else 86),0,-22*(1-ease(j/6)))
    step=sum(j>=s for s in [8,21,34,48])
    im=capture_frame()
    title(im,'0%d / 05'%(step+1),['Align both legs beneath the guide','Lower seven sliders between the ribs','Seat the hopper on the ribs','Slide onto both rails, then lower','Fit the lid with MON on the left'][step])
    frames.append(im)
    if j in [6,18,31,45,58]:frames.extend([im]*5)
gif(frames,'assembly')
# Draw the centerline cross section of a single mechanism from the print meshes.
def section(name):
    mesh=trimesh.load_mesh('exports/'+name+'.stl')
    if name=='lid':mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi,[1,0,0]))
    paths=mesh.section(plane_origin=[.07,0,0],plane_normal=[1,0,0])
    return [p[:,1:] for p in paths.discrete]
shapes={k:section(k) for k in ['guide','button','hopper','lid','tray']}
frames=[]
for j in range(64):
    im=Image.new('RGB',(920,560),'#E8EFF2')
    d=ImageDraw.Draw(im)
    push=42*ease((j-7)/20)
    lift=1.2*ease((j-33)/5)
    pull=60*ease((j-38)/18)
    def pt(y,z):return (530+4.0*y,290-4.0*z)
    def part(key,y,z,c):
        for poly in shapes[key]:d.polygon([pt(a+y,b+z) for a,b in poly],fill=c,outline='#254157',width=2)
    part('guide',0,0,'#254157')
    part('hopper',0,6.5,'#24AE9C')
    part('lid',0,45.5,'#FFF5D9')
    part('button',push,3,'#FFA528')
    part('tray',-pull,-30+lift,'#FFF5D9')
    # Illustrative time-scaled fall; transport with the moving tray is idealized.
    x,y=pt(19-pull,10-(33-lift)*min(1,max(0,(push-25)/9))**2)
    d.ellipse((x-16,y-16,x+16,y+16),fill='#D6445C',outline='#962A42',width=2)
    step=sum(j>=s for s in [8,20,34])
    title(im,'0%d / 04'%(step+1),['Closed floor supports the test bead','Push the gold slider toward the back','The opening lets the bead drop','Lift slightly, then pull the tray clear'][step])
    d.text((20,515),'SIDE SECTION     /     FRONT AT LEFT     /     ILLUSTRATIVE MOTION',font=font(16),fill='#254157')
    frames.append(im)
    if j==27:im.save('renders/section.png')
gif(frames,'operation')
# Top views are generated from the plate meshes at the same scale.
im=Image.new('RGB',(1320,420),'#E8EFF2')
d=ImageDraw.Draw(im)
for i,(c,label,color) in enumerate([('navy','Guide + 2 legs','#254157'),('teal','Hopper','#24AE9C'),('gold','7 sliders','#FFA528'),('ivory','Lid + tray','#FFF5D9')]):
    x=i*330+12
    d.rounded_rectangle((x,14,x+306,320),radius=12,fill='white')
    d.text((x+9,333),f'0{i+1}   {c.upper()}',fill='#254157',font=font(22))
    d.text((x+9,369),label,fill='#254157',font=font(19))
    mesh=trimesh.load_mesh(f'exports/plate-{c}.stl')
    for tri in mesh.triangles[mesh.face_normals[:,2]>.01]:
        d.polygon([(x+1.7*a,320-1.7*b) for a,b,_ in tri],fill=color)
im.save('renders/plates.png')
# Longitudinal section through the right runner and the matching groove.
def runner_section(key):
    m=trimesh.load_mesh('exports/'+key+'.stl')
    if key=='leg-right':
        m.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[0,1,0]))
        m.apply_translation([86,0,0])
    else:m.apply_translation([0,0,-30])
    return [path[:,1:] for path in m.section(plane_origin=[79.85,0,0],plane_normal=[1,0,0]).discrete]
runner=runner_section('leg-right')
groove=runner_section('tray')
frames=[]
for j in range(99):
    im=Image.new('RGB',(920,430),'#E8EFF2')
    d=ImageDraw.Draw(im)
    lift=1.2*(ease((j-8)/10)-ease((j-82)/9))
    pull=60*(ease((j-20)/25)-ease((j-55)/25))
    for loops,delta,hue in [(runner,(0,0),'#254157'),(groove,(-pull,lift),'#FFF5D9')]:
        for poly in loops:
            d.polygon([(395+8.6*(y+delta[0]),228-12*(z+23+delta[1])) for y,z in poly],fill=hue,outline='#254157',width=2)
    d.rectangle((0,375,920,430),fill='#E8EFF2')
    step=sum(j>=s for s in (8,20,45,55,82))
    title(im,'0%d / 06'%(step+1),['Seated against the rear stop','Lift 1.2 mm to clear the detent','Support the drawer and pull straight out','Drawer clear of the rail','Slide back until both stops meet','Lower into the detents'][step])
    d.text((19,390),'RIGHT RAIL    /    FRONT AT LEFT    /    VERTICAL MOTION ENLARGED',font=font(16),fill='#254157')
    frames.append(im)
    if j==0:im.save('renders/rail.png')
gif(frames,'drawer')
