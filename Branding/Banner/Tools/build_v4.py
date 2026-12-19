from pathlib import Path
from PIL import Image,ImageEnhance
import subprocess,json
R=Path(__file__).resolve().parents[1]; A=R/'Assets'; C=R/'Assets/Characters'
(R/'Tools'/'Logs').mkdir(parents=True,exist_ok=True)
CLI=r'C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe';W,H=2048,1152
# YouTube's 1235 x 338 safe area at minimum upload resolution: x406..1641, y407..745.
cmd=['run','--new',json.dumps({'width':W,'height':H,'background':'#090a0f','name':'PRF MOVIE - YouTube Safe Area'})]
def engine(k,p):cmd.extend(['--cmd',k,'--params',json.dumps(p)])
def place(p,n):
 engine('file.placeEmbedded',{'path':str(p),'fit':False,'smartObject':False,'center':[1024,576]});engine('layer.setProps',{'name':n})
# Move the crimson atmosphere behind the active center strip.
bg=Image.open(A/'v2-background.png').convert('RGB');bg=bg.resize((2048,760),Image.Resampling.LANCZOS)
full=Image.new('RGB',(W,H),'#090a0f');full.paste(bg,(0,-10));full.save(A/'v4-atmosphere.png');place(A/'v4-atmosphere.png','Crimson atmosphere')
names=['norman','sadako','leatherface','candyman','pinhead','freddy','ghostface','hannibal','pennywise','jason','myers','art','chucky','regan','billy']
crops={'norman':(.13,0,.95,.45),'sadako':(.02,0,.98,.65),'leatherface':(.1,0,.98,.68),'candyman':(.12,0,.92,.94),'pinhead':(.05,0,.95,.52),'freddy':(.07,0,.95,.87),'ghostface':(0,0,1,.47),'hannibal':(.21,0,.81,1),'pennywise':(.12,0,.92,1),'jason':(.1,0,.95,.45),'myers':(.22,0,.91,.52),'art':(.15,0,.99,1),'chucky':(.03,0,.93,.92),'regan':(.12,0,.86,1),'billy':(.08,0,.95,1)}
heights=[185,195,193,188,175,168,210,140,130,205,198,183,155,153,125]
stack=[0,14,1,13,2,12,3,11,4,10,5,9,6,8,7]
for i in stack:
 n=names[i];im=Image.open(C/(n+'.png')).convert('RGBA');x0,y0,x1,y1=crops[n]
 im=im.crop((round(x0*im.width),round(y0*im.height),round(x1*im.width),round(y1*im.height)))
 ht=heights[i];ww=round(im.width*ht/im.height);im=im.resize((ww,ht),Image.Resampling.LANCZOS)
 alpha=im.getchannel('A');rgb=ImageEnhance.Color(im.convert('RGB')).enhance(.42);rgb=ImageEnhance.Contrast(rgb).enhance(1.07);rgb.putalpha(alpha)
 center=458+i*(1132/14); x=round(center-ww/2);y=745-ht+9
 panel=Image.new('RGBA',(W,H));panel.paste(rgb,(x,y))
 # The portrait busts are clipped to the bottom of the visible YouTube strip.
 panel.paste((0,0,0,0),(0,745,W,H));p=A/(n+'-v4-layer.png');panel.save(p);place(p,n+' / center-safe PNG')
def rect(n,b,c):engine('shape.create',{'kind':'rect','rect':b,'fill':c,'name':n})
def text(t,y,sz,c,font='Inter',tracking=0):engine('type.create',{'x':1024,'y':y,'text':t,'font':font,'size':sz,'color':c,'align':'center','tracking':tracking,'name':t})
rect('Crimson title marker',[1004,416,40,2],'#df3042')
text('WELCOME TO THE DARK SIDE',439,10,'#c4a4a8',tracking=200)
text('PRF MOVIE',504,76,'#f5efe7','Impact',25)
text('HORROR   /   THRILLER   /   PSYCHO',529,10,'#ceacb1',tracking=130)
engine('file.saveACopy',{'path':str(R/'Final/PRF-MOVIE-Banner-2048x1152.png')})
cmd.extend(['--out',str(R/'Projects/PRF-Movie-Banner-v4.pcraft')])
r=subprocess.run([CLI]+cmd,capture_output=True,text=True);(R/'Tools/Logs/build-v4.log').write_text(r.stdout+'\n'+r.stderr)
if r.returncode:raise RuntimeError(r.stderr)
im=Image.open(R/'Final/PRF-MOVIE-Banner-2048x1152.png')
im.crop((0,407,2048,745)).save(R/'Previews/PRF-Movie-v4-Desktop-Preview.png')
im.crop((406,407,1641,745)).save(R/'Previews/PRF-Movie-v4-Mobile-Preview.png')
print('YouTube banner v4, PhotoCraft project, desktop and mobile crop previews saved.')
