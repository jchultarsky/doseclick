"""PrusaSlicer plate files with per-object settings. No machine commands."""
from pathlib import Path
import subprocess,os,zipfile,tempfile
import xml.etree.ElementTree as ET
def make(name,walls,infill):
    source=Path('exports')/f'plate-{name}.stl'
    out=Path('print')/f'{name}.3mf'
    out.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        raw=Path(temp)/'raw.3mf'
        subprocess.run([os.environ.get('PRUSA_SLICER','prusa-slicer'),'--center','90,90','--export-3mf','--output',str(raw),str(source)],check=True)
        with zipfile.ZipFile(raw) as z,zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as dest:
            for member in z.namelist():
                data=z.read(member)
                if member=='Metadata/Slic3r_PE_model.config':
                    tree=ET.fromstring(data)
                    obj=tree.find('object')
                    for k,v in dict(perimeters=walls,fill_density=f'{infill}%',top_solid_layers=3,bottom_solid_layers=3,fill_pattern='grid').items():
                        obj.insert(1,ET.Element('metadata',type='object',key=k,value=str(v)))
                    data=ET.tostring(tree,encoding='utf-8',xml_declaration=True)
                assert b'/Users/' not in data
                dest.writestr(member,data)
for k in ['navy','ivory']:make(k,2,8)
for k in ['teal','keys','doors','test']:make(k,3,10)
