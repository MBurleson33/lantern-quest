#!/usr/bin/env python3
"""Turns any .png left in art/ (except the icons) into a small .webp, then remakes sw.js. Needs Pillow."""
import glob, io, os, subprocess, sys
from PIL import Image
for p in sorted(glob.glob('art/*.png')):
    if 'icon-' in p: continue
    im = Image.open(p); im = im.convert('RGBA' if im.mode == 'RGBA' or 'transparency' in im.info else 'RGB')
    a = io.BytesIO(); im.save(a, 'WEBP', lossless=True, quality=90, method=5)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=86 if os.path.getsize(p) > 30000 else 92, method=6, alpha_quality=100)
    open(p[:-3] + 'webp', 'wb').write(min(a.getvalue(), b.getvalue(), key=len)); os.remove(p); print(p)
subprocess.run([sys.executable, 'tools/make-sw.py'], check=True)
