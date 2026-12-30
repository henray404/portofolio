"""Alat bersama untuk ilustrasi portofolio: objek 3D berwarna, latar transparan dengan bayangan, supaya warna halaman bebas diganti.
Pakai: blender -b --factory-startup -P <adegan>.py -- <keluaran.png> <persen ukuran> <sampel>"""
import bpy, bmesh, math, sys, os
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; OUT = os.path.abspath(A[0]); PERSEN = int(A[1]); SAMPEL = int(A[2])
S = None
def bahan(nama, warna, kasar=.55, alfa=1., pancar=0., logam=0.):
    m = bpy.data.materials.new(nama); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; r = tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(warna[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    p.inputs['Base Color'].default_value = (*r, 1); p.inputs['Roughness'].default_value = kasar; p.inputs['Alpha'].default_value = alfa; p.inputs['Metallic'].default_value = logam
    if pancar: p.inputs['Emission Color'].default_value = (*r, 1); p.inputs['Emission Strength'].default_value = pancar
    return m
def mulai():
    global S, PUTIH, ABU, TUA, HITAM, MERAH, AIR, KUNING, BIRU, HIJAU, JINGGA, MERAHMUDA, KARDUS, UNGU
    if not bpy.data.filepath: bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene; PUTIH = bahan('putih', '#EDEEEF'); ABU = bahan('abu', '#B9BEC3'); TUA = bahan('tua', '#4A5058'); HITAM = bahan('hitam', '#16191D', .4); MERAH = bahan('merah', '#E0301E', .42); AIR = bahan('air', '#1E8FE8', .1); KUNING, BIRU, HIJAU, JINGGA, MERAHMUDA, KARDUS, UNGU = (bahan(n, w) for n, w in (('kuning', '#FFC21F'), ('biru', '#2F62F0'), ('hijau', '#2FAE66'), ('jingga', '#FF7A2B'), ('merahmuda', '#FF8E9B'), ('kardus', '#DDA468'), ('ungu', '#7D5CF5'))); return globals()
def taruh(me, nama, mat, loc=(0, 0, 0), rot=(0, 0, 0), bev=0., seg=4, halus=True):
    o = bpy.data.objects.new(nama, me); S.collection.objects.link(o); o.location = loc; o.rotation_euler = [math.radians(r) for r in rot]; me.materials.clear(); me.materials.append(mat)
    if halus: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.harden_normals = True
    return o
def dari_bm(f, nama='m'):
    bm = bmesh.new(); f(bm); me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free(); return me
def kotak(loc, dim, mat, bev=.02, rot=(0, 0, 0)):
    return taruh(dari_bm(lambda bm: bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Diagonal((*dim, 1)))), 'kotak', mat, loc, rot, min(bev, min(dim) * .45))
def silinder(loc, r, h, mat, bev=.01, rot=(0, 0, 0), r2=None, n=64):
    return taruh(dari_bm(lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)), 'silinder', mat, loc, rot, min(bev, h * .45, r * .45))
def bola(loc, r, mat, skala=(1, 1, 1)):
    return taruh(dari_bm(lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=4, radius=r, matrix=Matrix.Diagonal((*skala, 1)))), 'bola', mat, loc)
def lempeng(loc, x, y, t, mat, sudut=.35, bev=.03):
    """Alas bersudut bulat."""
    def f(bm):
        v = [bm.verts.new((sx * (x / 2 - sudut) + sudut * math.cos(a), sy * (y / 2 - sudut) + sudut * math.sin(a), -t / 2)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in (math.radians(a0 + 90 * i / 12) for i in range(13))]
        g = bmesh.ops.extrude_face_region(bm, geom=[bm.faces.new(v)]); bmesh.ops.translate(bm, vec=(0, 0, t), verts=[e for e in g['geom'] if isinstance(e, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return taruh(dari_bm(f), 'alas', mat, loc, bev=bev)
def tanaman(x, y, z, s=1.):
    silinder((x, y, z + .16 * s), .15 * s, .32 * s, JINGGA, .03, r2=.2 * s)
    for i in range(9): a = i * 2.4; bola((x + .15 * s * math.cos(a), y + .15 * s * math.sin(a), z + (.5 + .055 * i) * s), .15 * s, HIJAU, (.8, .8, 1.25))
def garis(titik, r, mat, tutup=False):
    c = bpy.data.curves.new('garis', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(titik) - 1)
    for p, t in zip(s.points, titik): p.co = (*t, 1)
    s.use_cyclic_u = tutup; c.materials.append(mat); o = bpy.data.objects.new('garis', c); S.collection.objects.link(o); s.use_smooth = True; return o
def bidang(titik, mat): return taruh(dari_bm(lambda bm: bm.faces.new([bm.verts.new(t) for t in titik])), 'bidang', mat, halus=False)
def selesai(az, el, pusat, lebar, rasio=(2560, 1440), geser=(-.14, .0), lensa=85, terang=1., bayang=True, z=0., arah_kunci=-42):
    """Kamera memandang `pusat` dari sudut az (0 = dari -Y) dan el; `lebar` = lebar bingkai di titik pusat, meter; `geser` negatif = objek ke kanan, supaya kiri kosong untuk teks."""
    if bayang:
        l = bidang([(-60, -60, z), (60, -60, z), (60, 60, z), (-60, 60, z)], PUTIH); l.is_shadow_catcher = True
    a, e = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); k = bpy.data.objects.new('kamera', bpy.data.cameras.new('k')); S.collection.objects.link(k); S.camera = k
    k.data.lens = lensa; k.data.sensor_width = 36; k.data.clip_end = 500; k.data.shift_x, k.data.shift_y = geser; u = lebar * .62; k.location = Vector(pusat) + d * lebar * lensa / 36; k.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    def lampu(azl, ell, kuat, uk, jauh):
        q = math.radians(az + azl), math.radians(ell); v = Vector((math.sin(q[0]) * math.cos(q[1]), -math.cos(q[0]) * math.cos(q[1]), math.sin(q[1]))); l = bpy.data.lights.new('l', 'AREA'); l.shape = 'DISK'; l.size = uk * u; l.energy = kuat * u ** 2; o = bpy.data.objects.new('l', l); S.collection.objects.link(o); o.location = Vector(pusat) + v * jauh * u; o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    lampu(arah_kunci, 50, 27 * terang, .7, 1.6); lampu(75, 28, 3 * terang, 1.6, 1.8); lampu(150, 30, 4 * terang, 1.2, 1.8)
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (.93, .96, 1, 1); b.inputs[1].default_value = .4 * terang
    S.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for q in pr.devices: q.use = q.type == 'METAL'
    c = S.cycles; c.device = 'GPU'; c.samples = SAMPEL; c.use_adaptive_sampling = True; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.transparent_max_bounces = 16
    r = S.render; r.film_transparent = True; r.resolution_x, r.resolution_y = rasio; r.resolution_percentage = PERSEN; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = OUT; import time; t = time.time(); bpy.ops.render.render(write_still=True); print('SELESAI', os.path.basename(OUT), f'{time.time() - t:.1f} s', flush=True)
