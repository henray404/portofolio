"""Foto tiap bagian. Pakai: python uji.py [desktop|hp] [nomor ...]  -> /tmp/porto_uji_<mode>.jpg"""
import sys, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).parent; O = pathlib.Path('/tmp/porto_uji'); O.mkdir(exist_ok=True); mode = sys.argv[1] if len(sys.argv) > 1 else 'desktop'; mau = [int(x) for x in sys.argv[2:]]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"]); W, H = (1440, 810) if mode == 'desktop' else (390, 844)
    g = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1 if mode == 'desktop' else 2, reduced_motion='no-preference'); galat = []
    g.on("pageerror", lambda e: galat.append(str(e)[:300])); g.on("console", lambda m: galat.append(m.text[:300]) if m.type in ("error", "warning") else None); g.on("requestfailed", lambda r: galat.append('gagal muat ' + r.url[-60:]))
    g.goto(f"file://{P}/index.html"); g.add_style_tag(content="html{scroll-behavior:auto!important}"); g.wait_for_timeout(900); n = g.evaluate("document.querySelectorAll('.bagian').length"); F = []
    for i in mau or range(1, n + 1):
        x = g.evaluate("i=>{const b=document.querySelectorAll('.bagian')[i],r=b.getBoundingClientRect();return {atas:r.top+scrollY,tinggi:r.height,lengket:b.classList.contains('lengket')}}", i - 1)
        T = [0, .5, .62, 1] if x['lengket'] and mode == 'desktop' and x['tinggi'] > 3 * H else [0, 1] if x['lengket'] and mode == 'desktop' else [0]
        if mode == 'hp' and x['tinggi'] > H * 1.3: T = [0, 1]
        for k, f in enumerate(T):
            g.evaluate("y=>scrollTo(0,y)", x['atas'] + f * max(0, x['tinggi'] - H)); g.wait_for_timeout(1500 if k == 0 else 900); n_ = O / f"{mode}_{i:02d}_{k}.jpg"; g.screenshot(path=str(n_), type="jpeg", quality=88); F.append(n_)
        k = g.evaluate("""i=>{const s=[...document.querySelectorAll('.bagian')[i].querySelectorAll('.slide')].at(-1),b=document.querySelectorAll('.bagian')[i];const o=[];for(const s of b.querySelectorAll('.slide:not(.bersama)')){const r=s.getBoundingClientRect();for(const e of s.querySelectorAll('h1,h2,p,li,td,dd,.num,.cap,button,.kotakdata,.logo')){const q=e.getBoundingClientRect();if(q.width&&(q.left<r.left-2||q.right>r.right+2||q.bottom>r.bottom+2))o.push(e.textContent.slice(0,40)||e.className)}
          const a=s.querySelector('.kiri')?.getBoundingClientRect(),c=s.querySelector('.angka')?.getBoundingClientRect();if(a&&c&&a.bottom>c.top+1&&!document.documentElement.classList.contains('sempit'))o.push('TABRAK kiri/angka '+Math.round(a.bottom-c.top))}return o}""", i - 1)
        if k: print(i, k)
    if mode == 'desktop' and not mau:
        for j, i in enumerate((2, 9, 13)): x = g.evaluate("i=>{const r=document.querySelectorAll('.bagian')[i].getBoundingClientRect();return r.bottom+scrollY}", i - 1); g.evaluate("y=>scrollTo(0,y)", x - H / 2); g.wait_for_timeout(900); n_ = O / f"antara_{j}.jpg"; g.screenshot(path=str(n_), type="jpeg", quality=88); F.append(n_)
    print("lebar gulir:", g.evaluate("document.documentElement.scrollWidth"), "layar", W, "| galat:", sorted(set(galat)) or "tidak ada"); b.close()
k, w, h = (4, 480, 270) if mode == 'desktop' else (10, 195, 422); L = Image.new('RGB', (k * w, h * -(-len(F) // k)), '#888')
for i, f in enumerate(F): L.paste(Image.open(f).resize((w, h), Image.LANCZOS), (i % k * w, i // k * h))
L.save(f'/tmp/porto_uji_{mode}.jpg', quality=90); print(len(F), 'foto')
