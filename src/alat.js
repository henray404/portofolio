// Alat bersama demo 3D. Koordinat sama dengan skrip Blender di ilustrasi/: X kanan, Y ke belakang, Z ke atas.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
export { T };
export const W = { putih: '#edeeef', abu: '#b9bec3', tua: '#4a5058', hitam: '#16191d', merah: '#e0301e', air: '#1e8fe8', kuning: '#ffc21f', biru: '#2f62f0', hijau: '#2fae66', jingga: '#ff7a2b', merahmuda: '#ff8e9b', kardus: '#dda468', ungu: '#7d5cf5' };
export const rad = T.MathUtils.degToRad, campur = T.MathUtils.lerp, jepit = T.MathUtils.clamp, halus = t => t * t * (3 - 2 * t);
export const tenang = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const bahan = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: .55, ...o });
export const tembus = (color, opacity) => new T.MeshBasicMaterial({ color, transparent: true, opacity, side: T.DoubleSide, depthWrite: false });
const tetap = {}; const mat = m => typeof m === 'string' ? (tetap[m] ??= bahan(m)) : m;

function taruh(g, m, [x, y, z] = [0, 0, 0], rot, bayang = true) {
  const o = new T.Mesh(g, mat(m)); o.position.set(x, y, z);
  if (rot) { o.rotation.order = 'ZYX'; o.rotation.set(...rot.map(rad)); }
  o.castShadow = o.receiveShadow = bayang; return o;
}
export const kotak = (p, [x, y, z], m, r = .02, rot) => taruh(new RoundedBoxGeometry(x, y, z, 3, Math.min(r, Math.min(x, y, z) * .45)), m, p, rot);
export const silinder = (p, r, h, m, rot, r2 = r) => taruh(new T.CylinderGeometry(r2, r, h, 48).rotateX(Math.PI / 2), m, p, rot);
export const bola = (p, r, m, s = [1, 1, 1]) => { const o = taruh(new T.SphereGeometry(r, 32, 24), m, p); o.scale.set(...s); return o; };
export const batang = (a, b, r, m) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), o = taruh(new T.CylinderGeometry(r, r, A.distanceTo(B), 12), m, A.clone().add(B).multiplyScalar(.5).toArray()); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), B.sub(A).normalize()); return o; };
export const pipa = (t, r, m, n = 40) => taruh(new T.TubeGeometry(new T.CatmullRomCurve3(t.map(p => new T.Vector3(...p))), n, r, 8), m);
export function lempeng(p, x, y, t, m, s = .5) {
  const b = new T.Shape(), a = x / 2, c = y / 2; b.absarc(a - s, c - s, s, 0, Math.PI / 2); b.absarc(-a + s, c - s, s, Math.PI / 2, Math.PI); b.absarc(-a + s, -c + s, s, Math.PI, 1.5 * Math.PI); b.absarc(a - s, -c + s, s, 1.5 * Math.PI, 2 * Math.PI);
  return taruh(new T.ExtrudeGeometry(b, { depth: t - .04, bevelSize: .02, bevelThickness: .02, bevelSegments: 3, curveSegments: 16 }).translate(0, 0, -t / 2 + .02), m, p);
}
export const tanaman = (x, y, z, s) => { const g = new T.Group(); g.add(silinder([x, y, z + .16 * s], .15 * s, .32 * s, W.jingga, null, .2 * s)); for (let i = 0; i < 9; i++) { const a = i * 2.4; g.add(bola([x + .15 * s * Math.cos(a), y + .15 * s * Math.sin(a), z + (.5 + .055 * i) * s], .15 * s, W.hijau, [.8, .8, 1.25])); } return g; };

// Satu renderer untuk semua adegan. Hasilnya disalin ke kanvas milik tiap bagian, jadi scroll tetap mulus dan dua adegan bisa tampil bersamaan.
let R, env, skala = 1, terakhir = 0; const nyala = new Set(), ray = new T.Raycaster(), v = new T.Vector2(); export let sempit = false;
export function siapkan() {
  R = new T.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' }); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.setClearColor(0, 0);
  const p = new T.PMREMGenerator(R); env = p.fromScene(new RoomEnvironment(), .04).texture;
  R.setAnimationLoop(t => { const dt = Math.min(.05, (t - terakhir) / 1000); terakhir = t; if (document.hidden) return; for (const d of nyala) { d.tiap?.(dt); R.render(d.scene, d.kamera); d.salin(); } });
}
export function ukuran(k, s) { sempit = s; skala = Math.min(2, Math.max(1, devicePixelRatio * k)); R?.setPixelRatio(skala); R?.setSize(1280, 720, false); }
export const tampilkan = (d, ya) => ya ? nyala.add(d) : nyala.delete(d);

function kendali(d, kan) {   // geser mendatar memutar adegan, klik memilih benda; geser tegak tetap untuk scroll
  let awal, geser = 0; const arah = e => { const b = kan.getBoundingClientRect(); v.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); ray.setFromCamera(v, d.kamera); return ray; };
  kan.onpointerdown = e => { awal = { x: e.clientX, y: e.clientY, az: d.putar[0], el: d.putar[1] }; geser = 0; if (e.pointerType === 'mouse') kan.setPointerCapture(e.pointerId); };
  kan.onpointermove = e => {
    if (!awal) { kan.style.cursor = d.sasaran && arah(e).intersectObjects(d.sasaran()).length ? 'pointer' : 'grab'; return; }
    const dx = e.clientX - awal.x, dy = e.clientY - awal.y; geser = Math.max(geser, Math.hypot(dx, dy)); if (geser < 6) return;
    kan.style.cursor = 'grabbing'; d.putar[0] = jepit(awal.az - dx * .25, -50, 50); if (e.pointerType === 'mouse') d.putar[1] = jepit(awal.el + dy * .15, -16, 30); d.arahkan();
  };
  kan.onpointerup = e => { if (awal && geser < 6 && d.klik) { const h = arah(e).intersectObjects(d.sasaran()); if (h.length) d.klik(h[0]); } awal = null; }; kan.onpointercancel = () => { awal = null; };
}
export function panggung(slide, { az, el, pusat, lebar, geser }) {
  const scene = new T.Scene(), akar = new T.Group(); akar.rotation.x = -Math.PI / 2; scene.add(akar); scene.environment = env; scene.environmentIntensity = .35;
  const kamera = new T.PerspectiveCamera(2 * T.MathUtils.radToDeg(Math.atan(18 * 9 / 16 / 85)), 16 / 9, .1, 400), kan = document.createElement('canvas'), c = kan.getContext('2d'); kan.className = 'gl'; slide.querySelector('.tempat').append(kan);
  const titik = (a, e, j) => new T.Vector3(pusat[0] + Math.sin(rad(a)) * Math.cos(rad(e)) * j, pusat[2] + Math.sin(rad(e)) * j, -pusat[1] + Math.cos(rad(a)) * Math.cos(rad(e)) * j), P = new T.Vector3(pusat[0], pusat[2], -pusat[1]);
  scene.add(new T.HemisphereLight('#ffffff', '#c9cdd8', 1.25));
  const l = new T.DirectionalLight('#ffffff', 2.3); l.position.copy(titik(az - 42, 50, lebar * 1.5)); l.target.position.copy(P); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 5; l.shadow.normalBias = .03; const s = lebar * .5; Object.assign(l.shadow.camera, { left: -s, right: s, top: s, bottom: -s, near: .1, far: lebar * 3 }); scene.add(l, l.target);
  const tanah = new T.Mesh(new T.PlaneGeometry(200, 200), new T.ShadowMaterial({ opacity: .24 })); tanah.receiveShadow = true; akar.add(tanah);
  const d = { scene, akar, kamera, putar: [0, 0], arahkan() { const g = sempit ? [0, 0] : geser; kamera.setViewOffset(1280, 720, g[0] * 1280, -g[1] * 1280, 1280, 720); kamera.position.copy(titik(az + d.putar[0], jepit(el + d.putar[1], 6, 75), lebar * (sempit ? .82 : 1) * 85 / 36)); kamera.lookAt(P); },
    salin() { const w = 1280 * skala | 0, h = 720 * skala | 0; if (kan.width !== w) { kan.width = w; kan.height = h; } else c.clearRect(0, 0, w, h); c.drawImage(R.domElement, 0, 0, w, h); } }; kendali(d, kan); d.arahkan(); return d;
}
export const tombol = (slide, isi) => { const u = slide.querySelector('.ui'); u.insertAdjacentHTML('afterbegin', isi); return s => u.querySelector(s); };
