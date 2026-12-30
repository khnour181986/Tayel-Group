"""يجمع تصورات التصميم الأربعة بشريط التبديل.
python3 make-all.py <built-dir> <outdir>
built-dir: c1..c4.html (نسخ الجهاز) و c1-link..c4-link.html"""
import sys,os,importlib.util
R=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('b',R+'/concepts-bar.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
S,O=sys.argv[1:3]
URL=['https://claude.ai/artifact/YTbP1btJXTr2TiViv6VGG3','https://claude.ai/artifact/WBfgQhadhJ6TmgBcxspunN','https://claude.ai/artifact/7eJeFfo6cnqUtG9kfnuc8v',os.environ.get('C4URL','#')]
# مسافة للشريط بس، من غير أى تغيير فى التصميم نفسه
X=['<style>@media(max-width:820px){#c h1{margin-top:calc(var(--cx) - 2px)}}</style>','<style>#m{padding-top:calc(var(--cx) + 96px)!important}</style>','','']
# التصور المخفى يقف تمامًا عشان ما ياخدش من سرعة اللى ظاهر
PAUSE='''<script>(()=>{const R=window.requestAnimationFrame.bind(window);let on=true,q=[];window.requestAnimationFrame=f=>on?R(f):(q.push(f),0);addEventListener('message',e=>{if(!e.data||typeof e.data.cx!=='boolean'||e.data.cx===on)return;on=e.data.cx;document.documentElement.classList.toggle('cxoff',!on);if(on){const p=q;q=[];p.forEach(f=>R(f))}})})()</script><style>.cxoff *,.cxoff *:before,.cxoff *:after{animation-play-state:paused!important}</style>'''
def put(h,x):
  i=h.index('<body'); i=h.index('>',i)+1; return h[:i]+x+h[i:]
os.makedirs(O+'/local',exist_ok=True); os.makedirs(O+'/link',exist_ok=True); os.makedirs(O+'/all',exist_ok=True)
from urllib.parse import quote
for i in range(4):
  h=open(f'{S}/c{i+1}.html').read(); open(O+'/local/'+b.LOCAL[i],'w').write(put(h,b.bar(i,[quote(x) for x in b.LOCAL])+X[i]))
  h=open(f'{S}/c{i+1}-link.html').read(); open(f'{O}/link/c{i+1}.html','w').write(put(h,b.bar(i,URL)+X[i])); open(f'{O}/all/concept-{i+1}.html','w').write(h.replace('<style>',PAUSE+'<style>',1))
bar=b.bar(0,['#first','#second','#third','#fourth'])
open(O+'/all/index.html','w').write('''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>طايل جروب: تصورات التصميم الأربعة</title><meta name="claude:search" content="صفحة واحدة بالعربى فيها أربع تصورات تصميم من محتوى مجلة طايل جروب: كحلى ودهبى، وطريق أسفلت وأصفر، وفيلم سينمائى فانتازى، ومدينة مستقبلية جوه حلقة. منيو فوق يبدل بينهم فى نفس المكان."><style>*{margin:0}html,body{height:100%;background:#0b0e22;overflow:hidden}iframe{position:fixed;inset:var(--cx) 0 0;width:100%;height:calc(100% - var(--cx));border:0;visibility:hidden}iframe.on{visibility:visible}</style></head><body>'''+bar+'''<main></main><script>
/* كل تصور بيتحمل أول مرة تفتحه بس، وبيفضل فاكر مكانك فيه */
const K=['first','second','third','fourth'],N=['التصور الأول','التصور التانى','التصور التالت','التصور الرابع'],A=[...document.querySelectorAll('#cx>a')],F=[];
const tell=(f,on)=>{try{f.contentWindow.postMessage({cx:on},'*')}catch{}};
function show(i){if(!F[i]){const f=document.createElement('iframe');f.onload=()=>tell(f,f.classList.contains('on'));f.title=N[i];f.src='concept-'+(i+1)+'.html';document.querySelector('main').append(f);F[i]=f}F.forEach((f,k)=>{f.classList.toggle('on',k===i);tell(f,k===i)});A.forEach((a,k)=>k===i?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))}
const go=()=>show(Math.max(0,K.indexOf(location.hash.slice(1))));addEventListener('hashchange',go);A.forEach((a,i)=>a.addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#'+K[i]);show(i)}));go();
</script></body></html>''')

# نسخة GitHub Pages
import shutil,re
os.makedirs(O+'/docs',exist_ok=True)
U='https://khnour181986.github.io/Tayel-Group/'
OG=f'<meta property="og:title" content="طايل جروب: تصورات التصميم الأربعة"><meta property="og:description" content="تصور مقترح، مش الموقع الرسمى. اقلب بين الأربع تصورات من المنيو."><meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.jpg"><meta name="twitter:card" content="summary_large_image">'
for n in ('index','concept-1','concept-2','concept-3','concept-4'):
  h=open(f'{O}/all/{n}.html').read(); h=re.sub(r'(<meta charset="?utf-8"?>)',lambda m:m[1]+'<meta name="robots" content="noindex">'+(OG if n=='index' else ''),h,count=1,flags=re.I); assert 'noindex' in h; open(f'{O}/docs/{n}.html','w').write(h)
