import { siapkan, ukuran, tampilkan } from './alat.js';
import dengar from './dengar.js'; import iris from './iris.js'; import otak from './otak.js'; import bendung from './bendung.js'; import rencana from './rencana.js'; import { bunyi, bisu, diamkan } from './suara.js';
const DEMO = { dengar, iris, otak, bendung, rencana }, akar = document.documentElement, B = [...document.querySelectorAll('.bagian')], atas = document.getElementById('atas'), siap = new Map(), jepit = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)); let gl = true, sempit = false;
akar.classList.add('main'); try { siapkan(); } catch { gl = false; }   // tanpa WebGL gambar diam tetap tampil

// Warna latar melebur dari satu bagian ke bagian berikutnya
const warna = B.map(b => [...b.querySelectorAll('.slide')].filter(s => !s.classList.contains('bersama')).map(s => ({ w: getComputedStyle(s).getPropertyValue('--bg').trim(), gelap: s.classList.contains('gelap') })));
const kemajuan = b => { const r = b.getBoundingClientRect(); return jepit(-r.top / Math.max(1, r.height - innerHeight)); }, halus = t => t * t * (3 - 2 * t);

// Robot terurai mengikuti scroll: 25 gambar berurutan
const F = [], kan = document.querySelector('.bingkai'), g2 = kan.getContext('2d'); let terpasang = -1, tampak = false;
function bingkai(f) { const i = Math.round(f), q = F[i]; if (i === terpasang || !q?.complete || !q.naturalWidth) return; if (terpasang >= 0 && tampak) bunyi(i === 24 ? 'lepas' : i === 0 ? 'pasang' : 'ratchet', { kuat: i % 24 ? .3 : .6, laju: .85 + i * .016, jeda: .055 }); terpasang = i; g2.clearRect(0, 0, 1408, 792); g2.drawImage(q, 0, 0, 1408, 792); }
const muat = () => { if (!F.length) for (let i = 0; i < 25; i++) { F[i] = new Image(); F[i].onload = () => { kan.closest('.bagian').classList.add('adagambar'); terpasang = -1; gulir(); }; F[i].src = `gambar/bongkar/${String(i).padStart(2, '0')}.webp`; } };

function gulir() {
  const h = innerHeight; let i = B.findIndex(b => b.getBoundingClientRect().bottom > h * .5); if (i < 0) i = B.length - 1; const r = B[i].getBoundingClientRect();
  let a = warna[i][0], p = 0, b = a; const w = warna[i];
  if (w[1]) { b = w[1]; p = halus(sempit ? jepit((h * .8 - B[i].querySelector('.babak2').getBoundingClientRect().top) / (h * .6)) : jepit((kemajuan(B[i]) - .22) / .2)); }
  const dalam = p > .5 ? b : a; if (r.bottom < h && B[i + 1]) { a = w[1] || w[0]; b = warna[i + 1][0]; p = halus(jepit((h * .8 - r.bottom) / (h * .6))); } else if (r.top > 0 && i) { const q = warna[i - 1]; b = w[0]; a = q[1] || q[0]; p = halus(jepit((h * .8 - r.top) / (h * .6))); }
  akar.style.setProperty('--latar', p <= 0 ? a.w : p >= 1 ? b.w : `color-mix(in oklab, ${b.w} ${(p * 100).toFixed(1)}%, ${a.w})`); atas.classList.toggle('terang', (r.bottom < h || r.top > 0 ? (p > .5 ? b : a) : dalam).gelap);
  for (const x of B) {
    const q = x.getBoundingClientRect(), dekat = q.top < h * 1.6 && q.bottom > -h * .6; if (!dekat) continue; const masuk = q.top < h * .62 && q.bottom > h * .38; if (masuk && !x.classList.contains('terlihat')) { x.classList.add('terlihat'); if (x.querySelector('#juara')) bunyi('piala', { kuat: .5, pan: .4 }); }
    if (!sempit) x.style.setProperty('--o', x.classList.contains('lengket') ? jepit(Math.min((h - q.top) / (h * .55), q.bottom / (h * .55)) * 1.35 - .35) : jepit(1.28 - Math.abs((q.top + q.bottom) / 2 - h / 2) / h * 1.55));
    if (x.classList.contains('lengket') && !sempit) { const k = kemajuan(x); if (x.classList.contains('lanjut') !== k > .3) { x.classList.toggle('lanjut'); if (masuk && x.querySelector('#kotak')) bunyi('kotak', { kuat: .7, laju: k > .3 ? 1 : .85 }); } if (x.querySelector('.bingkai')) { tampak = masuk; muat(); x.style.setProperty('--m', 1 - halus(jepit((k - .16) / .24))); bingkai(24 * halus(jepit((k - .32) / .46))); x.classList.toggle('terurai', k > .74); } }
    const s = x.querySelector('[data-demo]'); if (s && gl) { const d = s.dataset.demo; if (!siap.has(d)) { siap.set(d, DEMO[d](s)); s.classList.add('hidup'); } const y = siap.get(d); if (masuk && !y.mulai) { y.mulai = 1; y.masuk?.(); } }
  }
  if (gl) for (const [n, d] of siap) { const q = document.querySelector(`[data-demo=${n}]`).getBoundingClientRect(); tampilkan(d, q.top < h && q.bottom > 0); }
}
function pas() { sempit = innerWidth < 760; akar.classList.toggle('sempit', sempit); const k = sempit ? innerWidth / 1280 * 1.6 : Math.min(innerWidth / 1280, innerHeight / 720); akar.style.setProperty('--k', k); if (gl) ukuran(k, sempit); for (const d of siap.values()) d.arahkan(); gulir(); }
let antre; addEventListener('scroll', () => { antre ??= requestAnimationFrame(() => { antre = null; gulir(); }); }, { passive: true }); addEventListener('resize', pas); addEventListener('load', pas); pas();
document.querySelectorAll('[data-ke]').forEach(b => { b.onclick = e => { e.preventDefault(); document.getElementById(b.dataset.ke).closest('.bagian').scrollIntoView(); bunyi('loncat', { kuat: .5 }); }; });

// Suara: klik untuk semua tombol dan tautan, detik halus saat kursor lewat kartu
document.addEventListener('click', e => { if (e.target.closest('button,a')) bunyi('klik', { kuat: .45 }); });
document.querySelectorAll('.kecil,.mosaik button').forEach((x, i) => x.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') bunyi('irisan', { kuat: .16, laju: .9 + i % 6 * .06 }); }));
const saklar = document.getElementById('suara'), tulis = () => { saklar.textContent = bisu() ? 'Sound off' : 'Sound on'; saklar.setAttribute('aria-pressed', !bisu()); }; saklar.onclick = () => { diamkan(!bisu()); tulis(); }; tulis();
addEventListener('load', () => { document.head.append(Object.assign(document.createElement('script'), { src: 'rekaman.js' })); });
