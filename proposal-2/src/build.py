# python3 build.py <outdir>
import base64,io,json,re,sys,os,html as H
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','magazine-content',''); OUT=sys.argv[1]
b64=lambda b:base64.b64encode(b).decode()
def img(f,w,q=78,crop=None):
  m=Image.open(D+'images/'+f+'.jpg').convert('RGB')
  if crop: m=m.crop(crop)
  if m.width>w: m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  b=io.BytesIO(); m.save(b,'JPEG',quality=q,progressive=True); return 'data:image/jpeg;base64,'+b64(b.getvalue())
def logo():
  m=Image.open(D+'images/p16-back-cover-02-logo-tayel-group.png').convert('RGB'); m=m.resize((420,round(m.height*420/m.width)),Image.LANCZOS)
  o=Image.new('RGBA',m.size,(0,0,0,255)); o.putalpha(m.split()[0].point(lambda r:max(0,min(255,int((r-45)*255/140))))); b=io.BytesIO(); o.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+b64(b.getvalue())
F=''
for fam,g,ws in (('Changa','changa',(800,)),('Readex','readex-pro',(400,600))):
  for w in ws:
    for s,r in (('latin','U+0000-00FF,U+2000-206F'),('arabic','U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF')):
      F+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b64(open(f'{B}/fonts/{g}/package/files/{g}-{s}-{w}-normal.woff2','rb').read())}) format('woff2');unicode-range:{r}}}\n"
A=dict(stores=('p04-vuvuzella-02-stores',1184),stores2=('p02-tayel-group-01-stores',1280),bridge=('p02-tayel-group-02-road-bridge',1100),chair=('p03-chairman-01-portrait',1125),vc=('p03-vice-chairman-01-portrait',864),park=('p03-vice-chairman-02-amusement-park',1058),om=('p04-vuvuzella-01-portrait',535),bld=('p04-vuvuzella-03-buildings',974),pool=('p05-hayah-city-01-pool',621),castle=('p05-hayah-city-02-castle',757),
mf=('p06-al-rehab-01-portrait',631),night=('p06-al-rehab-02-night-road',1400),
i06=('p04-cash-banking-01-portrait',400),i07=('p04-sales-01-portrait',457),i11=('p07-supply-01-portrait',400),i12=('p07-follow-up-01-portrait',461),i13=('p07-technical-office-01-portrait',455),i14=('p08-survey-01-portrait',414),i15=('p08-finance-01-portrait',858),i16=('p08-public-relations-01-portrait',428),
i17=('p09-10th-of-ramadan-01-portrait',355),i18=('p12-badr-obour-01-portrait',437),i19=('p13-october-01-portrait',500),i21=('p15-15-may-01-portrait',500),i22=('p15-new-assiut-01-portrait',500),
r2=('p09-10th-of-ramadan-02-paving',634),r3=('p09-10th-of-ramadan-03-pipes',1400),r4=('p10-10th-of-ramadan-04-housing-road',978),r5=('p10-10th-of-ramadan-05-crossing-paint',960),r6=('p10-10th-of-ramadan-06-aerial-road',589),r7=('p10-10th-of-ramadan-07-road-arrows',960),r8=('p10-10th-of-ramadan-08-desert-road',1080),r9=('p11-10th-of-ramadan-09-speed-bump',494),r10=('p11-10th-of-ramadan-10-internal-road',768),
b2=('p12-badr-obour-02-paving-worker',641),b3=('p12-badr-obour-03-zebra-road',721),b4=('p12-badr-obour-04-asphalt-spray',1221),b5=('p12-badr-obour-05-paver',636),
o2=('p13-october-02-monorail-wide',1500),o3=('p13-october-03-monorail-stores',1100),o4=('p13-october-04-monorail-aerial',647),n1=('p14-new-cairo-01-three-leaders',827),n2=('p14-new-cairo-02-night-axis',1500),m2=('p15-15-may-02-square',960),m3=('p15-15-may-03-city-sign',1024),a2=('p15-new-assiut-02-assiut-road',624),s2=('p08-survey-02-surveyor',537),s3=('p08-survey-03-survey-team',485))
I={k:img(f,w,crop=(0,155,624,595) if k=='a2' else None) for k,(f,w) in A.items()}
# كل صورة مرة واحدة فى متغير CSS
VARS=':root{'+''.join(f'--{k}:url({v});' for k,v in I.items() if k not in('stores',) and not re.match(r'i\d\d$',k))+'}\n'
CLS=''.join(f'.b-{k}{{background-image:url({v})}}' for k,v in I.items() if not re.match(r'i\d\d$',k) and k!='stores')+'\n'
d=json.load(open(D+'content.json')); d=d['sections'] if isinstance(d,dict) else d
S={x['id']:[(b['type'],b['text']) for b in x['blocks'] if b['type'] in('title','subtitle','lead','p','person','caption')] for x in d}
E=H.escape
NUM=re.compile(r'((?:نحو |أكثر من )?[\d٠-٩][\d٠-٩.,٫]*(?:\s?%)?(?:\s+(?:مليارات|مليار|مليون|ألف|فدانًا|فدان|كيلومترات|كيلومترًا|كيلومتر|كم|متر مربع|مترًا|متر|وحدة|عمارة|طريقًا|شهرًا|عامًا|كيلو))*)')
def mk(t):
  def f(m):
    return m[0] if not re.search(r'[^\d٠-٩.,٫\s]',m[1]) else f'<mark>{m[1]}</mark>'
  return NUM.sub(f,E(t))
def body(bl):
  o=''
  for k,t in bl:
    o+={'p':f'<p>{mk(t)}</p>','lead':f'<p class="ld">{mk(t)}</p>','subtitle':f'<h3><span class="chip">{E(t)}</span></h3>','title':f'<h3 class="big">{E(t)}</h3>','person':f'<p class="wn">{E(t)}</p>','caption':f'<p class="wn">{E(t)}</p>'}[k]
  return o
# صور الأشخاص: ثبّت القص على الوش
POS={k:f';background-position:50% {v}' for k,v in dict(chair='15%',vc='4%',om='0',mf='0',n1='15%').items()}
def pic(k,fx): return f'<figure class="ph fx-{fx}" aria-hidden="true"><div class="pic b-{k}" style="{POS.get(k,"")[1:]}"></div></figure>'
def rows(bl,ks,fx,pre=''):
  """النص يتقسم بالترتيب على صفوف، وكل صف قدامه صورة واحدة ثابتة"""
  ln=[len(t) for _,t in bl]; tot=sum(ln); n=max(1,min(len(ks),round(tot/620))); G=[[]]; a=0
  for x,l in zip(bl,ln):
    if len(G)<n and G[-1] and a+l*.5>tot*len(G)/n and G[-1][-1][0] not in('subtitle','title'): G.append([])
    G[-1].append(x); a+=l
  o=''.join(f'<div class="row"><div class="t">{pre if not i else ""}{body(g)}</div>{pic(ks[i],fx)}</div>' for i,g in enumerate(G))
  rest=ks[len(G):]
  if len(rest)>3: rest=rest[:len(rest)//3*3]
  if rest: o+=f'<div class="gal g{len(rest) if len(rest)<3 else 3}">'+''.join(pic(k,fx) for k in rest)+'</div>'
  return o
def split(t):
  m=re.match(r'(.*?)\s?\.\.\s?(.+)',t); return (m[1],m[2]) if m else (t,'')
def sh(n,c,inner,i=''): return f'<section class="sh {c}"{i}'+(f' data-n="{n}"' if n else '')+f'>{inner}</section>'
def scr(id,n,c,ks,fx,flip=0,ghost='',skip=0):
  bl=S[id][:]; k,t=bl.pop(0); a,b=split(t)
  return sh(n,c,f'<div class="kerb"></div><div class="pad"><h2 class="hd" data-w>{E(t)}</h2>{rows(bl,ks,fx)}</div>')
def deck(id,n,c):
  bl=S[id][:]; ti=[t for k,t in bl if k=='title']; ppl=[t for k,t in bl if k in('person',)]; ps=[x for x in bl if x[0]=='p']; a,b=split(ti[-1]); pre=''.join(f'<p class="wn">{E(t)}</p>' for t in ti[:-1])
  return sh(n,c,f'<div class="kerb"></div><div class="pad dk{" few" if len(ps)<3 else ""}"><div><img alt="{E(ppl[0])}" src="{I["i"+id]}">{pre}<h2 data-w>{E(a)}</h2>{f"<h3>{E(b)}</h3>" if b else ""}<p class="wn">{E(" - ".join(ppl))}</p></div><div class="t">{body(ps)}</div></div>')
AR='<svg viewBox="0 0 100 100" fill="#fff"><path d="M50 4 88 46H64v50H36V46H12z"/></svg>'
def sector(id,n,c,bg,ks,fx,flip=0):
  bl=S[id][:]; 
  short=n; used=[i for i,(k,t) in enumerate(bl) if k=='title' and t.strip(' .')==('قطاع '+short)]
  if used: bl.pop(used[0])
  p=[x for x in bl if x[0]=='person']; bl=[x for x in bl if x[0]!='person']
  nm=f'<div class="nm"><img alt="" src="{I["i"+id]}"><span>{E(p[0][1])}</span></div>' if p else ''
  gate=f'<div class="gate"><div class="bg b-{bg}"></div><div class="sign"><div><h2>قطاع {E(short)}</h2>{AR}</div></div></div>'
  return sh('قطاع '+n,c,gate+f'<div class="pad">{rows(bl,ks,fx,nm)}</div>')
nums=['نحو 1200 وحدة سكنية','أكثر من 500 وحدة تجارية','أكثر من 100 وحدة إدارية','نحو 74 فدانًا','3 مليارات جنيه استثمارات']
strip=lambda ks,m:f'<div data-mv="{m}">'+''.join(f'<img alt="" src="{I[k]}"{" style=object-position:top" if k in("s2","s3") else ""}>' for k in ks)+'</div>'
M=[scr('02','حكاية كيان','bl',['stores2','bridge','night'],'wipe',0,'طايل جروب'),
scr('03','م. وسام طايل','wh',['chair'],'circ',1,'وسام طايل'),
scr('04','م. جمال طلعت بدوى','as',['vc','park'],'push',0,'جمال بدوى'),
sh('','ye',f'<div class="kerb"></div><div class="mq"><div data-mv="1">'+''.join(f'<span>{x}</span>' for x in nums)+'</div></div><div class="kerb"></div>'),
scr('05','فوفوزيلا','wh',['om','stores2','bld'],'bars',1,'فوفوزيلا'),
deck('06','المعاملات النقدية','co'),deck('07','العمليات والمبيعات','as'),
sh('حياة سيتى','ye','<div class="wd"><span>حياة سيتى</span></div><p class="sm">مدينة متكاملة بمكونات سكنية وتجارية وترفيهية</p>',' id="hy"'),
scr('08','','wh',['pool','bld','stores2','castle'],'circ',0,'حياة سيتى'),
scr('09','المستقبل','co',['bld','stores2','castle','park'],'wipe',1,'المستقبل'),
scr('10','الرحاب للمقاولات','as',['mf','night','b4','b5'],'bars',0,'الرحاب'),
deck('11','التوريدات','wh'),deck('12','المتابعة','co'),deck('13','المكتب الفنى','bl'),deck('14','المساحة','wh'),deck('15','الشئون المالية','co'),deck('16','العلاقات العامة','as'),
sh('','as','<div class="ph2">'+strip(['r3','s2','b5','o3','r5','b3'],1)+strip(['r8','b4','o4','s3','r2','r7'],-1)+'</div>'),
sector('17','العاشر من رمضان','wh','r8',['r2','r3','r7','r4','r5','r6','r9','r10','r8'],'push'),
sector('18','بدر والعبور','as','b4',['b2','b3','b5','b4'],'bars',1),
sector('19','أكتوبر','wh','o2',['o3','o4','o2'],'circ'),
sh('','as','<div class="pc"><p>الشركة تنفذ نحو</p><b><span>70%</span></b><p>من المحاور الرئيسية بالقاهرة الجديدة</p><div class="pr" aria-hidden="true"><i></i><u></u></div></div>',' id="n7"'),
sector('20','القاهرة الجديدة','bl','n2',['n2','n1','night'],'wipe',1),
sector('21','العاصمة و15 مايو','co','m2',['m3','m2'],'push'),
sector('22','أسيوط الجديدة','as','a2',['a2','pool','castle'],'circ',1)]
road=open(B+'/road.css').read(); lg=logo()
rib='<div style="position:fixed;z-index:34;bottom:0;left:50%;translate:-50% 0;background:#1c1e22;color:#ffc61a;font:600 14px/1.7 Readex,sans-serif;padding:3px 18px;border-radius:8px 8px 0 0;white-space:nowrap;pointer-events:none">تصور مقترح، مش الموقع الرسمى</div>'
def make(src,out,ribbon,title,desc):
  if not os.path.exists(f'{B}/{src}'): return
  h=open(f'{B}/{src}').read().replace('/*FONTS*/',F).replace('/*SYSTEM*/',(CLS if src=='site.html' else VARS)+road).replace('{{MAIN}}','\n'.join(M)).replace('{{RIBBON}}',rib if ribbon else '').replace('{{logo}}',lg).replace('url({{stores}})',f'url({I["stores"]})')
  if ribbon: h=re.sub(r'<title>.*?</title>',f'<title>{title}</title><meta name="claude:search" content="{desc}">',h,count=1)
  assert '{{' not in h,re.findall(r'\{\{.{0,20}',h); open(f'{OUT}/{out}','w').write(h); print(out,len(h)>>10,'KB')
make('site.html','site2.html',0,'','');make('identity.html','identity2.html',0,'','')
make('site.html','site2-link.html',1,'طايل جروب: الاقتراح التانى','اقتراح تصميم تانى لعرض تفاعلى بالعربى من محتوى مجلة طايل جروب. الصفحة طريق بنمشى عليه: افتتاحية بطريق مرسوم وعماير بتطلع، ولافتات زرقا، ونص المجلة كامل ظاهر. أسفلت وأصفر وأزرق.')
make('identity.html','identity2-link.html',1,'طايل جروب: الهوية التانية','دليل هوية ونظام تصميم للاقتراح التانى بالعربى: ألوان الطريق، خط Changa، لافتات، حركات تتجرب، وقواعد.')
