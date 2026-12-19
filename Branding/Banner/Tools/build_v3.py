from pathlib import Path
from PIL import Image,ImageEnhance,ImageOps
import subprocess,json,zipfile
R=Path(__file__).resolve().parents[1];A=R/'Assets';C=R/'Assets/Characters';CLI=r'C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe'
(R/'Tools'/'Logs').mkdir(parents=True,exist_ok=True)
def run(args,label):
 r=subprocess.run([CLI]+args,capture_output=True,text=True);(R/'Tools'/'Logs'/(label+'.log')).write_text(r.stdout+'\n'+r.stderr)
 if r.returncode:raise RuntimeError(r.stderr[-1000:])
outlines={
'art':[(44,281),(49,256),(63,224),(84,201),(102,185),(133,177),(143,169),(157,163),(163,155),(155,135),(148,113),(147,89),(150,68),(158,47),(173,31),(185,23),(199,23),(208,14),(222,8),(238,15),(250,27),(248,39),(241,52),(231,59),(230,80),(234,107),(232,132),(222,151),(218,158),(237,161),(261,171),(284,176),(287,203),(287,281)],
'sadako':[(60,337),(66,298),(70,257),(72,217),(73,190),(68,173),(64,165),(66,144),(73,115),(80,77),(84,51),(87,28),(95,14),(106,9),(121,9),(132,18),(140,38),(148,64),(153,93),(169,111),(176,136),(182,156),(182,162),(166,168),(160,193),(157,212),(164,245),(173,277),(187,333)],
'regan':[(21,283),(22,274),(41,264),(69,255),(80,232),(76,208),(73,181),(76,148),(79,122),(82,92),(91,58),(107,28),(129,8),(151,1),(174,3),(199,12),(219,29),(237,54),(250,84),(258,116),(268,151),(274,185),(281,219),(293,254),(321,264),(338,278),(340,283)],
'candyman':[(0,304),(0,200),(28,183),(62,165),(89,147),(101,138),(103,125),(98,105),(94,85),(94,61),(98,35),(113,16),(129,5),(155,3),(180,9),(191,25),(197,47),(202,67),(203,84),(194,102),(194,112),(209,116),(237,124),(258,130),(286,139),(312,156),(328,176),(328,304)],
'jason':[(78,396),(78,366),(91,335),(95,299),(99,261),(97,230),(93,210),(87,190),(83,186),(76,199),(67,197),(62,189),(57,196),(49,193),(55,175),(63,156),(72,131),(79,112),(94,96),(107,87),(116,82),(119,76),(119,63),(122,48),(128,41),(138,40),(145,48),(147,58),(149,68),(146,78),(150,82),(162,86),(176,101),(185,123),(191,147),(201,169),(209,180),(211,191),(203,204),(197,203),(190,190),(188,179),(181,166),(178,199),(171,224),(173,248),(171,275),(179,307),(187,344),(191,370),(191,392),(174,396),(157,391),(147,372),(141,348),(132,318),(128,288),(119,314),(114,340),(112,368),(109,383),(109,396)]}
for n,pts in outlines.items():
 run(['run',str(A/(n+'.jpg')),'--cmd','layer.new.layerFromBackground','--params',json.dumps({'ifPresent':True,'name':n}),'--cmd','select.lasso','--params',json.dumps({'points':pts,'polygonal':True,'feather':.6}),'--cmd','layer.layerMask.revealSelection','--cmd','select.deselect','--out',str(C/(n+'.png'))],n+'-v3-cutout')
 im=Image.open(C/(n+'.png')).convert('RGBA');im.crop(im.getbbox()).save(C/(n+'.png'))
# Norman's portrait is traced at preview coordinates, scaled to the original photograph.
im=Image.open(A/'norman.jpg');sx=im.width/310;sy=im.height/650
pts=[(1,650),(5,546),(8,488),(15,433),(23,397),(25,364),(36,313),(42,270),(47,225),(51,206),(60,192),(80,184),(115,174),(119,158),(117,149),(109,137),(103,118),(100,95),(96,70),(99,50),(112,31),(134,18),(160,9),(178,12),(192,20),(199,39),(202,61),(202,83),(198,109),(189,135),(191,144),(208,158),(235,167),(267,177),(283,191),(289,210),(295,257),(294,305),(291,351),(282,394),(277,428),(265,470),(253,510),(237,552),(227,581),(208,625),(206,650)]
pts=[[round(x*sx),round(y*sy)] for x,y in pts]
run(['run',str(A/'norman.jpg'),'--cmd','layer.new.layerFromBackground','--params','{"ifPresent":true}','--cmd','select.lasso','--params',json.dumps({'points':pts,'polygonal':True,'feather':1}),'--cmd','layer.layerMask.revealSelection','--cmd','select.deselect','--out',str(C/'norman.png')],'norman-v3-cutout')
im=Image.open(C/'norman.png').convert('RGBA');im.crop(im.getbbox()).save(C/'norman.png')
im=Image.open(A/'ghostface.png').convert('RGBA');im.crop(im.getbbox()).save(C/'ghostface.png')
print('15 character PNGs ready.',flush=True)
W,H=2048,1152
cmd=['run','--new',json.dumps({'width':W,'height':H,'background':'#090a0f','name':'PRF MOVIE - 15 Character Lineup'})]
def engine(k,p):cmd.extend(['--cmd',k,'--params',json.dumps(p)])
def place(p,n,center=[1024,576]):
 engine('file.placeEmbedded',{'path':str(p),'center':center,'fit':False,'smartObject':False});engine('layer.setProps',{'name':n})
place(A/'v2-background.png','Crimson atmosphere')
# Crop to busts for a dense cinematic line-up. Every image extends past the bottom edge.
names=['norman','sadako','leatherface','candyman','pinhead','freddy','ghostface','hannibal','pennywise','jason','myers','art','chucky','regan','billy']
# Bounds are relative to the tight transparent PNGs.
crops={
 'norman':(.13,0,.95,.45), 'sadako':(.02,0,.98,.65),
 'leatherface':(.1,0,.98,.68),'candyman':(.12,0,.92,.94),
 'pinhead':(.05,0,.95,.52),'freddy':(.07,0,.95,.87),
 'ghostface':(0,0,1,.47),'hannibal':(.21,0,.81,1),
 'pennywise':(.12,0,.92,1),'jason':(.1,0,.95,.45),
 'myers':(.22,0,.91,.52),'art':(.15,0,.99,1),
 'chucky':(.03,0,.93,.92),'regan':(.12,0,.86,1),'billy':(.08,0,.95,1)}
heights=[370,390,385,375,350,335,420,255,235,410,395,365,310,305,225]
# The center figures are drawn last to keep all faces distinct where shoulders overlap.
stack=[0,14,1,13,2,12,3,11,4,10,5,9,6,8,7]
for i in stack:
 n=names[i];im=Image.open(C/(n+'.png')).convert('RGBA');x0,y0,x1,y1=crops[n]
 im=im.crop((round(x0*im.width),round(y0*im.height),round(x1*im.width),round(y1*im.height)))
 ht=heights[i];ww=round(im.width*ht/im.height);im=im.resize((ww,ht),Image.Resampling.LANCZOS)
 # Keep the silhouette's natural side contours so no hard vertical photo edge appears.
 alpha=im.getchannel('A');rgb=ImageEnhance.Color(im.convert('RGB')).enhance(.42);rgb=ImageEnhance.Contrast(rgb).enhance(1.07);rgb.putalpha(alpha)
 center=42+i*(1964/14);x=round(center-ww/2);y=H-ht+18
 # No local bottom fade: each bust meets the actual canvas edge.
 p=A/(n+'-v3-layer.png');layer=Image.new('RGBA',(W,H));layer.paste(rgb,(x,y));layer.save(p);place(p,n+' / bottom-aligned PNG')
def rect(n,b,c):engine('shape.create',{'kind':'rect','rect':b,'fill':c,'name':n})
def text(t,y,sz,c,font='Inter',tracking=0):engine('type.create',{'x':1024,'y':y,'text':t,'font':font,'size':sz,'color':c,'align':'center','tracking':tracking,'name':t})
rect('Top title marker',[992,399,64,4],'#e33242')
text('WELCOME TO THE DARK SIDE',442,15,'#c4a4a8',tracking=230)
text('PRF MOVIE',560,144,'#f5efe7','Impact',25)
text('HORROR   /   THRILLER   /   PSYCHO',608,17,'#ceacb1',tracking=140)
rect('Subtitle rule',[951,644,146,2],'#d52c3e')
engine('file.saveACopy',{'path':str(R/'Archive/Exports/PRF-Movie-Banner-v3-2048x1152.png')});cmd.extend(['--out',str(R/'Archive/Projects/PRF-Movie-Banner-v3.pcraft')]);run(cmd,'build-v3')
with zipfile.ZipFile(R/'Archive/Packages/PRF-Movie-15-Character-PNGs.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in names:z.write(C/(n+'.png'),n+'.png')
print('v3 saved: 15 characters, all aligned to the canvas bottom.',flush=True)
