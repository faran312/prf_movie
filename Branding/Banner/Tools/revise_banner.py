from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageChops
from pathlib import Path
import subprocess,json,math,random,zipfile
R=Path(__file__).resolve().parents[1];A=R/'Assets';C=R/'Assets/Characters';C.mkdir(exist_ok=True)
(R/'Tools'/'Logs').mkdir(parents=True,exist_ok=True)
CLI=r'C:\Program Files\ArtCraft\PhotoCraft\photocraft-cli.exe'
# Silhouettes traced against the original film portraits. Selection and alpha masks are made in PhotoCraft.
outlines={
'freddy':[(20,364),(24,318),(29,279),(39,253),(60,243),(98,232),(93,220),(73,199),(61,174),(51,161),(32,162),(8,151),(6,144),(25,130),(43,120),(49,90),(51,67),(43,44),(50,34),(70,24),(94,20),(117,22),(136,27),(151,39),(160,52),(168,65),(190,68),(208,79),(215,92),(220,97),(217,110),(204,128),(199,150),(195,168),(207,185),(227,200),(274,219),(274,364)],
'hannibal':[(0,258),(0,244),(27,230),(69,215),(85,201),(105,184),(119,173),(110,154),(103,130),(99,109),(96,90),(95,71),(102,48),(113,29),(137,10),(158,0),(239,0),(257,14),(270,35),(279,55),(283,80),(278,109),(267,139),(258,168),(249,190),(272,204),(306,222),(339,233),(367,250),(370,258)],
'myers':[(87,375),(101,302),(106,239),(110,210),(94,186),(77,185),(58,181),(48,171),(43,152),(40,136),(39,115),(48,111),(50,100),(54,91),(64,89),(74,96),(75,106),(70,116),(68,127),(76,151),(89,142),(104,134),(128,123),(131,117),(125,105),(124,88),(119,77),(123,66),(132,59),(140,56),(153,61),(161,67),(167,80),(171,98),(169,112),(180,120),(202,128),(213,140),(223,167),(231,203),(242,237),(250,272),(251,291),(244,294),(243,315),(231,333),(220,335),(216,326),(225,307),(225,290),(219,287),(211,267),(205,241),(198,230),(205,292),(211,375)],
'pennywise':[(8,337),(24,319),(47,308),(73,303),(89,294),(93,280),(90,268),(87,255),(83,244),(82,229),(89,215),(100,206),(111,199),(127,188),(141,179),(153,176),(165,183),(175,194),(198,203),(222,215),(237,229),(242,242),(237,259),(222,277),(219,292),(232,301),(256,310),(275,324),(286,337)],
'chucky':[(0,359),(0,182),(14,166),(37,153),(45,144),(25,140),(18,128),(20,108),(28,83),(37,56),(52,23),(65,0),(256,0),(269,15),(277,41),(278,92),(274,112),(252,131),(237,157),(217,187),(220,208),(220,254),(235,275),(238,317),(241,339),(238,359)],
'pinhead':[(58,218),(63,175),(69,141),(76,108),(80,94),(94,81),(106,74),(106,65),(102,58),(100,45),(102,31),(109,22),(119,20),(130,23),(140,31),(145,43),(141,56),(134,65),(135,75),(150,82),(163,96),(171,121),(181,153),(185,181),(185,211),(174,216),(170,191),(164,157),(164,141),(158,173),(173,248),(64,248)],
'billy':[(40,257),(31,231),(29,208),(32,173),(35,147),(46,115),(59,84),(78,62),(99,42),(123,24),(152,6),(174,0),(236,0),(266,14),(291,32),(309,56),(328,78),(346,110),(350,147),(344,181),(335,211),(338,237),(344,257)],
'leatherface':[(39,353),(46,314),(49,274),(55,236),(58,205),(72,186),(92,175),(111,167),(116,155),(113,143),(110,127),(108,112),(109,92),(116,76),(128,65),(143,57),(155,58),(168,63),(180,71),(185,85),(181,99),(177,111),(177,131),(169,151),(164,157),(176,165),(195,176),(212,185),(235,204),(253,225),(282,250),(282,353)]}
def run(args,label):
 r=subprocess.run([CLI]+args,capture_output=True,text=True)
 (R/'Tools'/'Logs'/(label+'.log')).write_text(r.stdout+'\n'+r.stderr)
 if r.returncode: raise RuntimeError(label+': '+r.stderr[-1000:])
for n,points in outlines.items():
 run(['run',str(A/(n+'.jpg')),'--cmd','layer.new.layerFromBackground','--params',json.dumps({'name':n,'ifPresent':True}),
      '--cmd','select.lasso','--params',json.dumps({'points':points,'polygonal':True,'feather':.65}),
      '--cmd','layer.layerMask.revealSelection','--cmd','select.deselect','--out',str(C/(n+'.png'))],n+'-cutout')
 # Tight PNG canvas retains the native PhotoCraft alpha mask.
 im=Image.open(C/(n+'.png')).convert('RGBA');im=im.crop(im.getbbox());im.save(C/(n+'.png'))
print('Eight transparent character PNGs exported by PhotoCraft.',flush=True)
# A dark crimson halo unifies the row without rectangular photo backdrops.
W,H=2048,1152
bg=Image.new('RGB',(W,H));p=bg.load();random.seed(56)
for y in range(H):
 for x in range(W):
  red=math.exp(-(((x-1024)/1000)**2+((y-890)/300)**2)*2);n=random.gauss(0,1.1)
  p[x,y]=(max(0,int(9+64*red+n)),max(0,int(10+7*red+n)),max(0,int(15+11*red+n)))
bg.save(A/'v2-background.png')
cmd=['run','--new',json.dumps({'width':W,'height':H,'background':'#090a0f','name':'PRF MOVIE - Character Lineup'})]
def engine(k,p):cmd.extend(['--cmd',k,'--params',json.dumps(p)])
def place(path,name,center):
 engine('file.placeEmbedded',{'path':str(path),'center':center,'fit':False,'smartObject':False});engine('layer.setProps',{'name':name})
place(A/'v2-background.png','Crimson atmosphere',[1024,576])
order=['leatherface','pinhead','freddy','hannibal','pennywise','myers','chucky','billy']
# Different bust sizes keep the figures layered, with their faces aligned along the lower row.
widths=[320,300,345,420,510,330,330,400]
tops=[705,670,675,745,735,664,713,760]
centers=[130,370,610,860,1120,1390,1660,1930]
for i,n in enumerate(order):
 im=Image.open(C/(n+'.png')).convert('RGBA');w=widths[i];h=round(im.height*w/im.width);im=im.resize((w,h),Image.Resampling.LANCZOS)
 alpha=im.getchannel('A')
 soft=Image.new('L',(1,h),255)
 for yy in range(max(0,h-64),h):soft.putpixel((0,yy),round(255*(h-1-yy)/64))
 alpha=ImageChops.multiply(alpha,soft.resize((w,h)))
 rgb=ImageEnhance.Color(im.convert('RGB')).enhance(.48);rgb=ImageEnhance.Contrast(rgb).enhance(1.08);rgb.putalpha(alpha)
 x=round(centers[i]-w/2);y=tops[i]
 panel=Image.new('RGBA',(W,H));panel.paste(rgb,(x,y));panel.save(A/(n+'-v2-layer.png'))
 place(A/(n+'-v2-layer.png'),n+' / PNG cutout',[1024,576])
# Feather the shoulder edges into the bottom of the banner.
fade=Image.new('RGBA',(W,H));f=fade.load()
for y in range(920,H):
 a=int(255*min(1,(y-920)/205)**1.5)
 for x in range(W):f[x,y]=(8,8,13,a)
fade.save(A/'bottom-fade.png');place(A/'bottom-fade.png','Bottom atmospheric fade',[1024,576])
def txt(t,y,size,c,font='Inter',tracking=0):
 engine('type.create',{'x':1024,'y':y,'text':t,'font':font,'size':size,'align':'center','tracking':tracking,'color':c,'name':t})
def rect(name,r,color):engine('shape.create',{'kind':'rect','rect':r,'fill':color,'name':name})
rect('Crimson title marker',[992,399,64,4],'#e33242')
txt('WELCOME TO THE DARK SIDE',442,15,'#c4a4a8',tracking=230)
txt('PRF MOVIE',560,144,'#f5efe7','Impact',25)
txt('HORROR   /   THRILLER   /   PSYCHO',608,17,'#ceacb1',tracking=140)
rect('Subtitle rule',[951,644,146,2],'#d52c3e')
engine('file.saveACopy',{'path':str(R/'Archive/Exports/PRF-Movie-Banner-v2-2048x1152.png')})
cmd.extend(['--out',str(R/'Archive/Projects/PRF-Movie-Banner-v2.pcraft')]);run(cmd,'build-v2')
with zipfile.ZipFile(R/'Archive/Packages/PRF-Movie-Character-PNGs.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in outlines:z.write(C/(n+'.png'),n+'.png')
print('Saved v2 banner, PhotoCraft project and cutout PNG ZIP.',flush=True)

