"""يجمع تصورات التصميم الأربعة بشريط التبديل.
python3 make-all.py <built-dir> <outdir>
built-dir: c1..c4.html (نسخ الجهاز) و c1-link..c4-link.html"""
import sys,os,importlib.util
R=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('b',R+'/concepts-bar.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
S,O=sys.argv[1:3]
URL=['https://claude.ai/artifact/YTbP1btJXTr2TiViv6VGG3','https://claude.ai/artifact/WBfgQhadhJ6TmgBcxspunN','https://claude.ai/artifact/7eJeFfo6cnqUtG9kfnuc8v',os.environ.get('C4URL','#')]
# مسافة للشريط بس، من غير أى تغيير فى التصميم نفسه
X=['<style>@media(max-width:820px){#c h1{margin-top:44px}}</style>','<style>#m{padding-top:142px!important}</style>','','']
def put(h,x):
  i=h.index('<body'); i=h.index('>',i)+1; return h[:i]+x+h[i:]
os.makedirs(O+'/local',exist_ok=True); os.makedirs(O+'/link',exist_ok=True); os.makedirs(O+'/all',exist_ok=True)
from urllib.parse import quote
for i in range(4):
  h=open(f'{S}/c{i+1}.html').read(); open(O+'/local/'+b.LOCAL[i],'w').write(put(h,b.bar(i,[quote(x) for x in b.LOCAL])+X[i]))
  h=open(f'{S}/c{i+1}-link.html').read(); open(f'{O}/link/c{i+1}.html','w').write(put(h,b.bar(i,URL)+X[i])); open(f'{O}/all/concept-{i+1}.html','w').write(h)
bar=b.bar(0,['#first','#second','#third','#fourth'])
open(O+'/all/index.html','w').write('''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>طايل جروب: تصورات التصميم الأربعة</title><meta name="claude:search" content="صفحة واحدة بالعربى فيها أربع تصورات تصميم من محتوى مجلة طايل جروب: كحلى ودهبى، وطريق أسفلت وأصفر، وفيلم سينمائى فانتازى، ومدينة مستقبلية جوه حلقة. منيو فوق يبدل بينهم فى نفس المكان."><style>*{margin:0}html,body{height:100%;background:#0b0e22;overflow:hidden}iframe{position:fixed;inset:46px 0 0;width:100%;height:calc(100% - 46px);border:0;visibility:hidden}iframe.on{visibility:visible}</style></head><body>'''+bar+'''<main></main><script>
/* كل تصور بيتحمل أول مرة تفتحه بس، وبيفضل فاكر مكانك فيه */
const K=['first','second','third','fourth'],N=['التصور الأول','التصور التانى','التصور التالت','التصور الرابع'],A=[...document.querySelectorAll('#cx a')],F=[];
function show(i){if(!F[i]){const f=document.createElement('iframe');f.title=N[i];f.src='concept-'+(i+1)+'.html';document.querySelector('main').append(f);F[i]=f}F.forEach((f,k)=>{f.classList.toggle('on',k===i);try{f.contentWindow.postMessage({cx:k===i},'*')}catch{}});A.forEach((a,k)=>k===i?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))}
const go=()=>show(Math.max(0,K.indexOf(location.hash.slice(1))));addEventListener('hashchange',go);A.forEach((a,i)=>a.addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#'+K[i]);show(i)}));go();
</script></body></html>''')
