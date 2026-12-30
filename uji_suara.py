"""Uji suara: tiap momen memicu rekaman yang benar, diam sebelum klik pertama dan saat dimatikan. Pakai: python uji_suara.py [umum|robot|dengar|iris|otak|bendung|rencana]  -> /tmp/porto_uji/suara_<nama>.wav"""
import pathlib, sys, wave, base64, numpy as np
from playwright.sync_api import sync_playwright
P = pathlib.Path(__file__).parent; O = pathlib.Path('/tmp/porto_uji'); O.mkdir(exist_ok=True); nama = sys.argv[1] if len(sys.argv) > 1 else 'umum'
SADAP = """(()=>{window.catat=[];window.rekam=[[],[]];const sidik=b=>{const x=b.getChannelData(0);let s=0;for(let i=0;i<x.length;i+=7)s+=Math.abs(x[i]);return b.length+':'+s.toFixed(3)};window.sidik=sidik;
const S=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){window.catat.push(sidik(this.buffer));return S.apply(this,a)};
const C=AudioNode.prototype.connect;AudioNode.prototype.connect=function(n,...a){if(n===this.context.destination&&!this.context.sadap){const c=this.context,p=c.createScriptProcessor(4096,2,2);c.sadap=p;p.onaudioprocess=e=>{for(const k of [0,1]){const d=e.inputBuffer.getChannelData(k);window.rekam[k].push(new Float32Array(d))}};C.call(this,p);C.call(p,n)}return C.call(this,n,...a)}})()"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"]); g = b.new_page(viewport={"width": 1440, "height": 810}); galat = []; g.on("pageerror", lambda e: galat.append(str(e)[:200])); g.add_init_script(SADAP)
    g.goto(f"file://{P}/index.html"); g.add_style_tag(content="html{scroll-behavior:auto!important}"); g.wait_for_function("window.REKAMAN"); g.wait_for_timeout(300)
    kunci = g.evaluate("""async()=>{const c=new OfflineAudioContext(1,1,new AudioContext().sampleRate),o={};for(const [n,x] of Object.entries(REKAMAN))o[sidik(await c.decodeAudioData(x.slice().buffer))]=n;return o}"""); assert len(kunci) == len(list((P / 'suara').glob('*.mp3'))), len(kunci)
    bunyi = lambda: [kunci.get(k, '?') for k in g.evaluate("catat.splice(0)")]; ke = lambda s, f=0: g.evaluate("([s,f])=>{const b=document.querySelector(s).closest('.bagian'),r=b.getBoundingClientRect();scrollTo(0,r.top+scrollY+f*Math.max(0,r.height-innerHeight))}", [s, f])
    def harus(*n): d = bunyi(); assert set(n) <= set(d), (n, d); print('  ', ' '.join(f'{x}x{d.count(x)}' for x in dict.fromkeys(d)))
    S = f'[data-demo={nama}] '
    if nama == 'umum':
        ke('[data-demo=dengar]'); g.wait_for_timeout(2500); assert not bunyi(), 'bunyi sebelum klik pertama'; g.evaluate("scrollTo(0,0)")
        g.click('#atas [data-ke=karya]'); g.wait_for_timeout(700); harus('klik', 'loncat'); g.mouse.move(300, 300); g.mouse.move(700, 300); g.wait_for_timeout(200); harus('irisan'); g.click('#atas [data-ke=juara]'); g.wait_for_timeout(900); harus('piala')
        g.click('#suara'); assert g.inner_text('#suara') == 'Sound off'; g.wait_for_timeout(200); bunyi(); g.click('#atas [data-ke=karya]'); g.wait_for_timeout(600); assert not bunyi(), 'bunyi padahal dimatikan'
        g.reload(); assert g.inner_text('#suara') == 'Sound off'; g.wait_for_function("window.REKAMAN"); g.click('#suara'); g.wait_for_timeout(400); harus('klik')
    else:
        g.mouse.click(1, 400); g.wait_for_timeout(400); bunyi()
        if nama == 'robot':
            for i in range(61): ke('.bingkai', i / 60); g.wait_for_timeout(45)
            g.wait_for_timeout(300); harus('ratchet', 'lepas'); [(ke('.bingkai', 1 - i / 30), g.wait_for_timeout(45)) for i in range(31)]; g.wait_for_timeout(200); harus('pasang'); ke('#kotak', .2); g.wait_for_timeout(200); ke('#kotak', .6); g.wait_for_timeout(500); harus('kotak')
        if nama == 'dengar': ke(S); g.wait_for_timeout(6000); d = bunyi(); assert {'mik', 'ketemu', 'batuk2'} <= set(d) and not {'kotak', 'lepas', 'ratchet'} & set(d), d
        if nama == 'iris': ke(S); g.wait_for_timeout(4000); harus('irisan', 'pindai', 'pasang'); g.fill(S + 'input', '4'); g.wait_for_timeout(200); harus('irisan')
        if nama == 'otak': ke(S); g.wait_for_timeout(500); g.click(S + '[data-g=right]'); g.wait_for_timeout(1300); harus('klik', 'pena')
        if nama == 'bendung':
            ke(S); g.wait_for_timeout(1500); harus('air'); [(g.click(S + '[data-tambah]'), g.wait_for_timeout(350)) for _ in range(9)]; g.wait_for_timeout(3500); d = bunyi(); assert {'alarm'} <= set(d) and any(x.startswith('cebur') for x in d), d; print('  ', {x: d.count(x) for x in d}); g.click(S + '[data-buka]'); g.wait_for_timeout(2500); harus('pintu')
        if nama == 'rencana': ke(S); g.wait_for_timeout(9000); harus('kartu', 'motor', 'taruh')
    assert not galat, galat; r = g.evaluate("""()=>rekam.map(k=>{const n=k.reduce((a,x)=>a+x.length,0),y=new Int16Array(n);let i=0;for(const x of k)for(const v of x)y[i++]=Math.max(-1,Math.min(1,v))*32767;let s='';const u=new Uint8Array(y.buffer);for(let j=0;j<u.length;j+=32768)s+=String.fromCharCode(...u.subarray(j,j+32768));return btoa(s)})""")
    L = np.stack([np.frombuffer(base64.b64decode(x), np.int16) for x in r], 1); w = wave.open(str(O / f'suara_{nama}.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(g.evaluate("new AudioContext().sampleRate")); w.writeframes(L.tobytes()); w.close()
    x = L / 32767; k = np.abs(x).max(); assert 0 < k < .99, k; print('LULUS', nama, f'puncak {20 * np.log10(k):.1f} dBFS, {len(x) / 44100:.1f} s'); b.close()
