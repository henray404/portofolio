"""index.html -> PDF (versi diam, tanpa demo) dan pratinjau. Pakai: ~/.claude/skills/.venv-pptx/bin/python cetak.py [keluaran.pdf]"""
import sys, pathlib, pymupdf
from PIL import Image
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).parent; out = P / (sys.argv[1] if len(sys.argv) > 1 else "Portfolio_Mochammad_Henry_Alifian.pdf")
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 1280, "height": 720}); g.emulate_media(media="print"); g.goto(f"file://{P}/index.html"); g.evaluate("document.fonts.ready")
    print("gambar hilang:", g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src'))"))
    print("teks keluar halaman:", g.evaluate("""[...document.querySelectorAll('.slide')].flatMap((s,n)=>{const r=s.getBoundingClientRect();return [...s.querySelectorAll('h1,h2,p:not([data-layar]),td,dd,.num,.cap:not([data-layar])')].filter(e=>{const q=e.getBoundingClientRect();return q.left<r.left||q.right>r.right||q.top<r.top||q.bottom>r.bottom}).map(e=>(n+1)+': '+e.textContent.slice(0,40))})"""))
    g.pdf(path=str(out), prefer_css_page_size=True, print_background=True); b.close()
d = pymupdf.open(out); d.rewrite_images(dpi_threshold=170, dpi_target=150, quality=84); d.save(str(out) + ".kecil", garbage=4, deflate=True); d.close(); pathlib.Path(str(out) + ".kecil").replace(out); d = pymupdf.open(out); print(out, len(d), "halaman", round(out.stat().st_size / 1e6, 1), "MB"); W, H = 640, 360; k = 3; L = Image.new("RGB", (k * W + (k + 1) * 12, -(-len(d) // k) * (H + 12) + 12), "#888")
for i, q in enumerate(d):
    x = q.get_pixmap(matrix=pymupdf.Matrix(W / q.rect.width, W / q.rect.width)); L.paste(Image.frombytes("RGB", (x.width, x.height), x.samples).resize((W, H)), (12 + i % k * (W + 12), 12 + i // k * (H + 12)))
L.save(P / "gambar/lembar.jpg", quality=88)
