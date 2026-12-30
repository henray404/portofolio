// World model: robot membayangkan banyak jalur, membuang yang menabrak, lalu menjalankan yang terbaik.
import { T, W, panggung, lempeng, kotak, silinder, batang, bahan, tombol, campur, jepit, halus, tenang } from './alat.js'; import { bunyi, dengung } from './suara.js';
const L = .2, HALANG = [[.15, -.35, .62], [1.75, -1.35, .62]], RUANG = [-3.15, 3.15, -2.15, .72], JUMLAH = 40;
const bez = (p, t) => { const u = 1 - t; return [0, 1].map(k => u ** 3 * p[0][k] + 3 * u * u * t * p[1][k] + 3 * u * t * t * p[2][k] + t ** 3 * p[3][k]); };
export function rencanakan(a, b, acak = Math.random) {   // tembakan acak: jalur Bezier dinilai dari panjang dan tabrakan
  const j = Array.from({ length: JUMLAH }, (_, i) => { const s = i ? 2.6 : 0, c = f => [a[0] + (b[0] - a[0]) * f + (acak() - .5) * s, a[1] + (b[1] - a[1]) * f + (acak() - .5) * s], p = [a, c(.33), c(.67), b], t = Array.from({ length: 33 }, (_, k) => bez(p, k / 32)); let n = 0; for (let k = 1; k < 33; k++) n += Math.hypot(t[k][0] - t[k - 1][0], t[k][1] - t[k - 1][1]); const nabrak = t.slice(2).some(([x, y]) => HALANG.some(([u, v, r]) => Math.hypot(x - u, y - v) < r) || x < RUANG[0] || x > RUANG[1] || y < RUANG[2] || y > RUANG[3]); return { t, n, nabrak }; });
  const lolos = j.filter(x => !x.nabrak).sort((x, y) => x.n - y.n); return { semua: j, pilih: lolos[0], gagal: j.length - lolos.length };
}
export default function (slide) {
  const d = panggung(slide, { az: -28, el: 30, pusat: [0, .1, 1.05], lebar: 16.4, geser: [-.19, .05] }), A = d.akar; let bibit = 5; const acak = () => (bibit = bibit * 16807 % 2147483647) / 2147483647;
  const lantai = lempeng([0, 0, .1], 7.6, 5.4, .2, W.putih); A.add(lantai);
  for (const [x, n] of [[-3.3, 3], [.95, 2]]) { for (let i = 0; i <= n; i++) for (const s of [-.38, .38]) A.add(kotak([x + i * 1.25, 1.75 + s, L + 1.35], [.07, .07, 2.7], W.biru, .01)); for (const z of [.35, 1.15, 1.95]) { A.add(kotak([x + n * .625, 1.75, L + z], [n * 1.25 + .07, .86, .07], W.jingga, .015)); for (let i = 0; i < n; i++) for (let a = x + .12 + i * 1.25; a < x + (i + 1) * 1.25 - .32;) { const w = .26 + acak() * .24, h = .26 + acak() * .32; if (a + w > x + (i + 1) * 1.25 - .06) break; if (acak() < .86) A.add(kotak([a + w / 2, 1.75, L + z + .035 + h / 2], [w - .03, .6, h], [W.kardus, W.kardus, W.putih, W.kuning, W.merahmuda][Math.floor(acak() * 5)], .025)); a += w; } } }
  for (const [x, y] of HALANG) A.add(kotak([x, y, L + .05], [.8, .8, .1], W.kardus), kotak([x - .12, y + .05, L + .3], [.46, .6, .4], W.kuning, .03), kotak([x + .22, y - .1, L + .24], [.28, .42, .28], W.merahmuda, .03), kotak([x - .08, y, L + .64], [.4, .4, .28], W.kardus, .03));
  function robot(warna, kotakMerah, bayang = true) {
    const g = new T.Group(), m = w => warna || w, ke = [[.28, 0, .66]]; let s = 0; g.add(kotak([0, 0, .3], [1.15, .78, .3], m(W.putih), .08), kotak([0, 0, .47], [.95, .62, .06], m(W.hitam)), silinder([.28, 0, .56], .15, .16, m(W.tua))); for (const x of [-.38, .38]) for (const y of [-.33, .33]) g.add(silinder([x, y, .13], .13, .13, m(W.hitam), [90, 0, 0]));
    [[.62, 12], [.56, 55], [.34, 45]].forEach(([p, a], i) => { s += a * Math.PI / 180; const c = ke.at(-1), b = [c[0] + Math.sin(s) * p, 0, c[2] + Math.cos(s) * p]; g.add(batang(c, b, .088 - i * .012, m(W.putih)), silinder(b, .115 - i * .012, .25 - i * .03, m(W.tua), [90, 0, 0])); ke.push(b); });
    const e = ke.at(-1); g.add(kotak([e[0] + Math.sin(s) * .27, 0, e[2] + Math.cos(s) * .27], [.3, .3, .3], kotakMerah, .03)); g.traverse(o => { o.castShadow &&= bayang; }); g.position.z = L; A.add(g); return g;
  }
  const R = robot(null, W.merah), hantu = [['#b4babf', '#e98a80'], ['#ccd0d4', '#edbdb7'], ['#dfe2e4', '#f2d6d2']].map(([a, b]) => { const g = robot(bahan(a, { roughness: .9 }), bahan(b, { roughness: .9 }), false); g.visible = false; return g; }); R.position.set(-2.35, -1.2, L);
  const jalur = [], titik = Array.from({ length: 30 }, () => { const o = silinder([0, 0, L + .01], .04, .014, W.merah); o.visible = false; A.add(o); return o; }), wBaik = new T.MeshBasicMaterial({ color: '#7d5cf5' }), wBuruk = new T.MeshBasicMaterial({ color: '#c3c7cc' });
  const q = tombol(slide, `<div class="kotakdata"><p class="hasil">Click the floor to send the robot there.</p></div>`), hasil = q('.hasil'); let t = 0, r, arah = 0;
  const pasang = (g, f) => { const i = jepit(f * 32, 0, 31.99), k = Math.floor(i), a = r.pilih.t[k], b = r.pilih.t[k + 1], z = Math.atan2(b[1] - a[1], b[0] - a[0]); g.position.set(campur(a[0], b[0], i - k), campur(a[1], b[1], i - k), L); return z; };
  function pergi(x, y) {
    if (r && t < 99) return; const b = [jepit(x, RUANG[0] + .3, RUANG[1] - .3), jepit(y, RUANG[2] + .2, RUANG[3] - .1)]; if (HALANG.some(([u, v, s]) => Math.hypot(b[0] - u, b[1] - v) < s + .1)) { bunyi('tolak', { kuat: .7 }); hasil.textContent = 'Something is standing there. Pick a free spot.'; return; }
    const n = rencanakan([R.position.x, R.position.y], b); if (!n.pilih) { bunyi('tolak', { kuat: .7 }); hasil.textContent = 'Every imagined path hit something. Try another spot.'; return; }
    r = n; t = 0; bunyi('kartu', { kuat: .5, acak: 0 }); hasil.textContent = 'Imagining…'; jalur.splice(0).forEach(o => { A.remove(o); o.geometry.dispose(); }); r.semua.forEach(j => { const o = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(j.t.map(p => new T.Vector3(...p, L + .02))), 32, .013, 5), j.nabrak ? wBuruk : wBaik); o.visible = false; A.add(o); jalur.push(o); });
  }
  return Object.assign(d, { sasaran: () => [lantai], klik(h) { const p = A.worldToLocal(h.point.clone()); pergi(p.x, p.y); }, masuk() { if (!r) setTimeout(() => r || pergi(2.5, .2), tenang ? 0 : 900); }, tiap(dt) {
    if (!r || t >= 99) return; t += dt; const lama = r.pilih.n / 1.5, jalan = jepit((t - 2.6) / lama, 0, 1);
    jalur.forEach((o, i) => { o.visible = t > i * .035 && t < 2.2; }); if (t > 1.6 && hasil.textContent === 'Imagining…') hasil.innerHTML = `Imagined <b>${JUMLAH}</b> paths. <b>${r.gagal}</b> hit something. Took the shortest safe one.`;
    titik.forEach((o, i) => { const f = (i + .5) / titik.length, k = r.pilih.t[Math.round(f * 32)]; o.visible = t > 1.8 && f > jalan; o.position.x = k[0]; o.position.y = k[1]; });
    hantu.forEach((g, i) => { const f = [.4, .72, 1][i]; g.visible = t > 2 && jalan < f - .12; if (g.visible) g.rotation.z = pasang(g, f); });
    if (t > 2.6) { const cepat = 4 * jalan * (1 - jalan); dengung('motor', .1 + .16 * cepat, .7 + .5 * cepat, R.position.x * .2); const z = pasang(R, halus(jalan)); let b = z - R.rotation.z; b -= 2 * Math.PI * Math.round(b / (2 * Math.PI)); R.rotation.z += b * Math.min(1, dt * 7); if (jalan >= 1) { t = 99; bunyi('taruh', { kuat: .6, pan: R.position.x * .2 }); } }
  } });
}
