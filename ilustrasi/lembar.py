"""lembar.py keluar.jpg gambar.png#warna ...: gambar transparan di atas warna halamannya."""
import sys
from PIL import Image
f = sys.argv[2:]; W, H = 800, 450; L = Image.new("RGB", (W * 2, H * -(-len(f) // 2)), "#fff")
for i, n in enumerate(f):
    n, _, c = n.partition("#"); x, y = i % 2 * W, i // 2 * H; L.paste("#" + (c or "e4e7e9"), (x, y, x + W, y + H))
    try: t = Image.open(n).convert("RGBA").resize((W, H)); L.paste(t, (x, y), t)
    except OSError: pass
L.save(sys.argv[1], quality=88)
