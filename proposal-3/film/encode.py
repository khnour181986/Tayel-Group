# python3 encode.py <pngdir> <outdir> <quality>
import sys,glob,os
from PIL import Image
for p in sorted(glob.glob(sys.argv[1]+'/*.png')):
  o=sys.argv[2]+'/'+os.path.basename(p)[:-4]+'.webp'
  if not os.path.exists(o): Image.open(p).convert('RGB').save(o,'WEBP',quality=int(sys.argv[3]),method=5)
print(sum(os.path.getsize(f) for f in glob.glob(sys.argv[2]+'/*.webp'))>>10,'KB')
