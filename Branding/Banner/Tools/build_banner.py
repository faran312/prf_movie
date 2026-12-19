from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFilter
from pathlib import Path
import random, math, subprocess, json
R=Path(__file__).resolve().parents[1]; A=R/'Assets'; W,H=2048,1152
(R/'Tools'/'Logs').mkdir(parents=True,exist_ok=True)
random.seed(32)
# Prepare film portrait fragments; the layered document and typography are assembled in PhotoCraft.
specs=[('freddy',(0,220,540,920),None),('hannibal',(370,280,820,890),None),('pennywise',(1240,225,1710,930),'bottom'),('myers',(1580,210,2110,930),'head')]
for name,box,crop in specs:
    im=Image.open(A/(name+'.jpg')).convert('RGB')
    if crop=='bottom': im=im.crop((0,im.height//2,im.width,im.height))
    if crop=='head': im=im.crop((30,0,im.width,im.height*.63))
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0
    im=ImageOps.fit(im,(w,h),centering=(.5,.34))
    im=ImageEnhance.Contrast(im).enhance(1.16)
    im=ImageEnhance.Color(im).enhance(.24)
    # Film-like cool shadows and crimson edges.
    pix=im.load(); mask=Image.new('L',(w,h)); mp=mask.load()
    for y in range(h):
      for x in range(w):
        r,g,b=pix[x,y]; rim=(abs(x/w-.5)*2)**4
        pix[x,y]=(min(255,int(r*.9+rim*34)),int(g*.79),min(255,int(b*.86+6)))
        fade=min(1,y/95,(h-y)/145,x/50,(w-x)/65)
        # Angled inner edge for the cut-paper collage.
        if name=='hannibal': fade*=max(0,min(1,(w-x-(y/h)*45)/100))
        if name=='pennywise': fade*=max(0,min(1,(x-(1-y/h)*45)/100))
        mp[x,y]=max(0,int(255*fade))
    im.putalpha(mask); full=Image.new('RGBA',(W,H));full.paste(im,(x0,y0));full.save(A/(name+'-panel.png'))
# Atmospheric background and grain are prepared as a separate layer.
bg=Image.new('RGB',(W,H)); p=bg.load()
for y in range(H):
 for x in range(W):
    glow=math.exp(-(((x-1024)/850)**2+((y-590)/400)**2)*2)
    red=math.exp(-(((x-1100)/950)**2+((y-760)/190)**2)*2)
    n=random.gauss(0,1.7)
    p[x,y]=(max(0,int(8+19*glow+24*red+n)),max(0,int(9+3*glow+n)),max(0,int(13+7*glow+n)))
bg.save(A/'atmosphere.png')
cli=r'C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe'
cmd=[cli,'run','--new',json.dumps({'width':W,'height':H,'background':'#08090d','name':'PRF MOVIE - YouTube Banner'})]
def engine(k,v):cmd.extend(['--cmd',k,'--params',json.dumps(v)])
def place(name,path):
 engine('file.placeEmbedded',{'path':str(path),'fit':False,'smartObject':False,'center':[1024,576]})
 engine('layer.setProps',{'name':name})
place('Atmosphere / charcoal and crimson',A/'atmosphere.png')
for n,_,_ in specs:place('Film fragment / '+n,A/(n+'-panel.png'))
def shape(name,rect,fill):engine('shape.create',{'kind':'rect','rect':rect,'fill':fill,'name':name})
# Transparent central shadow keeps lettering readable while retaining the collage.
shape('Central title shadow',[650,425,748,290],{'gradient':{'stops':[[0,[.025,.025,.035,0]],[.18,[.025,.025,.035,.93]],[.82,[.025,.025,.035,.93]],[1,[.025,.025,.035,0]]],'angle':0,'scale':100,'style':'linear'}})
def txt(text,y,size,color,font='Inter',tracking=0):
 engine('type.create',{'x':1024,'y':y,'text':text,'align':'center','font':font,'size':size,'color':color,'tracking':tracking,'name':text})
shape('Crimson accent / above title',[996,459,56,4],'#d32b3d')
txt('WELCOME TO THE DARK SIDE',500,14,'#d9b4b5',tracking=190)
txt('PRF MOVIE',606,124,'#f4eee5',font='Impact',tracking=20)
txt('HORROR  /  THRILLER  /  PSYCHO',650,16,'#d2b8ba',tracking=125)
shape('Title underline',[946,682,156,2],'#ba2636')
# Subtle frame fragments, resembling a cut film strip.
for x in range(20,W,64):
 for y in [185,949]:shape('Film perforation',[x,y,27,10],'#252128')
shape('Upper hairline',[0,211,W,1],'#4c2029')
shape('Lower hairline',[0,933,W,1],'#4c2029')
engine('file.saveACopy',{'path':str(R/'Archive/Exports/PRF-Movie-Banner-2048x1152.png')})
cmd.extend(['--out',str(R/'Archive/Projects/PRF-Movie-Banner.pcraft')])
(R/'Sources/photocraft-command.json').write_text(json.dumps(cmd,indent=2))
r=subprocess.run(cmd,capture_output=True,text=True)
(R/'Tools/Logs/build-log.txt').write_text(r.stdout+'\n'+r.stderr)
print(r.stdout[-1800:]);print(r.stderr);raise SystemExit(r.returncode)
