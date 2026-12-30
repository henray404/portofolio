// Efek suara: rekaman CC0 (suara/SUMBER.md) lewat Web Audio. Browser baru mengizinkan suara sesudah klik atau ketukan pertama.
let ac, induk, mati = false; const isi = {}, akhir = {}, putar = {};
try { mati = localStorage.getItem('bisu') === '1'; } catch {}
export const bisu = () => mati;
function buka() {
  if (mati || !globalThis.REKAMAN) return;
  if (!ac) { const K = globalThis.AudioContext || globalThis.webkitAudioContext; if (!K) return; ac = new K(); induk = ac.createGain(); const batas = ac.createDynamicsCompressor(); batas.threshold.value = -10; batas.ratio.value = 12; batas.attack.value = .002; induk.connect(batas).connect(ac.destination); induk.gain.value = 1.3;
    for (const [n, b] of Object.entries(globalThis.REKAMAN)) isi[n] = ac.decodeAudioData(b.slice().buffer).catch(() => null); }
  if (ac.state !== 'running' && !document.hidden) ac.resume();
}
for (const e of ['pointerdown', 'pointerup', 'keydown']) addEventListener(e, buka, true);   // pointerup: Safari iOS tidak menerima pointerdown
document.addEventListener('visibilitychange', () => { if (ac) document.hidden ? ac.suspend() : buka(); });
export function diamkan(ya) { mati = ya; try { localStorage.setItem('bisu', ya ? '1' : '0'); } catch {} if (ya) ac?.suspend(); else buka(); }
const jalan = () => ac && !mati && !document.hidden, geser = pan => { const p = ac.createStereoPanner?.() ?? ac.createGain(); if (p.pan) p.pan.value = Math.max(-1, Math.min(1, pan)); p.connect(induk); return p; };
export async function bunyi(nama, { kuat = 1, laju = 1, pan = 0, jeda = .04, acak = .04, tunda = 0 } = {}) {   // satu tembakan; laju diacak sedikit supaya tidak terdengar seperti ulangan
  if (!jalan()) return; const t = ac.currentTime; if (t - (akhir[nama] ?? -9) < jeda) return; akhir[nama] = t;
  const b = await isi[nama]; if (!b || !jalan() || ac.currentTime - t > .3) return;
  const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = laju * (1 + (Math.random() - .5) * 2 * acak); g.gain.value = kuat; s.connect(g).connect(geser(pan)); s.start(ac.currentTime + tunda);
}
export async function dengung(nama, kuat, laju = 1, pan = 0) {   // bunyi menerus: dipanggil tiap bingkai, padam sendiri kalau panggilannya berhenti
  if (!jalan()) return; const b = await isi[nama]; if (!b || !jalan()) return; let p = putar[nama];
  if (!p) { p = putar[nama] = { s: ac.createBufferSource(), g: ac.createGain() }; p.s.buffer = b; p.s.loop = true; p.s.loopStart = .06; p.s.loopEnd = b.duration - .06; p.g.gain.value = 0; p.s.connect(p.g).connect(geser(pan)); p.s.start(0, .06); }
  const t = ac.currentTime; p.s.playbackRate.setTargetAtTime(laju, t, .08); p.g.gain.cancelScheduledValues(t); p.g.gain.setTargetAtTime(kuat, t, .09); p.g.gain.setTargetAtTime(0, t + .3, .12);
}
