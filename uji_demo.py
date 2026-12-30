"""Uji interaksi di halaman scroll. Pakai: python uji_demo.py dengar|iris|otak|bendung|rencana|navigasi"""
import pathlib, sys
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).parent; O = pathlib.Path('/tmp/porto_uji'); O.mkdir(exist_ok=True)
def jalan(g, nama):
    def buka(d, t=800):
        g.goto(f"file://{P}/index.html"); g.add_style_tag(content="html{scroll-behavior:auto!important}"); g.wait_for_timeout(500)
        g.evaluate("d=>{const b=document.querySelector(`[data-demo=${d}]`).closest('.bagian');scrollTo(0,b.getBoundingClientRect().top+scrollY)}", d); g.wait_for_timeout(t)
    S = f"[data-demo={nama}] "; teks = lambda s: g.inner_text(S + s); foto = lambda n: g.screenshot(path=str(O / f"demo_{n}.jpg"), type="jpeg", quality=88)
    tunggu = lambda kata, t=20000: g.wait_for_function("([s,k])=>document.querySelector(s).innerText.includes(k)", arg=[S + '.hasil', kata], timeout=t)
    if nama == 'dengar':
        buka(nama); tunggu('Heard from'); a = teks('.hasil'); kena = []
        for x in range(780, 1380, 20):
            for y in range(200, 580, 28):
                g.mouse.move(x, y)
                if g.evaluate("document.querySelector('[data-demo=dengar] .gl').style.cursor") == 'pointer': kena.append((x, y))
        g.mouse.click(*kena[-1]); tunggu('Listening', 3000); tunggu('Heard from'); c = teks('.hasil'); assert a.split('Real')[1] != c.split('Real')[1], (a, c); return f'{a} -> {c}'
    if nama == 'iris': buka(nama, 4500); g.fill(S + 'input', '4'); g.wait_for_timeout(700); assert teks('.geser b') == '4'; g.click(S + '[data-ulang]'); return 'ok'
    if nama == 'otak': buka(nama, 1200); g.click(S + '[data-g=right]'); g.wait_for_timeout(2000); assert 'pilih' in g.get_attribute(S + '[data-g=right]', 'class'); foto('otak'); return 'ok'
    if nama == 'bendung':
        buka(nama, 7000); a = teks('.hasil b')
        for _ in range(12): g.click(S + '[data-tambah]'); g.wait_for_timeout(200)
        g.wait_for_timeout(5000); c, k = teks('.hasil b'), teks('.hasil em'); g.click(S + '[data-buka]'); g.wait_for_timeout(5500); e = teks('.hasil b'); assert int(a[:-1]) < int(c[:-1]) > int(e[:-1]) and 'Alert' in k, (a, c, k, e); return f'{a} -> {c} ({k}) -> dibuka {e}'
    if nama == 'rencana': buka(nama); tunggu('Imagined'); g.wait_for_timeout(5500); g.mouse.click(720, 640); g.wait_for_timeout(300); assert 'Imagining' in teks('.hasil'), teks('.hasil'); tunggu('Imagined'); y = g.evaluate("scrollY"); g.mouse.move(900, 340); g.mouse.down(); g.mouse.move(1050, 340, steps=6); g.mouse.up(); g.mouse.wheel(0, 300); g.wait_for_timeout(400); assert g.evaluate("scrollY") > y, 'scroll macet di atas kanvas'; return teks('.hasil')
    if nama == 'navigasi':
        g.goto(f"file://{P}/index.html"); g.add_style_tag(content="html{scroll-behavior:auto!important}"); g.wait_for_timeout(500); jarak = lambda i: g.evaluate("i=>Math.round(document.getElementById(i).closest('.bagian').getBoundingClientRect().top)", i)
        for k in ('karya', 'kerja', 'juara', 'kontak'): g.click(f'#atas [data-ke={k}]'); g.wait_for_timeout(250); assert abs(jarak(k)) < 4 or k == 'kontak', (k, jarak(k))
        g.click('#atas [data-ke=karya]'); g.wait_for_timeout(300); g.click('.mosaik [data-ke=eeg]'); g.wait_for_timeout(300); assert abs(jarak('eeg')) < 4
        w = []; t = g.evaluate("document.documentElement.scrollHeight"); [(g.evaluate("y=>scrollTo(0,y)", t * i / 40), g.wait_for_timeout(60), w.append(g.evaluate("getComputedStyle(document.body).backgroundColor"))) for i in range(40)]; assert len(set(w)) > 12, set(w); return f'{len(set(w))} warna latar selama scroll'
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"]); gagal = 0
    for n in sys.argv[1:] or 'dengar iris otak bendung rencana navigasi'.split():
        g = b.new_page(viewport={"width": 1440, "height": 810}); galat = []; g.on("pageerror", lambda e: galat.append(str(e)[:300]))
        try: r = jalan(g, n); assert not galat, galat; print('LULUS', n, r, flush=True)
        except Exception as e: gagal = 1; print('GAGAL', n, str(e)[:400], galat, flush=True); g.screenshot(path=str(O / f"gagal_{n}.jpg"), type="jpeg")
        g.close()
    b.close(); sys.exit(gagal)
