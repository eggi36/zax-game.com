# Favicon aus dem Zax-Icon (assets/img/redone/zax-redone-icon.webp): favicon.ico (16/32/48) im Wurzelordner
# und assets/ui/apple-touch-icon.png (180 px). Aufruf: python3 tools/favicon.py (braucht Pillow)
import os
from PIL import Image
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = Image.open(os.path.join(SITE, 'assets/img/redone/zax-redone-icon.webp')).convert('RGB')
ico = [src.resize((n, n), Image.LANCZOS) for n in (48, 32, 16)]  # jede Größe einzeln aus dem großen Bild verkleinert
ico[0].save(os.path.join(SITE, 'favicon.ico'), sizes=[(n, n) for n in (48, 32, 16)], append_images=ico[1:])
src.resize((180, 180), Image.LANCZOS).save(os.path.join(SITE, 'assets/ui/apple-touch-icon.png'), optimize=True)
