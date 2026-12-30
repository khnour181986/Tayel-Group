# python3 build.py <outdir> <framesdir>   (framesdir فيه film/*.webp و plates/*.webp)
import base64,io,json,re,sys,os,glob,html as H
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(B,'..','..','magazine-content',''); OUT,FR=sys.argv[1:3]
b64=lambda b:base64.b64encode(b).decode()
rd=lambda p:open(p,'rb').read()
def img(f,w,q=80,crop=None):
  m=Image.open(D+'images/'+f+'.jpg').convert('RGB')
  if crop: m=m.crop(crop)
  if m.width>w: m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  b=io.BytesIO(); m.save(b,'JPEG',quality=q,progressive=True); return 'data:image/jpeg;base64,'+b64(b.getvalue())
def logo():
  m=Image.open(D+'images/p16-back-cover-02-logo-tayel-group.png').convert('RGB'); m=m.resize((420,round(m.height*420/m.width)),Image.LANCZOS)
  o=Image.new('RGBA',m.size,(240,192,112,255)); o.putalpha(m.split()[0].point(lambda r:max(0,min(255,int((r-45)*255/140))))); b=io.BytesIO(); o.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+b64(b.getvalue())
F=''
for fam,g,ws in (('Messiri','el-messiri',(700,)),('Almarai','almarai',(400,700))):
  for w in ws:
    for s,r in (('latin','U+0000-00FF,U+2000-206F'),('arabic','U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF')):
      F+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b64(rd(f'{B}/fonts/{g}/{g}-{s}-{w}-normal.woff2'))}) format('woff2');unicode-range:{r}}}\n"
A=dict(stores=('p04-vuvuzella-02-stores',1184),stores2=('p02-tayel-group-01-stores',1200),bridge=('p02-tayel-group-02-road-bridge',1000),chair=('p03-chairman-01-portrait',1125),vc=('p03-vice-chairman-01-portrait',864),park=('p03-vice-chairman-02-amusement-park',1000),om=('p04-vuvuzella-01-portrait',535),bld=('p04-vuvuzella-03-buildings',974),pool=('p05-hayah-city-01-pool',621),castle=('p05-hayah-city-02-castle',757),
mf=('p06-al-rehab-01-portrait',631),night=('p06-al-rehab-02-night-road',1200),
i06=('p04-cash-banking-01-portrait',400),i07=('p04-sales-01-portrait',457),i11=('p07-supply-01-portrait',400),i12=('p07-follow-up-01-portrait',461),i13=('p07-technical-office-01-portrait',455),i14=('p08-survey-01-portrait',414),i15=('p08-finance-01-portrait',600),i16=('p08-public-relations-01-portrait',428),
i17=('p09-10th-of-ramadan-01-portrait',355),i18=('p12-badr-obour-01-portrait',437),i19=('p13-october-01-portrait',500),i21=('p15-15-may-01-portrait',500),i22=('p15-new-assiut-01-portrait',500),
r2=('p09-10th-of-ramadan-02-paving',634),r3=('p09-10th-of-ramadan-03-pipes',1100),r4=('p10-10th-of-ramadan-04-housing-road',978),r5=('p10-10th-of-ramadan-05-crossing-paint',960),r6=('p10-10th-of-ramadan-06-aerial-road',589),r7=('p10-10th-of-ramadan-07-road-arrows',960),r8=('p10-10th-of-ramadan-08-desert-road',1080),r9=('p11-10th-of-ramadan-09-speed-bump',494),r10=('p11-10th-of-ramadan-10-internal-road',768),
b2=('p12-badr-obour-02-paving-worker',641),b3=('p12-badr-obour-03-zebra-road',721),b4=('p12-badr-obour-04-asphalt-spray',1100),b5=('p12-badr-obour-05-paver',636),
o2=('p13-october-02-monorail-wide',1200),o3=('p13-october-03-monorail-stores',1100),o4=('p13-october-04-monorail-aerial',647),n1=('p14-new-cairo-01-three-leaders',827),n2=('p14-new-cairo-02-night-axis',1200),m2=('p15-15-may-02-square',960),m3=('p15-15-may-03-city-sign',1024),a2=('p15-new-assiut-02-assiut-road',624),s2=('p08-survey-02-surveyor',537),s3=('p08-survey-03-survey-team',485))
I={k:img(f,w,crop=(0,155,624,595) if k=='a2' else None) for k,(f,w) in A.items()}
CLS=''.join(f'.b-{k}{{background-image:url({v})}}' for k,v in I.items() if not re.match(r'i\d\d$',k))+'\n'
PL={os.path.basename(p)[2:-5]:'data:image/webp;base64,'+b64(rd(p)) for p in sorted(glob.glob(FR+'/plates/p_*.webp'))}
CLS+=''.join(f'.pl-{k}{{background-image:url({v})}}' for k,v in PL.items())+'\n'
FILM=[b64(rd(p)) for p in sorted(glob.glob(FR+'/film/f*.webp'))]
d=json.load(open(D+'content.json')); d=d['sections'] if isinstance(d,dict) else d
S={x['id']:[(b['type'],b['text']) for b in x['blocks'] if b['type'] in('title','subtitle','lead','p','person','caption')] for x in d}
E=H.escape
def body(bl):
  T={'p':'<p>%s</p>','lead':'<p class="ld">%s</p>','subtitle':'<h3>%s</h3>','title':'<h3 class="big">%s</h3>','person':'<p class="wn">%s</p>','caption':'<p class="wn">%s</p>'}
  return ''.join(T[k]%E(t) for k,t in bl)
# وش الشخص دايمًا ظاهر كامل
POS=dict(chair='15%',vc='4%',om='0',mf='0',n1='15%')
def pic(k,c=''): return f'<figure class="ph {c}" aria-hidden="true"><div class="pic b-{k}"{f""" style="background-position:50% {POS[k]}" """ if k in POS else ""}></div></figure>'
def rows(bl,ks,pre=''):
  ln=[len(t) for _,t in bl]; tot=sum(ln); n=max(1,min(len(ks),round(tot/620))); G=[[]]; a=0
  for x,l in zip(bl,ln):
    if len(G)<n and G[-1] and a+l*.5>tot*len(G)/n and G[-1][-1][0] not in('subtitle','title'): G.append([])
    G[-1].append(x); a+=l
  o=''.join(f'<div class="row{" fl" if i%2 else ""}"><div class="t">{pre if not i else ""}{body(g)}</div>{pic(ks[i],"arch" if ks[i] not in POS else "")}</div>' for i,g in enumerate(G))
  rest=ks[len(G):]
  if len(rest)>3: rest=rest[:len(rest)//3*3]
  if rest: o+=f'<div class="gal g{min(3,len(rest))}">'+''.join(pic(k) for k in rest)+'</div>'
  return o
def split(t):
  m=re.match(r'(.*?)\s?\.\.\s?(.+)',t); return (m[1],m[2]) if m else (t,'')
def plate(pl,h,sub='',tag='h2'): return f'<div class="plate"><div class="pi pl-{pl}"></div><div class="tx pad"><{tag} data-w>{E(h)}</{tag}>{f"<p class=sub>{E(sub)}</p>" if sub else ""}</div></div>'
def sec(n,c,inner,i=''): return f'<section class="{c}"{i}'+(f' data-n="{n}"' if n else '')+f'>{inner}</section>'
def chap(id,n,c,pl,ks):
  bl=S[id][:]; k,t=bl.pop(0); a,b=split(t); return sec(n,c,plate(pl,a,b)+f'<div class="pad">{rows(bl,ks)}</div>')
def story(id,n,c,ks):
  bl=S[id][:]; k,t=bl.pop(0); a,b=split(t); return sec(n,c,f'<div class="pad"><div class="hd"><h2 data-w>{E(a)}</h2>{f"<p class=sub>{E(b)}</p>" if b else ""}</div>{rows(bl,ks)}</div>')
ORB='<svg class="orb" viewBox="0 0 300 300" fill="none" stroke="#f0c070" aria-hidden="true"><circle cx="150" cy="150" r="128" stroke-opacity=".35"/><ellipse cx="150" cy="150" rx="146" ry="60" transform="rotate(-24 150 150)" pathLength="100" stroke-width="1.6"/><circle cx="17" cy="209" r="5" fill="#ffe2a6" stroke="none"/><circle cx="274" cy="82" r="3" fill="#ffe2a6" stroke="none"/></svg>'
def star(id,n,flip):
  bl=S[id][:]; ti=[t for k,t in bl if k=='title']; ppl=[t for k,t in bl if k=='person']; ps=[x for x in bl if x[0]=='p']; a,b=split(ti[-1]); pre=''.join(f'<p class="wn">{E(t)}</p>' for t in ti[:-1])
  return f'<article class="star{" fl" if flip else ""}" data-n="{n}"><div class="who"><div class="face">{ORB}<img alt="{E(ppl[0])}" src="{I["i"+id]}"></div><p class="wn">{E(" - ".join(ppl))}</p></div><div class="say">{pre}<h2 data-w>{E(a)}</h2>{f"<p class=sub>{E(b)}</p>" if b else ""}<div class="t{" two" if len(ps)>3 else ""}">{body(ps)}</div></div></article>'
def world(id,n,c,bg,hue,ks,ring=0):
  bl=S[id][:]; used=[i for i,(k,t) in enumerate(bl) if k=='title' and t.strip(' .')==('قطاع '+n)]
  if used: bl.pop(used[0])
  p=[x for x in bl if x[0]=='person']; bl=[x for x in bl if x[0]!='person']
  nm=f'<div class="nm"><img alt="" src="{I["i"+id]}"><span>{E(p[0][1])}</span></div>' if p else ''
  return sec('قطاع '+n,c,f'<div class="world" style="--hue:{hue}"><div class="sky"></div><div class="globe{" ring" if ring else ""}"><div class="land b-{bg}"></div><i></i></div><h2 data-w>قطاع {E(n)}</h2></div><div class="pad">{rows(bl,ks,nm)}</div>')
M=[chap('02','حكاية كيان','n1','valley',['stores2','bridge','night']),
sec('','n1','<div class="pad nums">'+''.join(f'<div><b data-c="{v}">{p}{v}</b><span>{t}</span></div>' for p,v,t in (('','1200','وحدة سكنية تقريبًا'),('+','500','وحدة تجارية'),('+','100','وحدة إدارية'),('','74','فدان تقريبًا مساحة حياة سيتى')))+'</div>'),
chap('03','م. وسام طايل','n2','islands',['chair']),
story('04','م. جمال طلعت بدوى','n2',['vc','park']),
story('05','فوفوزيلا','n3',['om','stores2','bld']),
sec('','n3','<div class="pad stars">'+star('06','المعاملات النقدية',0)+star('07','العمليات والمبيعات',1)+'</div>'),
chap('08','حياة سيتى','n3','street',['pool','bld','stores','castle']),
story('09','المستقبل','n4',['bld','stores2','castle','park']),
chap('10','الرحاب للمقاولات','n4','road',['mf','night','b4','b5']),
sec('الإدارات','n1',plate('planet','القطاعات الفنية والإدارية','منظومة متكاملة خلف كل إنجاز')+'<div class="pad stars">'+''.join(star(i,n,k%2) for k,(i,n) in enumerate((('11','التوريدات'),('12','المتابعة'),('13','المكتب الفنى'),('14','المساحة'),('15','الشئون المالية'),('16','العلاقات العامة'))))+'</div>'),
world('17','العاشر من رمضان','n1','r8','#f0a860',['r2','r3','r7','r4','r5','r6','r9','r10','r8']),
world('18','بدر والعبور','n2','b4','#e07a5a',['b2','b3','b5','b4'],1),
world('19','أكتوبر','n3','o2','#6cc4d8',['o3','o4','o2']),
sec('','n3','<div class="seven" id="n7"><svg viewBox="0 0 400 400" fill="none" aria-hidden="true"><circle cx="200" cy="200" r="184" stroke="#ffffff1f" stroke-width="10"/><circle class="arc" cx="200" cy="200" r="184" stroke="#f0c070" stroke-width="10" pathLength="100" stroke-dasharray="70 100" stroke-linecap="round" transform="rotate(-90 200 200)"/></svg><div><p>الشركة تنفذ نحو</p><b><span>70%</span></b><p>من المحاور الرئيسية بالقاهرة الجديدة</p></div></div>'),
world('20','القاهرة الجديدة','n4','n2','#b58cf0',['n2','n1','night'],1),
world('21','العاصمة و15 مايو','n2','m2','#8fd09a',['m3','m2']),
world('22','أسيوط الجديدة','n3','a2','#f08ab0',['a2','pool','castle'],1)]
rib='<div style="position:fixed;z-index:34;bottom:0;left:50%;translate:-50% 0;background:#0a0d26;color:#f0c070;font:700 14px/1.7 Almarai,sans-serif;padding:3px 18px;border-radius:8px 8px 0 0;white-space:nowrap;pointer-events:none">تصور مقترح، مش الموقع الرسمى</div>'
def make(src,out,ribbon,title='',desc=''):
  h=open(f'{B}/{src}').read().replace('/*FONTS*/',F).replace('/*IMAGES*/',CLS).replace('{{MAIN}}','\n'.join(M)).replace('{{RIBBON}}',rib if ribbon else '').replace('{{logo}}',logo()).replace('{{FILM}}',json.dumps(FILM))
  if ribbon: h=re.sub(r'<title>.*?</title>',f'<title>{title}</title><meta name="claude:search" content="{desc}">',h,count=1)
  assert '{{' not in h; open(f'{OUT}/{out}','w').write(h); print(out,len(h)>>10,'KB')
make('site.html','site3.html',0)
make('site.html','site3-link.html',1,'طايل جروب: التصور التالت','عرض سينمائى فانتازى بالعربى من محتوى مجلة طايل جروب. فيلم ثلاثى الأبعاد يتحرك مع السكرول: صحرا بالليل وبوابة دهبية ومدينة تطلع من الرمل، وبعده نص المجلة كامل فى فصول وكواكب.')
