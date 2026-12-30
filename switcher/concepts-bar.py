"""شريط التبديل بين التصورات. bar(current, urls) يرجع HTML يتحط بعد <body>"""
NAMES=['التصور الأول','التصور التانى','التصور التالت','التصور الرابع']
LOCAL=['طايل جروب - أول تصور.html','طايل جروب - الاقتراح التانى.html','طايل جروب - التصور التالت.html','طايل جروب - التصور الرابع.html']
def bar(cur,urls):
  a=''.join(f'<a href="{u}"{" aria-current=page" if i==cur else ""}>{n}</a>' for i,(n,u) in enumerate(zip(NAMES,urls)))
  return ('<style>:root{--cx:46px}#cx{position:fixed;z-index:90;inset:0 0 auto;height:var(--cx);display:flex;justify-content:center;align-items:center;gap:6px;background:#0b0e22;color:#f3ead8;font:600 15px/1.4 "Segoe UI",Tahoma,sans-serif;direction:rtl;border-bottom:1px solid #ffffff24;padding:0 8px}#cx a{color:#f3ead8;text-decoration:none;padding:6px 20px;border-radius:20px;white-space:nowrap;transition:background .25s,color .25s}#cx a:hover,#cx a:focus-visible{background:#ffffff26;color:#fff}#cx a[aria-current]{background:#f0c070;color:#14132a}body>header{top:var(--cx)!important}@media(max-width:600px){#cx{gap:0}#cx a{padding:6px 7px;font-size:13.5px}}</style>'
          f'<nav id="cx" aria-label="التبديل بين التصورات">{a}</nav>')
