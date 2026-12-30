// EEG: daya irama mu di kulit kepala. Menggerakkan tangan menurunkan daya di sisi otak yang berlawanan (ERD).
import { T, W, panggung, silinder, bola, batang, kotak, bahan, tombol, campur } from './alat.js'; import { bunyi } from './suara.js';
const R = 2, K = R * .82, C3 = [-.5 * K, 0], C4 = [.5 * K, 0], DALAM = [[...C3, .85, .36], [...C4, .85, .36], [-.35, -1.1, .4, .42], [.45, -1.15, .34, .4], [0, .9, .16, .5]];
const TITIK = [[-.31, .95], [.31, .95], [-.81, .59], [-.4, .5], [0, .5], [.4, .5], [.81, .59], [-1, 0], [-.5, 0], [0, 0], [.5, 0], [1, 0], [-.81, -.59], [-.4, -.5], [0, -.5], [.4, -.5], [.81, -.59], [-.31, -.95], [.31, -.95]];
export default function (slide) {
  const d = panggung(slide, { az: -24, el: 36, pusat: [0, 0, .5], lebar: 9.4, geser: [-.2, .02] }), A = d.akar, daya = [1, 1], tuju = [1, 1]; let t = 0;
  A.add(silinder([0, 0, .16], R + .16, .32, W.putih)); for (const s of [-1, 1]) A.add(kotak([s * (R + .2), 0, .16], [.22, .8, .3], W.putih, .1)); const hid = silinder([0, R + .2, .16], .34, .3, W.putih); hid.geometry = new T.CylinderGeometry(.34, .34, .3, 3).rotateX(Math.PI / 2); A.add(hid);
  const tinggi = (x, y) => { let z = 0; DALAM.forEach(([a, b, h, s], i) => { const g = 1 + .07 * Math.sin(t * (1.7 + i * .6) + i * 2); z += h * (i < 2 ? daya[i] : 1) * g * Math.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * s * s)); }); return .36 + z * Math.max(0, 1 - (Math.hypot(x, y) / R) ** 6); };
  const nr = 60, na = 144, g = new T.BufferGeometry(), p = new Float32Array((nr + 1) * na * 3), ix = []; for (let i = 0; i <= nr; i++) for (let j = 0; j < na; j++) { const r = R * i / nr, a = j / na * 2 * Math.PI, n = 3 * (i * na + j); p[n] = r * Math.cos(a); p[n + 1] = r * Math.sin(a); if (i < nr) { const q = i * na + j, s = i * na + (j + 1) % na; ix.push(q, q + na, s + na, q, s + na, s); } }
  g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setIndex(ix); const m = bahan('#ffffff', { roughness: .5 });
  m.onBeforeCompile = s => {   // warna bertingkat seperti peta topografi EEG
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying float vT;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvT = position.z;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vT;\nvec3 tangga(float x){vec3 c[8];c[0]=vec3(.03,.13,.85);c[1]=vec3(.02,.38,.9);c[2]=vec3(.03,.66,.68);c[3]=vec3(.12,.68,.28);c[4]=vec3(.62,.78,.06);c[5]=vec3(1.,.62,.02);c[6]=vec3(1.,.3,.02);c[7]=vec3(.8,.03,.01);float k=clamp(x*8.,0.,7.999),f=floor(k),w=fwidth(k);int i=int(f);vec3 a=c[i];vec3 b=c[min(i+1,7)];return mix(a,b,smoothstep(1.-w,1.,fract(k)));}').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb = tangga(pow(max(0.,(vT-.37)/.93),.8));');
  };
  const muka = new T.Mesh(g, m); muka.castShadow = muka.receiveShadow = true; A.add(muka);
  const jarum = TITIK.map(([x, y], i) => { const o = new T.Group(); o.add(batang([0, 0, 0], [0, 0, .42], .016, W.tua), bola([0, 0, .46], .085, i === 8 || i === 10 ? bahan(W.putih) : W.hitam)); o.position.set(x * K, y * K, 0); A.add(o); return o; });
  const q = tombol(slide, `<canvas class="gelombang" width="680" height="150"></canvas><div class="pilihan"><button data-g="rest" class="pilih">Rest</button><button data-g="left">Move left hand</button><button data-g="right">Move right hand</button></div>`), c = slide.querySelector('.gelombang').getContext('2d'), jejak = [[], []];
  slide.querySelectorAll('[data-g]').forEach(b => { b.onclick = () => { bunyi('pena', { kuat: .6, pan: { left: .5, right: -.5 }[b.dataset.g] ?? 0, laju: b.dataset.g === 'rest' ? .9 : 1.1 }); slide.querySelectorAll('[data-g]').forEach(x => x.classList.toggle('pilih', x === b)); tuju[0] = b.dataset.g === 'right' ? .22 : 1; tuju[1] = b.dataset.g === 'left' ? .22 : 1; }; });
  return Object.assign(d, { tiap(dt) {
    t += dt; for (const i of [0, 1]) daya[i] = campur(daya[i], tuju[i], 1 - Math.exp(-dt * 4));
    for (let n = 0; n < p.length; n += 3) p[n + 2] = tinggi(p[n], p[n + 1]); g.attributes.position.needsUpdate = true; g.computeVertexNormals(); jarum.forEach(o => { o.position.z = tinggi(o.position.x, o.position.y); });
    c.clearRect(0, 0, 680, 150); c.lineWidth = 3; c.strokeStyle = c.fillStyle = '#14171b'; c.font = '600 22px Archivo, sans-serif';
    [0, 1].forEach(i => { const a = daya[i] * (.75 + .25 * Math.sin(t * 1.3 + i * 2)); jejak[i].push(Math.sin(t * 2 * Math.PI * 2.4 + i) * a * 24 + Math.sin(t * 31 + i * 3) * 2.5 + Math.sin(t * 47) * 2); if (jejak[i].length > 200) jejak[i].shift(); c.fillText(['C3', 'C4'][i], 0, 46 + i * 72); c.beginPath(); jejak[i].forEach((y, k) => c.lineTo(48 + k * 3.15, 38 + i * 72 + y)); c.stroke(); });
  } });
}
