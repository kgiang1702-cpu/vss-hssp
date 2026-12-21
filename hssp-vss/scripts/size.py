import re,sys,json,subprocess,shutil
from pathlib import Path
order='XS S M L XL'.split()
def parse(raw):
 data={}
 labels={}
 for line in raw.upper().strip().splitlines():
  if not line.strip(): continue
  if line.startswith('SIZE'):
   if 'size' in data:raise ValueError('Lặp dòng size')
   data['size']=re.split(r'[ /,–:-]+',line[4:].strip(' :'))
   continue
  match=re.fullmatch(r'([AB] )?(NGANG NGỰC|DÀI ÁO NGOÀI|DÀI ÁO|NGANG EO|VÒNG NGỰC|VÒNG EO)[: ]+(.+)',line.strip())
  if not match:raise ValueError(line)
  letter,label,seq=match.groups()
  key={'NGANG NGỰC':'chest','NGANG EO':'waist','VÒNG NGỰC':'bust','VÒNG EO':'belt'}.get(label,'length')
  if key in data:raise ValueError('Lặp thông số '+label)
  if letter:
   if letter.strip() in labels or key not in ('chest','length'):raise ValueError('Kiểm tra ký hiệu A/B')
   labels[letter.strip()]=key
  vals=re.split(r'\s*[-–—]\s*',seq.strip().replace(',','.'))
  if key in ('belt','bust') and vals[0].startswith('<'):vals=['<'+v.removeprefix('<') for v in vals]
  if any(not re.fullmatch(('<' if key in ('belt','bust') else '')+r'\d+(?:\.\d+)?',v) for v in vals):raise ValueError('Kiểm tra dấu và số '+label)
  nums=[float(x.strip('<')) for x in vals]
  if min(nums)<=0 or nums!=sorted(nums):raise ValueError('Xác nhận dãy số '+label)
  data[key]=vals
  if key=='length':data['title']=label.capitalize()
 sizes=data.get('size',order[1:4])
 if sizes not in [order[a:b] for a in (0,1) for b in (4,5)] or any(len(v)!=len(sizes) for v in data.values() if isinstance(v,list)):raise ValueError('Xác nhận size XS hay XL và số cột')
 if labels and set(labels)!=set('AB'):raise ValueError('Thiếu ký hiệu A hoặc B')
 if not {'chest','length'}<=data.keys():raise ValueError('Thiếu ngang ngực hoặc dài áo')
 data.update(size=sizes,ab=[labels.get('A','chest'),labels.get('B','length')])
 data['alerts']=[]
 for k,label,hi in [('bust','Vòng ngực',5),('belt','Vòng eo',4)]:
  vals=data.get(k,[])
  for i,(a,b) in enumerate(zip(vals,vals[1:])):
   step=round(float(b.strip('<'))-float(a.strip('<')),5)
   if not 4<=step<=hi:
    msg=f'{label} {sizes[i]} → {sizes[i+1]} tăng {step:g} cm. Cần xác nhận.'
    data['alerts'].append(msg)
    print(msg,file=sys.stderr)
 return data
def table(d):
 names={'chest':'Ngang ngực','length':d['title']}
 return [['SIZE\n(cm)']+[a+'\n'+names[k] for a,k in zip('AB',d['ab'])]+['Vòng ngực','Vòng eo']]+[[sz]+[d[k][i] if k in d else '—' for k in d['ab']+['bust','belt']] for i,sz in enumerate(d['size'])]
def suggest(d,fabric,sku,limit=0,history=None):
 refs=history if history is not None else json.loads((Path(__file__).resolve().parents[1]/'references/history.json').read_text())
 out=[]
 for r in refs:
  if not fabric or r['fabric']!=fabric or r['sku']==sku:continue
  for k,v in [('chest','bust'),('waist','belt')]:
   if v in d or k not in d or k not in r or v not in r:continue
   for i,s in enumerate(d['size']):
    if s not in r['sizes']:continue
    j=r['sizes'].index(s)
    delta=float(d[k][i])-r[k][j]
    if abs(delta)<=limit:out.append([s,v,'<'+str(r[v][j]),r['sku'],r['page'],delta])
 return out
def draw(slide,rows,x,y,w,h):
 from pptx.util import Pt
 from pptx.dml.color import RGBColor
 from pptx.enum.shapes import MSO_CONNECTOR
 from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
 unit=h/(len(rows)+.8)
 def line(a,b,c,d):
  l=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,*map(Pt,[a,b,c,d]))
  l.line.color.rgb=RGBColor.from_string('38343D')
  l.line.width=Pt(w/1050)
  from pptx.oxml.xmlchemy import OxmlElement
  style=l._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}style')
  if style is not None:l._element.remove(style)
  l._element.spPr.append(OxmlElement('a:effectLst'))
 for i in range(6):line(x+i*w/5,y,x+i*w/5,y+h)
 for i,row in enumerate(rows):
  top=y+(i+.8 if i else 0)*unit
  line(x,top,x+w,top)
  for j,val in enumerate(row):
   shape=slide.shapes.add_textbox(*map(Pt,[x+j*w/5,top,w/5,unit if i else unit*1.8]))
   shape.name=str(row[0])+' '+rows[0][j].replace('\n',' ')
   f=shape.text_frame
   f.margin_top=f.margin_bottom=f.margin_left=f.margin_right=0
   f.vertical_anchor=MSO_ANCHOR.MIDDLE
   f.text=str(val)
   for p in f.paragraphs:
    p.alignment=PP_ALIGN.CENTER
    p.font.name='Arial'
    p.font.size=Pt(min(w/(38 if len(str(val).split('\n')[-1])<11 else 50),unit*.5))
    p.font.bold=i==0
    p.font.color.rgb=RGBColor.from_string('09070D')
 line(x,y+h,x+w,y+h)
if __name__=='__main__':
 from pptx import Presentation
 from pptx.util import Pt
 import fitz
 d=parse(Path(sys.argv[1]).read_text())
 if len(sys.argv)>2:print(json.dumps(suggest(d,sys.argv[2],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else 0),ensure_ascii=False))
 rows=table(d)
 p=Presentation()
 h=35*(len(rows)+.8)
 p.slide_width=Pt(670)
 p.slide_height=Pt(h+8)
 draw(p.slides.add_slide(p.slide_layouts[6]),rows,4,4,662,h)
 p.save('Size.pptx')
 subprocess.run([shutil.which('soffice') or 'libreoffice','-env:UserInstallation='+Path('.lo').resolve().as_uri(),'--headless','--convert-to','pdf','Size.pptx'],check=True)
 doc=fitz.open('Size.pdf')
 doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save('Size.png')
