# Converts the MyCCS app screenshots to small WebP strips. Usage: python myccs.py <project-root> <screenshots-dir>
import sys, shutil, os
from PIL import Image
root, src = sys.argv[1], sys.argv[2]
# (source file number, slug) in display order
ORDER = [(6, 'announcements'), (5, 'organizations'), (4, 'events'), (3, 'keys'), (2, 'qr-check-in'), (1, 'settings')]
for i, (n, slug) in enumerate(ORDER, 1):
    p = os.path.join(src, f'MyCCS_App-screenshot-({n}).jpeg')
    shutil.copy(p, os.path.join(root, 'shared/_source/myccs', f'{i}-{slug}.jpeg'))
    im = Image.open(p).convert('RGB'); w = 480; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    o = os.path.join(root, 'shared/web/myccs', f'{i}-{slug}.webp'); im.save(o, 'WEBP', quality=70, method=6)
    print(i, slug, im.size, os.path.getsize(o) // 1024, 'KB')
