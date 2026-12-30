# python3 build.py <outdir>   (world.min.js: npx esbuild world.js --bundle --minify --format=iife --outfile=world.min.js)
import base64,io,json,re,sys,os,html as H
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(B,'..','..','magazine-content','')
OUT=sys.argv[1]; b64=lambda b:base64.b64encode(b).decode(); rd=lambda p:open(p,'rb').read(); E=H.escape
def img(f,w,q=80):
  m=Image.open(D+'images/'+f).convert('RGB')
  if 'assiut-road' in f: m=m.crop((0,155,624,595))
  if m.width>w: m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  b=io.BytesIO(); m.save(b,'JPEG',quality=q,progressive=True); return 'data:image/jpeg;base64,'+b64(b.getvalue()),m.width,m.height
def logo(c):
  m=Image.open(D+'images/p16-back-cover-02-logo-tayel-group.png').convert('RGB'); m=m.resize((420,round(m.height*420/m.width)),Image.LANCZOS)
  o=Image.new('RGBA',m.size,c); o.putalpha(m.split()[0].point(lambda r:max(0,min(255,int((r-45)*255/140))))); b=io.BytesIO(); o.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+b64(b.getvalue())
F=''
for fam,g,ws in (('Kufam','kufam',(800,)),('Handjet','handjet',(600,)),('Zain','zain',(400,700))):
  for w in ws:
    for s,r in (('latin','U+0000-00FF,U+2000-206F'),('arabic','U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF')):
      F+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b64(rd(f'{B}/fonts/{g}-{s}-{w}-normal.woff2'))}) format('woff2');unicode-range:{r}}}\n"
S={x['id']:x for x in json.load(open(D+'content.json'))['sections']}
G=lambda *p:''.join(f'<path d="{d}"/>' for d in p)
C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
IC=dict(story=G('M24 6v36','M24 12c-5-4-11-4-17-2v28c6-2 12-2 17 2 5-4 11-4 17-2V10c-6-2-12-2-17 2'),crown=G('M7 36h34','M9 30 6 13l10 8 8-13 8 13 10-8-3 17z'),hands=G('M6 40V20l12-9 12 9v20','M30 40V26l6-4 6 4v14','M4 40h40','M18 40V29'),
horn=G('M6 24h8c10 0 16-5 24-13v26c-8-8-14-13-24-13','M14 24v7a4 4 0 0 0 8 0v-5'),coins=G('M8 14v20c0 3 5 5 11 5s11-2 11-5V14','M8 24c0 3 5 5 11 5s11-2 11-5','M36 20v16','M42 14v22')+'<ellipse cx="19" cy="14" rx="11" ry="5"/>',sale=G('M6 38 18 25l8 7L42 12','M32 12h10v10'),
city=G('M5 41h38','M9 41V20h10v21','M19 41V8h11v33','M30 41V26h9v15','M24 15v2','M24 23v2'),home=G('M6 23 24 8l18 15','M11 20v20h26V20','M20 40V28h8v12'),diamond=G('M14 8h20l9 11-19 22L5 19z','M5 19h38','M18 19l6 22 6-22'),park=C(24,22,14)+G('M24 8v28','M10 22h28','M14 12l20 20','M34 12 14 32','M24 36 16 43h16z'),
rocket=G('M24 5c8 6 10 15 8 25H16C14 20 16 11 24 5z','M16 24l-7 8v6l7-4','M32 24l7 8v6l-7-4','M24 35v8')+C(24,18,3.5),grow=G('M24 24V6','M18 12l6-6 6 6','M24 24 8 34','M8 26v8h8','M24 24l16 10','M40 26v8h-8'),links=C(12,14,6)+C(36,14,6)+C(24,36,6)+G('M18 14h12','M15 19l6 12','M33 19l-6 12'),
helmet=G('M7 32a17 17 0 0 1 34 0','M4 32h40v5H4z','M19 16v10','M29 16v10'),medal=C(24,18,12)+G('M16 27l-4 15 12-6 12 6-4-15','M24 12v12','M18 18h12'),sun=C(24,24,8)+G('M24 4v6','M24 38v6','M4 24h6','M38 24h6','M10 10l4 4','M34 34l4 4','M38 10l-4 4','M14 34l-4 4'),gate=G('M6 42V20a18 18 0 0 1 36 0v22','M15 42V22a9 9 0 0 1 18 0v20','M3 42h42'),axis=G('M17 5 8 43','M31 5l9 38','M24 7v6','M24 20v8','M24 35v7'),
truck=G('M4 12h24v22H4z','M28 20h9l7 8v6H28')+C(13,36,4)+C(35,36,4),clip=G('M12 9h24v34H12z','M18 5h12v8H18z','M18 27l5 5 9-11'),compass=C(24,9,4)+G('M22 13 10 43','M26 13l12 30','M14 31c6 4 14 4 20 0'),survey=C(24,14,7)+G('M24 21v10','M24 31 12 44','M24 31l12 13','M24 31v13','M31 14h8'),money=G('M7 13h34v26H7z','M7 21h34','M31 30h4')+C(16,30,4),people=C(24,14,7)+G('M10 42c0-9 6-14 14-14s14 5 14 14')+C(8,20,4)+C(40,20,4),
factory=G('M5 42V22l11 7v-7l11 7V8h9v34z','M3 42h42','M13 35h3','M22 35h3'),bridge=G('M3 32h42','M12 32V10','M36 32V10','M12 12c6 14 18 14 24 0','M12 12 4 28','M36 12l8 16','M12 32v9','M36 32v9'),mono=G('M4 28h40','M10 28v14','M38 28v14','M9 10h30c4 0 5 4 5 8v5H4v-5c0-4 1-8 5-8z','M17 10v13','M30 10v13'),moon=G('M40 28A17 17 0 1 1 20 7a13 13 0 0 0 20 21z','M34 8v8','M30 12h8'),tower=G('M24 3v8','M18 42V18l6-7 6 7v24','M7 42V28h11','M30 28h11v14','M3 42h42'),nile=G('M8 8c9 0 9 8 16 8s7-8 16-8','M8 22c9 0 9 8 16 8s7-8 16-8','M8 36c9 0 9 8 16 8s7-8 16-8'),
phone=G('M12 5h7l4 11-5 4c2 5 5 8 10 10l4-5 11 4v7c0 4-3 6-7 6C20 41 7 28 6 12c0-4 2-7 6-7z'),mail=G('M5 11h38v27H5z','M5 12l19 15 19-15'),web=C(24,24,19)+G('M5 24h38','M24 5c-12 12-12 26 0 38','M24 5c12 12 12 26 0 38'),fb=G('M29 44V27h7l1-8h-8v-4c0-3 1-5 5-5h4V4c-9-2-17 1-17 10v5h-6v8h6v17'),ig='<rect x="6" y="6" width="36" height="36" rx="10"/>'+C(24,24,8)+C(34,14,1.4))
sv=lambda k:f'<svg viewBox="0 0 48 48" aria-hidden="true">{IC[k]}</svg>'
# محطة: عنوان + أيقونات (id، اسم، رمز، من، إلى، صور)
im=lambda i,*n:[S[i]['images'][k-1]['file'].split('/')[-1] for k in n]
ST=[('طايل جروب',[]),
('الحكاية',[('02','حكاية كيان','story',0,99,im('02',1,2)),('03','م. وسام طايل','crown',0,99,im('03',1)),('04','م. جمال طلعت بدوى','hands',0,99,im('04',1,2))]),
('التطوير العقارى',[('05','فوفوزيلا','horn',0,99,im('05',1,2,3)),('06','المعاملات النقدية','coins',0,99,im('06',1)),('07','العمليات والمبيعات','sale',0,99,im('07',1))]),
('حياة سيتى',[('08','حياة سيتى','city',0,7,im('08',1)),('08','حياة ريزيدنس','home',7,10,im('05',3)),('08','حياة إيليت','diamond',10,13,im('05',2)),('08','فوفوزيلا بارك','park',13,99,im('08',2))]),
('المستقبل',[('09','طموحات الغد','rocket',0,5,im('02',1)),('09','توسعات جديدة','grow',5,8,im('05',3)),('09','تكامل القطاعات','links',8,99,im('06',1)[:0]+im('10',2))]),
('الرحاب للمقاولات',[('10','م. محمود أبو الفتوح','helmet',0,8,im('10',1)),('10','إنجازات','medal',8,11,im('10',2)),('10','مدينة طيبة الجديدة','sun',11,13,im('18',4)),('10','مدينة الرحاب','gate',13,16,im('18',5)),('10','المنيا','axis',16,99,im('17',8))]),
('الإدارات',[('11','التوريدات','truck',0,99,im('11',1)),('12','المتابعة','clip',0,99,im('12',1)),('13','المكتب الفنى','compass',0,99,im('13',1)),('14','المساحة','survey',0,99,im('14',1,2,3)),('15','الشئون المالية','money',0,99,im('15',1)),('16','العلاقات العامة','people',0,99,im('16',1))]),
('القطاعات',[('17','العاشر من رمضان','factory',0,99,im('17',*range(1,11))),('18','بدر والعبور','bridge',0,99,im('18',1,2,3,4,5)),('19','أكتوبر','mono',0,99,im('19',1,2,3,4)),('20','القاهرة الجديدة','moon',0,99,im('20',1,2)),('21','العاصمة و15 مايو','tower',0,99,im('21',1,2,3)),('22','أسيوط الجديدة','nile',0,99,im('22',1,2))]),
('نبنى اليوم...\nلنصنع ملامح الغد',[])]
CT=[b['text'] for b in S['23']['blocks'] if b['type']=='contact']
LK=[('0228628208','phone','tel:0228628208'),('info@el-rehab-eg.com','mail','mailto:info@el-rehab-eg.com'),('www.el-rehab-eg.com','web','https://www.el-rehab-eg.com'),('Facebook','fb',CT[3]),('Instagram','ig',CT[4])]
IM={}
def use(f):
  k=re.sub(r'\W','',f.split('.')[0]);
  if k not in IM: IM[k]=img(f,900)
  return k
TG={'p':'p','lead':'p class=ld','subtitle':'h3','title':'h3 class=big','person':'p class=wn','caption':'p class=wn'}
files=[];secs=[];menu=''
for s,(t,ics) in enumerate(ST):
  tt=E(t).replace('\n','<br>'); tag='h1' if s==0 else 'h2'; bt=''
  for (i,nm,ic,a,b,ims) in ics:
    n=len(files); bl=[(x['type'],x['text']) for x in S[i]['blocks'][a:b] if x['type'] in TG]
    portrait=lambda f:'portrait' in f or 'three-leaders' in f
    fg=''.join((lambda k:f'<figure><img data-k="{k}" width="{IM[k][1]}" height="{IM[k][2]}" alt="{E(nm) if portrait(f) else ""}"></figure>')(use(f)) for f in ims)
    tx=''.join(f'<{TG[k]}>{E(v)}</{TG[k].split()[0]}>' for k,v in bl)
    files.append(f'<article id="f{n}" hidden><header>{sv(ic)}<h2>{E(nm)}</h2></header><div class="bd"><div class="im{" one" if len(ims)==1 else ""}">{fg}</div><div class="tx">{tx}</div></div></article>')
    bt+=f'<button class="ic" data-f="{n}"><i>{sv(ic)}</i><span>{E(nm)}</span></button>'
  if s==len(ST)-1: bt=''.join(f'<a class="ic" href="{E(u)}"{"" if u[0]!="h" else " target=_blank rel=noopener"}><i>{sv(ic)}</i><span dir="ltr">{E(n)}</span></a>' for n,ic,u in LK)
  sub='<p>حكاية كيان استثماري ورؤية متعددة الأنشطة</p>' if s==0 else ''
  secs.append(f'<section data-s="{s}"><div class="ti"><{tag}>{tt}</{tag}>{sub}</div>{bt}</section>')
  menu+=f'<li><button data-go="{s}">{E(t.split(chr(10))[0]) if s else "البداية"}</button></li>' if s<len(ST)-1 else f'<li><button data-go="{s}">التواصل</button></li>'
WP=['p02-tayel-group-02-road-bridge.jpg','p02-tayel-group-01-stores.jpg','p04-vuvuzella-02-stores.jpg','p04-vuvuzella-03-buildings.jpg','p05-hayah-city-01-pool.jpg','p05-hayah-city-02-castle.jpg','p03-vice-chairman-02-amusement-park.jpg','p04-vuvuzella-03-buildings.jpg','p06-al-rehab-02-night-road.jpg','p12-badr-obour-04-asphalt-spray.jpg','p10-10th-of-ramadan-04-housing-road.jpg','p12-badr-obour-03-zebra-road.jpg','p13-october-02-monorail-wide.jpg','p14-new-cairo-02-night-axis.jpg']
WK=[use(f) for f in WP]
rib='<style>@media(min-width:821px){#rb{left:calc(3vw + 130px)!important;translate:none!important}}</style><div id="rb" style="position:fixed;z-index:34;bottom:0;left:50%;translate:-50% 0;background:#07292b;color:#fff;font:700 14px/1.7 Zain,sans-serif;padding:3px 18px;border-radius:8px 8px 0 0;white-space:nowrap;pointer-events:none">تصور مقترح، مش الموقع الرسمى</div>'
def make(src,out,ribbon,title='',desc=''):
  h=open(f'{B}/{src}').read()
  for a,b in (('/*FONTS*/',F),('{{SECS}}',''.join(secs)),('{{FILES}}',''.join(files)),('{{MENU}}',menu),('{{RIBBON}}',rib if ribbon else ''),('{{logo}}',logo((255,67,38,255))),('{{IMG}}',json.dumps({k:v[0] for k,v in IM.items()})),('{{WP}}',json.dumps(WK)),('{{WORLD}}',open(f'{B}/world.min.js').read().replace('</script','<\\/script')),('{{ICONS}}',''.join(sv(k) for k in IC))): h=h.replace(a,b)
  if ribbon: h=re.sub(r'<title>.*?</title>',lambda m:f'<title>{title}</title><meta name="claude:search" content="{desc}">',h,count=1)
  open(f'{OUT}/{out}','w').write(h); print(out,len(h.encode())>>10,'KB')
make('site.html','site4.html',0)
make('site.html','site4-link.html',1,'طايل جروب: التصور الرابع','عرض تفاعلى ثلاثى الأبعاد بالعربى من محتوى مجلة طايل جروب: مدينة مستقبلية جوه حلقة عايمة. السكرول ينقلك بين المحطات، والضغط على الأيقونات يفتح النص الكامل.')
if os.path.exists(B+'/identity.html'): make('identity.html','identity4.html',0); make('identity.html','identity4-link.html',1,'طايل جروب: هوية التصور الرابع','هوية التصور الرابع: الفكرة، الألوان، الخطوط، الأيقونات، وقواعد الحركة.')
