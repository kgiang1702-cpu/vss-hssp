import json,sys,re,subprocess,shutil
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN
from PIL import Image
import fitz
base=Path(__file__).resolve().parents[1]/'references'
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
src=Path(sys.argv[1]).resolve()
d=read(src)
if d.get('features') and d.get('features_approved') is not True:
 print('Chờ duyệt công năng trước khi tạo PNG.')
 for a in d['features']: print('•',a)
 sys.exit(0)
from datetime import datetime,timezone,timedelta
d['date']=datetime.now(timezone(timedelta(hours=7))).strftime('%d/%m/%Y')
sku=d['sku'].upper().strip()
assert re.fullmatch('[A-Z0-9_-]+',sku)
rows=read(sys.argv[2] if len(sys.argv)>2 else base/'sheet.json')
matches=[r for r in rows if r[1] and re.split(r'[\s(]',r[1].strip().upper())[0]==sku]
if len(matches)!=1:raise ValueError('Cần đúng một dòng SKU trong bảng')
_,code,name,line,designer,fabric,trims,colors=(matches[0]+[None]*8)[:8]
unknown='Chờ xác nhận'
m=read(base/'materials.json').get(d.get('fabric_id'))
if m and not re.fullmatch('rib cotton( 260gsm)?',' '.join((fabric or '').lower().split())) and d.get('fabric_id')=='rib260':raise ValueError('Sai loại vải')
m=m or d.get('material') or [fabric or unknown]+[unknown]*3
p=Presentation()
p.slide_width,p.slide_height=Pt(960),Pt(540)
s=p.slides.add_slide(p.slide_layouts[6])
red='990D27'
def t(x,y,w,a,z=10,b=False,c='222222',center=False):
 f=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(z*1.3))
 f.name=str(a)[:50]
 q=f.text_frame
 q.margin_top=q.margin_left=q.margin_right=q.margin_bottom=0
 q.word_wrap=True
 q.text=str(a or unknown)
 for l in q.paragraphs:
  l.font.name='Arial'
  l.font.size=Pt(z)
  l.font.bold=b
  l.font.color.rgb=RGBColor.from_string(c)
  l.space_after=Pt(0)
  l.alignment=PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
def pic(path,x,y,w,h):
 if not path:return t(x,y+h/2-7,w,'Chờ ảnh',9,False,'777777',True)
 a,b=Image.open(path).size
 k=min(w/a,h/b)
 s.shapes.add_picture(str(path),Pt(x+(w-a*k)/2),Pt(y+(h-b*k)/2),Pt(a*k),Pt(b*k))
def rule(x,y,X,Y,c=red):
 l=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x),Pt(y),Pt(X),Pt(Y))
 l.line.color.rgb=RGBColor.from_string(c)
 l.line.width=Pt(.55)
def head(x,y,a):t(x,y,290,a,10,True,red)
pic(base/'0.png',18,13,87,40)
head(108,38,'DESIGN BRIEF/ HỒ SƠ SẢN PHẨM')
t(615,10,330,f"SEASON: {d.get('season',unknown)}   |   DESIGNER: {designer or unknown}\nSTYLE/ CODE: {sku}  •  {name or unknown}\nDATE/ NGÀY BAN HÀNH: {d.get('date',unknown)}",9.5,True)
rule(18,60,940,60)
head(30,75,'USP SẢN PHẨM')
from size import parse,table,draw,suggest
sizes=d.get('sizes',[])
if 'measurements' in d:
 if sizes:raise ValueError('Hai nguồn size, cần đối chiếu')
 parsed=parse(d['measurements'])
 grid=table(parsed)
 sizes=grid[1:]
 ideas=suggest(parsed,d.get('verified_fabric'),sku,d.get('max_delta',0))
 Path(sku+'-review.json').write_text(json.dumps({'alerts':parsed['alerts'],'suggestions_only':ideas,'missing':[k for k in ('bust','belt') if k not in parsed]},ensure_ascii=False,indent=2))
else:
 grid=[['SIZE\n(cm)','A\nDài áo','B\nNgang ngực','Vòng ngực','Vòng eo']]+sizes
t(30,94,253,f"Dòng hàng: {line or unknown}\nForm: {d.get('form',unknown)}\nSize range: {' / '.join(r[0] for r in sizes) or unknown}")
head(30,151,'MATERIAL & TRIMS')
head(30,164,'CHẤT LIỆU VÀ NGUYÊN PHỤ LIỆU')
for i,(k,v) in enumerate(zip(['Tên vải','Thành phần','Định lượng','Độ co giãn','Phụ liệu','Màu'],m+[d.get('trims',trims),d.get('colors',colors)])):
 t(30,185+i*18,265,k+': '+(v or unknown),9.6)
photos=[src.parent/f if f else None for f in d.get('photos',[])]+[None]*9
cap=d.get('captions',[])+['']*6
for i in range(3):
 pic(photos[i],27+i*88,310,78,100)
 if cap[i]:t(24+i*88,417,84,cap[i],9,True,center=True)
head(304,75,'GENERAL BRIEF/ NỘI DUNG TỔNG QUÁT')
if 'customer' in d or 'occasion' in d:
 f=s.shapes.add_textbox(Pt(304),Pt(94),Pt(293),Pt(55)).text_frame
 f.margin_top=f.margin_bottom=f.margin_left=f.margin_right=0
 f.word_wrap=True
 for j,(label,key) in enumerate([('KHÁCH HÀNG:', 'customer'),('HOÀN CẢNH:', 'occasion')]):
  par=f.add_paragraph() if j else f.paragraphs[0]
  for value,bold in [(label,True),(' '+(d.get(key) or unknown),False)]:
   run=par.add_run()
   run.text=value
   run.font.name='Muli'
   run.font.size=Pt(9.33)
   run.font.bold=bold
   run.font.color.rgb=RGBColor.from_string('000000')
else:t(304,94,293,d.get('brief'))
for y,title,key in [(151,'CÔNG NĂNG VÀ GIÁ TRỊ SẢN PHẨM','features'),(283,'HƯỚNG DẪN GIẶT VÀ BẢO QUẢN','care')]:
 head(304,y,title)
 t(304,y+18,292,'\n'.join('•  '+v for v in d.get(key,[unknown])),9.8)
if sizes:
 draw(s,grid,304,391,293,99)
else:head(304,401,'BẢNG SIZE • CHỜ SỐ ĐO')
for i in range(6):
 x=621+i%3*108
 y=76+i//3*198
 pic(photos[i+3],x,y,100,133)
 t(x,y+140,100,['Mặt trước','Mặt nghiêng','Mặt sau'][i%3],9,center=True)
for i,y in enumerate([237,435,468]):
 if cap[i+3]:t(617,y,326,cap[i+3],9.5,i<2,center=True)
rule(18,499,940,499)
t(23,507,914,'BẢN DUYỆT   /   '+d.get('note','Kiểm tra nội dung trước khi phát hành.'),9.5,True,red)
p.save(sku+'.pptx')
subprocess.run([shutil.which('soffice') or 'libreoffice','-env:UserInstallation='+Path('.lo').resolve().as_uri(),'--headless','--convert-to','pdf',sku+'.pptx'],check=True)
doc=fitz.open(sku+'.pdf')
assert len(doc)==1
doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(sku+'.png')
