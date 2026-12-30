"""Robot KRAI 2026 (R1 Triceratops, R2 Rex) dari robot.blend. JENIS: dua | r1 | r2 | ledak | swerve"""
import sys, os, re, colorsys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.expanduser('~/Documents/KULIAH/2_robotika/film_robot_2026/model/skrip'))
import alat, math; alat.mulai(); from alat import *; import pose
JENIS = A[3]
for m in list(bpy.data.materials):   # warna CAD dipetakan ke putih, abu, hitam, merah supaya seragam dengan ilustrasi lain
    c = re.search(r'#([0-9A-F]{6})', m.name)
    if not c or not m.use_nodes: continue
    r, g, b = (int(c[1][i:i + 2], 16) / 255 for i in (0, 2, 4)); h, s, v = colorsys.rgb_to_hsv(r, g, b); p = m.node_tree.nodes.get('Principled BSDF')
    if not p: continue
    merah = s > .55 and v > .45 and (h < .06 or h > .95); l = .2126 * r + .7152 * g + .0722 * b
    w = (.745, .03, .013) if merah else tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in colorsys.hsv_to_rgb(h, max(s, .8), max(v, .85))) if s > .35 and v > .3 else (.012,) * 3 if l < .16 else (.09, .1, .11) if l < .42 else (.3, .32, .34) if l < .62 else (.62, .63, .65)
    for t in list(p.inputs['Base Color'].links): m.node_tree.links.remove(t)
    p.inputs['Base Color'].default_value = (*w, 1); p.inputs['Roughness'].default_value = .42; p.inputs['Metallic'].default_value = 0
def tampil(R, ya):
    bpy.context.view_layer.layer_collection.children[R].exclude = not ya
if JENIS == 'dua': pose.letak('r1', -620, 0, 0, 0); z = pose.berdiri(1); pose.letak('r2', 560, -200, z, -8); arg = (-24, 17, (.0, 0, .5), 3.15)
elif JENIS == 'r2': tampil('r1', False); z = pose.berdiri(1); pose.letak('r2', 0, 0, z, 0); arg = (-34, 14, (0, 0, .55), 3.0, (2560, 1440), (-.12, -.035))
elif JENIS == 'r1': tampil('r2', False); pose.letak('r1', 0, 0, 0, 0); arg = (-30, 18, (0, 0, .5), 3.15, (2560, 1440), (-.17, .0))
elif JENIS in ('ledak', 'seri'): tampil('r1', False); z = pose.berdiri(1); pose.letak('r2', 0, 0, z + 120, 0); pose.atur('r2', ledak=float(JENIS == 'ledak')); arg = (-34, 16, (0, 0, .72), 3.75, (2560, 1440), (.0, .0))
bpy.context.view_layer.update(); selesai(*arg)
if JENIS == 'ledak':   # letak tiap kelompok di gambar (0..1, dari kiri atas) untuk garis label di deck.html
    import json; from bpy_extras.object_utils import world_to_camera_view as w2c
    H = {o.name[9:]: [round(v, 4) for v in (lambda q: (q.x, 1 - q.y))(w2c(alat.S, alat.S.camera, o.matrix_world.translation))] for o in bpy.data.objects if o.name.startswith('r2.lepas.')}
    json.dump(H, open(OUT.replace('.png', '.json'), 'w'), indent=1)
if JENIS == 'seri':   # 25 gambar dari utuh ke terurai untuk halaman interaktif
    alat.S.render.use_persistent_data = True
    for i in range(25):
        pose.atur('r2', ledak=i / 24); bpy.context.view_layer.update(); alat.S.render.filepath = OUT.replace('.png', f'_{i:02d}.png'); bpy.ops.render.render(write_still=True); print('SELESAI', i, flush=True)
