# Portofolio Mochammad Henry Alifian

Buka `index.html` di browser. Scroll ke bawah; tiap adegan 3D bisa digeser dan diklik.

| Berkas | Isi |
|---|---|
| `buat_html.py` | semua teks, tata letak, dan gaya. Menulis `index.html` |
| `src/` | demo interaktif (three.js). `npm install`, lalu `npm run build` menulis `hidup.js` |
| `ilustrasi/` | adegan Blender. `./render.sh 75 64 <folder> <adegan>`; `kecil.py` untuk ilustrasi kecil dan piala. Lalu `cwebp -q 88 x.png -o gambar/x.webp` |
| `cetak.py` | `index.html` menjadi PDF diam |
| `uji.py desktop`, `uji.py hp`, `uji_demo.py` | foto tiap bagian dan uji interaksi |
| `suara/`, `src/suara.js` | rekaman CC0 dan pemutarnya. `npm run build` menanamnya di `rekaman.js` |
| `uji_suara.py <demo>` | cek tiap momen memicu rekaman yang benar |
| `logo/`, `ikon/` | logo lembaga dan ikon alat |

Python: `~/.claude/skills/.venv-pptx/bin/python`.
