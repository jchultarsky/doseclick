"""Render the CAD geometry and illustrative, slowed-down key movement."""
from build import *
from mechanics import STOP,bend
import vtk
from PIL import Image,ImageDraw,ImageFont
from vtk.util.numpy_support import vtk_to_numpy
def font(size):
    for f in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf','DejaVuSans-Bold.ttf'):
        try:return ImageFont.truetype(f,size)
        except OSError:pass
    return ImageFont.load_default(size=size)
def title(im,num,msg):
    draw=ImageDraw.Draw(im)
    draw.rectangle((0,0,im.width,54),fill='#183649')
    draw.text((23,15),num,font=font(20),fill='#6CE4CF')
    draw.text((145,15),msg,font=font(20),fill='white')
def ease(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)
def gif(frames,name):
    frames[0].save('renders/'+name+'.gif',save_all=True,append_images=frames[1:],duration=[95]*(len(frames)-1)+[1700],loop=0,disposal=2,optimize=True)
r=vtk.vtkRenderer()
r.SetBackground(.91,.935,.95)
win=vtk.vtkRenderWindow()
win.SetOffScreenRendering(1)
win.AddRenderer(r)
win.SetSize(1560,1080)
actors={}
for name,obj,c in items:
    if name=='hopper':c=blue
    points,triangles=obj.val().tessellate(.055,.16)
    v=vtk.vtkPoints()
    for p in points:v.InsertNextPoint(*p.toTuple())
    polys=vtk.vtkCellArray()
    for t in triangles:polys.InsertNextCell(3,t)
    model=vtk.vtkPolyData(); model.SetPoints(v); model.SetPolys(polys)
    m=vtk.vtkPolyDataMapper();m.SetInputData(model)
    a=vtk.vtkActor();a.SetMapper(m)
    a.GetProperty().SetColor(*[int(c[i:i+2],16)/255 for i in (0,2,4)])
    a.GetProperty().SetAmbient(.3);a.GetProperty().SetDiffuse(.73)
    r.AddActor(a);actors[name]=a
    if name.startswith('door'):a.SetOrigin(0,48,4)
cam=r.GetActiveCamera();cam.SetPosition(142,-370,179);cam.SetFocalPoint(0,1,-19);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(108)
def capture():
    cam.Modified();r.ResetCameraClippingRange();win.Render()
    cap=vtk.vtkWindowToImageFilter();cap.SetInput(win);cap.Update()
    w,h=win.GetSize()
    return Image.fromarray(vtk_to_numpy(cap.GetOutput().GetPointData().GetScalars()).reshape(h,w,3)[::-1])
capture().save('renders/DoseClick.png')
win.SetSize(960,700);cam.SetPosition(160,-390,226);cam.SetParallelScale(154);cam.SetFocalPoint(0,0,0)
labels=['Seat the walls on the two wide feet','Seat both beams on their ledges','Fit the seven spring keys','Fit the doors and thread the pin off the frame','Lower the hopper with doors hanging open','Slide the drawer onto the rails','Fit the lid and reset the doors one by one']
frames=[]
for j in range(84):
    phase=j//12;t=ease((j%12)/10)
    for n,a in actors.items():
        stage=0 if n.startswith(('foot','leg')) else 1 if n in ['keybed','backstop'] else 2 if n.startswith('key') else 3 if n.startswith('door') or n in ['hopper','pin'] else 5 if n=='tray' else 6
        a.SetVisibility(phase>=stage)
        dz=0;dy=0;dx=0
        if stage==0 and n.startswith('leg') and phase==0:dx=(1 if n=='leg-right' else -1)*30*(1-t)
        if phase==stage and stage in (1,2,6):dz=25*(1-t)
        if stage==3:
            dz=66 if phase==3 else 66*(1-t) if phase==4 else 0
            if n=='pin' and phase==3:dx=-82*(1-t)
            if n.startswith('door'):a.SetOrientation(89,0,0)
        if n=='tray' and phase==5:dy=-73*(1-t);dz=1.2*(1-ease((j%12-9)/2))
        a.SetPosition(dx,dy,dz)
    im=capture();title(im,'0%d / 07'%(phase+1),labels[phase]);frames.append(im)
    if j%12==11:frames.extend([im]*6)
gif(frames,'assembly')
for n,a in actors.items():
    if n.startswith('door'):a.SetOrientation(0,0,0)
cam.SetParallelScale(137);cam.SetFocalPoint(0,-20,-6)
frames=[]
for j in range(66):
    lift=1.2*(ease((j-4)/6)-ease((j-54)/7))
    pull=115*(ease((j-11)/16)-ease((j-36)/17))
    actors['tray'].SetPosition(0,-pull,lift)
    im=capture()
    title(im,'DRAWER','Lift 1.2 mm to clear the detents' if j<11 else 'Support the tray as it clears the rails' if j<36 else 'Slide back to the stops and lower')
    frames.append(im)
gif(frames,'drawer')
# Sample the mid-plane of the actual solids. Omit the off-center guide posts.
def cut(shape):
    v,t=shape.val().tessellate(.035,.12)
    mesh=trimesh.Trimesh([x.toTuple() for x in v],t)
    return [a[:,1:] for a in mesh.section(plane_origin=[.07,0,0],plane_normal=[1,0,0]).discrete]
paths={k:cut(parts[k][0]) for k in ['hopper','door','key','lid','keybed','backstop','pin','tray']}
def side(j):
    im=Image.new('RGB',(960,800),'#E8EFF2');d=ImageDraw.Draw(im)
    phi=STOP*(ease((j-6)/10)-ease((j-34)/9)+ease((j-51)/9)-ease((j-82)/9))
    ang=math.radians(89)*(min(1,max(0,(j-14)/16))**1.45-ease((j-62)/17))
    def xy(y,z):return (460+5.4*y,370-5.4*z)
    for name,loops in paths.items():
        for line in sorted(loops,key=lambda a:-np.ptp(a[:,0])):
            pts=[]
            if name=='key':
                line=np.concatenate([np.linspace(a,b,1+int(np.linalg.norm(a-b)),endpoint=False) for a,b in zip(line,line[1:])])
            for y,z in line:
                if name=='door':y,z=48+(y-48)*math.cos(ang)-(z-4)*math.sin(ang),4+(y-48)*math.sin(ang)+(z-4)*math.cos(ang)
                if name=='key' and (z>=-1.01 or (-20<y<-13 and z>-34)):y,z=bend(y,z,phi)
                if name=='keybed':z+=1
                pts.append(xy(y,z))
            d.polygon(pts,fill='#'+(blue if name=='hopper' else parts[name][1]),outline='#233E50',width=2)
    if 6<=j<=15 or 51<=j<=81:
        x=298
        d.polygon([(x-6,155),(x+6,155),(x+6,200),(x+15,200),(x,218),(x-15,200),(x-6,200)],fill='#D6445C')
    if 62<=j<=81:
        d.polygon([(782,155),(794,155),(794,200),(803,200),(788,218),(773,200),(782,200)],fill='#D6445C')
    if j<51:
        progress=min(1,max(0,(j-14)/16))
        x,y=xy(19-17*progress**1.4,10-79*progress**2)
        d.ellipse((x-21,y-21,x+21,y+21),fill='#D6445C')
    i=sum(j>=k for k in (6,14,30,51,62,82))
    title(im,'0%d / 07'%(i+1),['Latched floor supports the test bead','Press the key down','Gravity swings the floor open','Release the key and check the drawer','Reset empty only. Hold the key down','Press the rear lever down to close','Release the key before letting go of the lever'][i])
    d.text((24,66),'SIDE SECTION    /    FRONT AT LEFT    /    SLOWED ILLUSTRATION',font=font(16),fill='#254157')
    return im
frames=[side(j) for j in range(96)]
gif(frames,'operation')
frames[36].save('renders/section.png')
im=Image.new('RGB',(1500,400),'#E8EFF2');d=ImageDraw.Draw(im)
for i,(k,c,label) in enumerate([('navy',blue,'Frame'),('teal',mint,'Side walls'),('ivory','E0CA95','Lid + tray'),('keys',gold,'Press keys'),('doors',gold,'Hinged floors')]):
    x=300*i+10
    d.rounded_rectangle((x,10,x+280,290),radius=12,fill='white')
    d.text((x+10,310),str(i+1)+'   '+label,font=font(23),fill='#254157')
    mesh=trimesh.load_mesh(f'exports/plate-{k}.stl')
    for tri in mesh.triangles[mesh.face_normals[:,2]>.01]:
        d.polygon([(x+1.55*a,290-1.55*b) for a,b,_ in tri],fill='#'+c)
im.save('renders/plates.png')
