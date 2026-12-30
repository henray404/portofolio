// X-ray ke CT: dua film datar, volume dibangun irisan demi irisan, lalu satu irisan bisa dipilih.
import { T, W, panggung, kotak, silinder, batang, pipa, bahan, tembus, tombol, jepit, halus, campur, tenang } from './alat.js'; import { bunyi, dengung } from './suara.js';
const N = 15, Z0 = 1.95, H = 1.25;
export function tepi(sisi, z, n = 56) {   // garis luar satu paru pada ketinggian z (-1.25 sampai 1.25)
  const t = (z / H + 1) / 2, r = Math.sqrt(Math.max(0, 1 - Math.abs(z / H) ** (z < 0 ? 3.2 : 2))), a = .62 * (1 - .52 * t ** 1.7) * r, b = .8 * (1 - .42 * t ** 1.8) * r;
  return Array.from({ length: n }, (_, i) => { const q = i / n * 2 * Math.PI, x = Math.cos(q) * a; return [sisi * .52 + x * (x * sisi > 0 ? 1 : .52), Math.sin(q) * b]; });
}
function potongan(sisi, z0, z1, m) {
  const a = tepi(sisi, z0), b = tepi(sisi, z1), v = [], n = a.length, rata = p => p.reduce((s, q) => [s[0] + q[0] / n, s[1] + q[1] / n], [0, 0]), ca = rata(a), cb = rata(b);
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; v.push(...a[i], z0, ...a[j], z0, ...b[j], z1, ...a[i], z0, ...b[j], z1, ...b[i], z1, ...cb, z1, ...b[i], z1, ...b[j], z1, ...ca, z0, ...a[j], z0, ...a[i], z0); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.computeVertexNormals(); const o = new T.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o;
}
export default function (slide) {
  const d = panggung(slide, { az: -38, el: 18, pusat: [.85, .9, 1.75], lebar: 12.6, geser: [-.2, .02] }), A = d.akar, h = 2 * H / N, iris = [];
  for (let k = 0; k < N; k++) { const g = new T.Group(), m = bahan(W.merahmuda); for (const s of [1, -1]) g.add(potongan(s, -H + k * h + .001, -H + (k + 1) * h - h * .24, m)); g.position.z = Z0; g.userData = { m, keluar: 0 }; A.add(g); iris.push(g); }
  A.add(silinder([0, .05, Z0 + 1.42], .1, .9, W.abu)); for (const s of [-1, 1]) A.add(pipa([[0, .05, Z0 + 1], [s * .12, .05, Z0 + .8], [s * .3, .05, Z0 + .62]], .07, W.abu));
  const film = bahan('#15181c', { roughness: .25 }), terang = bahan('#c9d3da', { emissive: '#8fa0ad', emissiveIntensity: .35 }), tulang = bahan('#5b646c');
  const siluet = f => { const s = new T.Shape(), kiri = [], kanan = []; for (let i = 0; i <= 30; i++) { const z = -H + i / 30 * 2 * H, [a, b] = f(z); kanan.push([b * .86, z * .86]); kiri.unshift([a * .86, z * .86]); } [...kanan, ...kiri].forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); return new T.ExtrudeGeometry(s, { depth: .02, bevelEnabled: false }).rotateX(Math.PI / 2); };
  const batas = (s, z, i) => { const v = tepi(s, z).map(p => p[i]); return [Math.min(...v), Math.max(...v)]; };
  const F1 = new T.Group(), F2 = new T.Group(); for (const F of [F1, F2]) F.add(kotak([0, 0, 0], [2.7, .07, 3.1], film, .03)); for (const s of [1, -1]) { const o = new T.Mesh(siluet(z => batas(s, z, 0)), terang); o.position.y = -.04; F1.add(o); } const o2 = new T.Mesh(siluet(z => batas(1, z, 1)), terang); o2.position.y = -.04; F2.add(o2);
  for (let i = 0; i < 9; i++) F1.add(kotak([0, -.06, -1.1 + i * .28], [.17, .04, .2], tulang, .02)); for (let i = 0; i < 6; i++) for (const s of [-1, 1]) F1.add(pipa(Array.from({ length: 9 }, (_, k) => [s * (.1 + 1.02 * Math.sin(k / 8 * Math.PI / 2)), -.075, .82 - i * .3 + .1 * Math.sin(k / 8 * Math.PI) - .34 * (k / 8) ** 2]), .018, tulang));
  F1.position.set(0, 2.75, Z0 - .1); F2.position.set(2.95, 0, Z0 - .1); F2.rotation.z = -Math.PI / 2; A.add(F1, F2);
  const X = 1.32, Y = 1, Z = 1.42; for (const s of [-1, 1]) for (const u of [-1, 1]) A.add(batang([-X, s * Y, u * Z + Z0], [X, s * Y, u * Z + Z0], .009, '#aab3ff'), batang([s * X, -Y, u * Z + Z0], [s * X, Y, u * Z + Z0], .009, '#aab3ff'), batang([s * X, u * Y, -Z + Z0], [s * X, u * Y, Z + Z0], .009, '#aab3ff'));
  const pindai = new T.Mesh(new T.PlaneGeometry(2 * X, 2 * Y), tembus(W.kuning, .35)); A.add(pindai);
  const sorot = [[[-1.2, 2.7], [1.2, 2.7], [X, Y], [-X, Y]], [[2.9, -1.2], [2.9, 1.2], [X, Y], [X, -Y]]].map(p => { const o = new T.Mesh(new T.ShapeGeometry(new T.Shape(p.map(q => new T.Vector2(...q)))), tembus(W.kuning, .16)); A.add(o); return o; });
  const q = tombol(slide, `<canvas class="ct" width="320" height="240"></canvas><div class="geser"><label>Slice <b>9</b> of ${N}<input type="range" min="1" max="${N}" value="9"></label><button data-ulang>Rebuild</button></div>`), c = slide.querySelector('.ct').getContext('2d'), masukan = q('input');
  let pilih = 8, t = tenang ? 99 : 0, jadi = N;
  function lukis() {   // penampang yang dipilih, digambar seperti jendela CT
    c.fillStyle = '#0b0d10'; c.fillRect(0, 0, 320, 240); c.save(); c.translate(160, 122); c.scale(98, -98); c.fillStyle = '#8b939a'; c.beginPath(); c.ellipse(0, 0, 1.5, 1.08, 0, 0, 7); c.fill(); c.fillStyle = '#b7bec4'; c.beginPath(); c.ellipse(0, -.05, 1.34, .93, 0, 0, 7); c.fill();
    for (const s of [1, -1]) { c.beginPath(); tepi(s, -H + (pilih + .4) * h).forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.closePath(); c.fillStyle = '#14171b'; c.fill(); c.strokeStyle = '#e6eaed'; c.lineWidth = .02; c.stroke(); } c.fillStyle = '#f4f6f7'; c.beginPath(); c.arc(0, -.86, .15, 0, 7); c.fill(); c.restore();
  }
  masukan.oninput = () => { bunyi('irisan', { kuat: .5, laju: .8 + masukan.value * .03 }); pilih = +masukan.value - 1; q('b').textContent = pilih + 1; t = 99; lukis(); }; q('[data-ulang]').onclick = () => { t = 0; }; lukis();
  return Object.assign(d, { masuk() { if (t < 99) t = 0; }, tiap(dt) {
    t += dt; const maju = (t - .5) / .15, sibuk = maju < N, lapis = jepit(Math.floor(maju), 0, N); if (sibuk && t > .3) dengung('pindai', .3, .9 + lapis * .02); if (lapis > jadi) bunyi(lapis === N ? 'pasang' : 'irisan', { kuat: lapis === N ? .5 : .35, laju: .8 + lapis * .03 }); jadi = lapis;
    iris.forEach((g, k) => { const p = halus(jepit(maju - k, 0, 1)), u = g.userData; g.visible = p > 0; g.scale.setScalar(Math.max(.01, p)); g.position.z = Z0 * p + (Z0 - H + k * h) * (1 - p); const ya = !sibuk && k === pilih; u.keluar = campur(u.keluar, ya ? 1 : 0, .12); g.position.y = -u.keluar * 1.15; u.m.color.lerp(new T.Color(ya ? W.kuning : W.merahmuda), .15); });
    const z = Z0 - H + jepit(maju, 0, N) * h; pindai.visible = sibuk && t > .3; pindai.position.z = z; sorot.forEach(o => { o.visible = pindai.visible; o.position.z = z; });
  } });
}
