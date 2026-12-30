// TB-Vector: orang batuk, gelombangnya sampai ke empat mikrofon pada waktu berbeda, selisihnya jadi arah.
import { T, W, panggung, lempeng, kotak, silinder, bola, tanaman, batang, bahan, tembus, tombol, campur, jepit, halus, tenang } from './alat.js'; import { bunyi } from './suara.js';
const L = .2, M = [-2.35, -1.55], JARI = .032, SUARA = 343, LANGKAH = 1 / 64000;   // susunan mikrofon 64 mm, 16 kHz dengan sisipan 4x
export function hitung(benar, acak = Math.random) {   // arah datang dari selisih waktu tiba, kuadrat terkecil
  const mik = [45, 135, 225, 315].map(a => [JARI * Math.cos(a * Math.PI / 180), JARI * Math.sin(a * Math.PI / 180)]), u = [Math.cos(benar), Math.sin(benar)];
  const t = mik.map(p => Math.round((-(p[0] * u[0] + p[1] * u[1]) / SUARA + (acak() - .5) * LANGKAH) / LANGKAH) * LANGKAH), r = t.reduce((a, b) => a + b) / 4;
  const v = [0, 1].map(k => -mik.reduce((s, p, i) => s + p[k] * (t[i] - r), 0)); return { arah: Math.atan2(v[1], v[0]), tiba: t.map(x => (x - Math.min(...t)) * 1e6) };
}
export default function (slide) {
  const d = panggung(slide, { az: -32, el: 33, pusat: [0, 0, .6], lebar: 14.6, geser: [-.17, .02] }), A = d.akar, orang = [];
  A.add(lempeng([0, 0, .1], 7.4, 5.4, .2, W.putih), tanaman(3.15, .75, L, 1.25), tanaman(-2.9, 2.1, L, 1.25));
  [[.55, [0, 1, 1, 1]], [1.95, [1, 1, 0, 1]]].forEach(([y, isi], b) => {
    A.add(kotak([.55, y, L + .36], [4.6, .55, .1], W.kuning, .04), kotak([.55, y + .27, L + .78], [4.6, .07, .5], W.kuning, .03)); for (const x of [-1.5, .55, 2.6]) A.add(kotak([x, y, L + .16], [.08, .45, .32], W.tua));
    isi.forEach((ada, i) => {
      if (!ada) return; const warna = [W.putih, W.biru, W.putih, W.merahmuda, W.putih, W.ungu, W.putih, W.biru][i + 4 * b], m = bahan(warna), g = new T.Group(), badan = new T.Group(); g.position.set(-1.2 + i * 1.17, y, L);
      badan.add(bola([0, 0, .78], .235, m, [1, .82, 1.5]), bola([0, 0, 1.36], .185, m)); g.add(badan); for (const s of [-.1, .1]) g.add(silinder([s, -.2, .44], .085, .42, m, [90, 0, 0]), silinder([s, -.4, .22], .075, .44, m));
      g.traverse(o => { o.userData.orang = g; }); Object.assign(g.userData, { m, warna: new T.Color(warna), badan }); orang.push(g); A.add(g);
    });
  });
  A.add(silinder([...M, L + .03], .3, .06, W.hitam), silinder([...M, L + .75], .03, 1.45, W.tua), silinder([...M, L + 1.52], .36, .11, W.hitam));
  const mik = [45, 135, 225, 315].map(a => { const o = silinder([M[0] + .24 * Math.cos(a * Math.PI / 180), M[1] + .24 * Math.sin(a * Math.PI / 180), L + 1.585], .05, .03, bahan(W.putih, { emissive: W.merah, emissiveIntensity: 0 })); A.add(o); return o; });
  const cincin = new T.Mesh(new T.RingGeometry(.94, .96, 96), new T.MeshBasicMaterial({ color: W.tua })); cincin.position.set(...M, L + .008); A.add(cincin);
  for (let i = 0; i < 24; i++) { const a = i * Math.PI / 12, r = i % 6 ? .9 : .82; A.add(batang([M[0] + r * Math.cos(a), M[1] + r * Math.sin(a), L + .01], [M[0] + .95 * Math.cos(a), M[1] + .95 * Math.sin(a), L + .01], .007, W.tua)); }
  const sinar = new T.Mesh(new T.CircleGeometry(1, 24, -.19, .38), tembus(W.merah, 0)); sinar.position.set(...M, L + .012); A.add(sinar);
  const ombak = [0, 1, 2].map(() => { const o = new T.Mesh(new T.RingGeometry(.985, 1, 96), tembus(W.merah, 0)); A.add(o); return o; });
  const q = tombol(slide, `<div class="kotakdata"><div class="mik">${[1, 2, 3, 4].map(i => `<span>Mic ${i}<i></i><em>·</em></span>`).join('')}</div><p class="hasil">Click a person to make them cough.</p></div>`), baris = [...slide.querySelectorAll('.mik span')], hasil = q('.hasil');
  let kini, t = 0, h, jarak, dari = 0, tujuan = 0;
  function batuk(g) {
    kini = g; t = 0; const no = orang.indexOf(g); bunyi('batuk' + (1 + no % 3), { kuat: .8, laju: .92 + no * .035, pan: g.position.x * .22, jeda: .2, acak: .02 }); const dx = g.position.x - M[0], dy = g.position.y - M[1]; jarak = Math.hypot(dx, dy); g.userData.benar = Math.atan2(dy, dx); h = hitung(g.userData.benar); dari = tujuan; tujuan = h.arah;
    baris.forEach(b => { b.children[0].style.width = 0; b.children[1].textContent = '·'; }); hasil.textContent = 'Listening…';
  }
  Object.assign(d, { sasaran: () => orang, klik: k => batuk(k.object.userData.orang), masuk() { if (!kini) setTimeout(() => kini || batuk(orang[1]), tenang ? 0 : 900); },
    tiap(dt) {
      if (!kini) return; t += dt; const tiba = jarak / 3.2, D = x => x * 180 / Math.PI;
      for (const g of orang) { const n = g === kini, u = g.userData; u.m.color.lerp(n ? new T.Color(W.merah) : u.warna, .15); u.badan.rotation.x = n && t < 1 ? Math.sin(t * 18) * .16 * (1 - t) : 0; }
      ombak.forEach((o, i) => { const r = Math.max(.01, (t - i * .28) * 3.2); o.position.set(kini.position.x, kini.position.y, L + 1.4); o.scale.setScalar(r); o.material.opacity = r > .02 ? Math.max(0, .75 - r / (jarak + 1.2)) : 0; });
      const urut = [...h.tiba].map((x, i) => [x, i]).sort((a, b) => a[0] - b[0]);
      urut.forEach(([us, i], k) => { const p = jepit((t - tiba - k * .16) / .2, 0, 1); mik[i].material.emissiveIntensity = p * (t < tiba + 3 ? 2.2 : .6); if (p > 0 && baris[i].children[1].textContent === '·') { baris[i].children[0].style.width = 6 + us / 190 * 74 + 'px'; baris[i].children[1].textContent = `+${Math.round(us)} µs`; bunyi('mik', { kuat: .4, laju: 1 + k * .12, pan: -.5, acak: 0 }); } });
      const p = halus(jepit((t - tiba - .8) / .7, 0, 1)); let b = tujuan - dari; b -= 2 * Math.PI * Math.round(b / (2 * Math.PI)); sinar.rotation.z = dari + b * p; sinar.scale.setScalar(campur(sinar.scale.x, jarak + .3, .1)); sinar.material.opacity = t > tiba + .7 ? .42 : sinar.material.opacity * .9;
      if (p === 1 && hasil.textContent === 'Listening…') bunyi('ketemu', { kuat: .5, acak: 0, pan: kini.position.x * .15 }), hasil.innerHTML = `Heard from <b>${Math.round(D(h.arah))}°</b>. Real angle ${Math.round(D(kini.userData.benar))}°.`;
    } }); return d;
}
