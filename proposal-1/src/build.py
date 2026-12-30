# python3 build.py <fontsdir> <outdir> : يبنى ملفين مستقلين من نفس النظام
import base64,io,glob,json,re,sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','magazine-content',''); FD,OUT=sys.argv[1:3]
b64=lambda b:base64.b64encode(b).decode()
def img(f,w,q=80,crop=None):
  m=Image.open(D+'images/'+f).convert('RGB')
  if crop: m=m.crop(crop)
  if m.width>w: m=m.resize((w,round(m.height*w/m.width)),Image.LANCZOS)
  b=io.BytesIO(); m.save(b,'JPEG',quality=q,progressive=True); return 'data:image/jpeg;base64,'+b64(b.getvalue())
def logo():
  m=Image.open(D+'images/p16-back-cover-02-logo-tayel-group.png').convert('RGB'); m=m.resize((420,round(m.height*420/m.width)),Image.LANCZOS)
  o=Image.new('RGBA',m.size,(222,184,124,255)); o.putalpha(m.split()[0].point(lambda r:max(0,min(255,int((r-45)*255/140))))); b=io.BytesIO(); o.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+b64(b.getvalue())
F=''
for fam,g,ws in (('Alexandria','alexandria',(800,)),('Plex','ibm-plex-sans-arabic',(400,600))):
  for w in ws:
    for s,r in (('latin','U+0000-00FF,U+2000-206F'),('arabic','U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF')):
      p=glob.glob(f'{FD}/*{g}*/package/files/{g}-{s}-{w}-normal.woff2')[0]
      F+=f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b64(open(p,'rb').read())}) format('woff2');unicode-range:{r}}}\n"
A={'road':('p06-al-rehab-02-night-road.jpg',1600),'stores':('p04-vuvuzella-02-stores.jpg',1184),'stores2':('p02-tayel-group-01-stores.jpg',1280),'bld':('p04-vuvuzella-03-buildings.jpg',974),'pool':('p05-hayah-city-01-pool.jpg',621),'castle':('p05-hayah-city-02-castle.jpg',757),
's1':('p10-10th-of-ramadan-06-aerial-road.jpg',589),'s2':('p12-badr-obour-03-zebra-road.jpg',721),'s3':('p13-october-03-monorail-stores.jpg',900),'s4':('p14-new-cairo-02-night-axis.jpg',1599),'s5':('p15-15-may-03-city-sign.jpg',900),'s6':('p15-new-assiut-02-assiut-road.jpg',624),
'g1':('p09-10th-of-ramadan-03-pipes.jpg',1400),'g2':('p12-badr-obour-05-paver.jpg',636),'g3':('p13-october-04-monorail-aerial.jpg',647),'g4':('p12-badr-obour-04-asphalt-spray.jpg',1221),'g7':('p08-survey-02-surveyor.jpg',537),'g8':('p08-survey-03-survey-team.jpg',485),'g9':('p10-10th-of-ramadan-05-crossing-paint.jpg',900),'mono':('p13-october-02-monorail-wide.jpg',1500),
'ch':('p01-cover-02-chairman.jpg',1036),'vc':('p03-vice-chairman-01-portrait.jpg',864),'mf':('p06-al-rehab-01-portrait.jpg',631),'om':('p04-vuvuzella-01-portrait.jpg',535),
'p_su':('p07-supply-01-portrait.jpg',300),'p_fo':('p07-follow-up-01-portrait.jpg',300),'p_te':('p07-technical-office-01-portrait.jpg',300),'p_sv':('p08-survey-01-portrait.jpg',300),'p_ca':('p04-cash-banking-01-portrait.jpg',500),'p_sa':('p04-sales-01-portrait.jpg',500),'p_fi':('p08-finance-01-portrait.jpg',858),'p_pr':('p08-public-relations-01-portrait.jpg',500)}
I={k:img(f,w,crop=(0,155,624,595) if k=='s6' else None) for k,(f,w) in A.items()}
d=json.load(open(D+'content.json')); d=d['sections'] if isinstance(d,dict) else d
T={f"{int(x['id']):02d}":{'t':x['title'],'b':[[b['type'],b['text']] for b in x['blocks'] if b['type'] in('title','subtitle','lead','p','person','caption')]} for x in d}
css=open(H+'/tayel.css').read(); lg=logo()
for src,out in (('site.html','طايل جروب - أول تصور.html'),('identity.html','الهوية والسيستم.html')):
  if not os.path.exists(H+'/'+src): continue
  h=open(H+'/'+src).read().replace('/*FONTS*/',F).replace('/*SYSTEM*/',css).replace('{{logo}}',lg).replace('{{IMAGES}}',json.dumps(I)).replace('{{TEXT}}',json.dumps(T,ensure_ascii=False).replace('</','<\\/'))
  for k,v in I.items(): h=h.replace('{{%s}}'%k,v)
  assert not re.findall(r'\{\{\w+\}\}',h),re.findall(r'\{\{\w+\}\}',h)
  open(OUT+'/'+out,'w').write(h); print(out,len(h)//1024,'KB')
