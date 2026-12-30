# Tayel Group

عرض تفاعلى مبنى من محتوى مجلة طايل جروب. تصور مقترح، مش الموقع الرسمى للشركة.

**الموقع شغال هنا:** https://khnour181986.github.io/Tayel-Group/ (من فولدر `docs/`)

| الفولدر | فيه إيه |
|---|---|
| `proposal-1/` | الاقتراح الأول (كحلى ودهبى). |
| `proposal-2/` | الاقتراح التانى، فكرة «الطريق» (أسفلت وأصفر وأزرق) |
| `proposal-3/` | التصور التالت: فيلم سينمائى فانتازى بيمشى مع السكرول. `film/` فيه مصدر العالم ولقطاته |
| `proposal-4/` | التصور الرابع: مدينة مستقبلية جوه حلقة (Three.js)، والنصوص بتفتح من الأيقونات. معاه ملف الهوية |
| `switcher/` | المنيو اللى بيبدل بين الأربعة، و`ready/` فيه النسخ الجاهزة بالمنيو (افتح أى واحدة، ولازم الأربعة يفضلوا فى نفس الفولدر) |
| `magazine-content/` | نصوص وصور المجلة. المرجع هو `content.json` |
| `style-preview/` | أول عينة للستايل |

الملفات `.html` اللى فى أول كل اقتراح جاهزة: افتحها فى المتصفح مباشرة.

## إعادة البناء

محتاج Python 3 وPillow (`pip install pillow`):

    mkdir -p out
    python3 proposal-1/src/build.py proposal-1/src/fonts out
    python3 proposal-2/src/build.py out
    python3 proposal-3/src/build.py out proposal-3/film/webp
    (cd proposal-4 && npm i && npx esbuild src/world.js --bundle --minify --format=iife --outfile=src/world.min.js)
    python3 proposal-4/src/build.py out

ملفات `-link.html` فيها شريط «تصور مقترح، مش الموقع الرسمى».
