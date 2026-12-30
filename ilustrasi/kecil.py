"""12 ilustrasi kecil untuk halaman Other projects, ditambah piala. Pakai: blender -b --factory-startup -P kecil.py -- <folder/x.png> <persen> <sampel> [nama ...]"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; from alat import *
FOLDER = os.path.dirname(OUT); MAU = A[3:]; C = lambda d: math.cos(math.radians(d)); N = lambda d: math.sin(math.radians(d))
def roda(x, y, z, r, t=.12): silinder((x, y, z), r, t, HITAM, .03, (90, 0, 0)); silinder((x, y, z), r * .5, t + .02, ABU, .02, (90, 0, 0))
def mobil(x, y, z, mat, s=1., put=0):
    lama = set(bpy.data.objects); kotak((0, 0, .3), (1.5, .72, .3), mat, .1); kotak((-.05, 0, .55), (.8, .62, .32), HITAM, .1); kotak((-.05, 0, .68), (.7, .6, .1), mat, .04)
    for sx in (-.45, .45): roda(sx, -.33, .17, .17); roda(sx, .33, .17, .17)
    bpy.context.view_layer.update(); T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(put), 4, 'Z') @ Matrix.Scale(s, 4)
    for o in set(bpy.data.objects) - lama: o.matrix_world = T @ o.matrix_world
def putaran(profil, mat, loc=(0, 0, 0), n=96):
    def f(bm):
        v = [[bm.verts.new((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z)) for i in range(n)] for r, z in profil]
        for a, b in zip(v, v[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return taruh(dari_bm(f), 'putaran', mat, loc)
def sampah():
    silinder((.7, .3, .85), .62, 1.7, HIJAU, .05, r2=.78); silinder((.7, .3, 1.76), .84, .16, HIJAU, .06); kotak((.7, .3, 1.9), (.5, .14, .12), TUA, .05)
    for i in range(10): a = 36 * i; silinder((.7 + .73 * C(a), .3 + .73 * N(a), .9), .035, 1.3, PUTIH, .01)
    silinder((-1.05, -.55, .2), .19, .75, BIRU, .08, (0, 90, 25)); silinder((-.62, -.35, .2), .08, .18, PUTIH, .02, (0, 90, 25))
    x0, x1, y0, y1, z1 = -1.65, -.4, -1.0, 0, .62
    for a, b in (((x0, y0, 0), (x1, y0, 0)), ((x0, y1, 0), (x1, y1, 0)), ((x0, y0, 0), (x0, y1, 0)), ((x1, y0, 0), (x1, y1, 0)), ((x0, y0, z1), (x1, y0, z1)), ((x0, y1, z1), (x1, y1, z1)), ((x0, y0, z1), (x0, y1, z1)), ((x1, y0, z1), (x1, y1, z1)), *(((x, y, 0), (x, y, z1)) for x in (x0, x1) for y in (y0, y1))): garis([(*a[:2], a[2] + .02), (*b[:2], b[2] + .02)], .022, MERAH)
    return (-24, 24, (-.15, 0, .85), 5.2)
def matematika():
    for x in (-1.5, 1.5): kotak((x, 0, 1.15), (.2, .3, 2.3), KARDUS, .06)
    for z in (.1, 2.2): kotak((0, 0, z), (3.3, .34, .2), KARDUS, .06)
    for j, (z, m, k) in enumerate(((.55, MERAH, 2), (.98, KUNING, 5), (1.41, BIRU, 3), (1.84, HIJAU, 4))):
        garis([(-1.45, 0, z), (1.45, 0, z)], .03, TUA)
        for i in range(7): bola(((-1.22 + i * .27) if i < k else (1.22 - (6 - i) * .27), 0, z), .19, m, (.68, 1, 1))
    return (-28, 18, (0, 0, 1.15), 5.2)
def kemudi():
    mobil(-.5, 0, 0, BIRU, 1.25, 0); silinder((1.35, .15, .45), .16, .9, PUTIH, .07); bola((1.35, .15, 1.1), .2, PUTIH)
    for r, m in ((.95, bahan('p3', '#FFD23F', 1, .22)), (.7, bahan('p2', '#FF7A2B', 1, .35)), (.45, bahan('p1', '#E0301E', 1, .5))): bola((1.35, .15, .7), r, m, (.75, .75, 1.05))
    return (-28, 20, (.15, 0, .65), 5.2)
def balap():
    lempeng((0, 0, .08), 4.6, 3.4, .16, HIJAU, .5); t = [(1.45 * C(a) * (1.12 if abs(C(a)) > .7 else 1), 1.0 * N(a), .17) for a in range(0, 360, 6)]
    me = dari_bm(lambda bm: (lambda A_, B_: [bm.faces.new((A_[i], A_[(i + 1) % 60], B_[(i + 1) % 60], B_[i])) for i in range(60)])([bm.verts.new((x * 1.24, y * 1.28, z)) for x, y, z in t], [bm.verts.new((x * .72, y * .62, z)) for x, y, z in t])); taruh(me, 'lintasan', TUA)
    for a, m in ((250, MERAH), (285, KUNING), (322, BIRU)):
        lama = set(bpy.data.objects); [roda(sx, 0, .13, .13, .08) for sx in (-.24, .24)]; kotak((0, 0, .27), (.5, .12, .16), m, .05); garis([(.2, 0, .3), (.28, 0, .5)], .025, HITAM); bola((-.03, 0, .5), .12, PUTIH, (.8, .8, 1.2)); bola((.04, 0, .69), .1, m); bpy.context.view_layer.update()
        T = Matrix.Translation((1.45 * C(a), 1.0 * N(a), .17)) @ Matrix.Rotation(math.radians(a + 90 + 8), 4, 'Z') @ Matrix.Scale(1.35, 4)
        for o in set(bpy.data.objects) - lama: o.matrix_world = T @ o.matrix_world
    for i in range(8): kotak((-1.62 + .1 * (i % 2), .16 - .1 * (i // 2) , .18), (.1, .1, .02), (PUTIH, HITAM)[(i + i // 2) % 2], .002)
    return (-24, 40, (0, 0, .25), 6.2)
def replika():
    def apel(x, z, s, m, d): bola((x, 0, z), .55 * s, m, (1, d, .92)); garis([(x, 0, z + .42 * s), (x + .08 * s, 0, z + .75 * s)], .045 * s, KARDUS); bola((x + .25 * s, 0, z + .68 * s), .17 * s, HIJAU, (1.3, min(d, .5), .55))
    kotak((-1.15, .35, .98), (1.65, .1, 1.95), KARDUS, .04, (-8, 0, 0)); kotak((-1.15, .27, .98), (1.4, .04, 1.7), AIR, .01, (-8, 0, 0)); lama = set(bpy.data.objects); apel(0, 0, .85, MERAH, .04); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - lama: o.matrix_world = Matrix.Translation((-1.15, .23, .85)) @ Matrix.Rotation(math.radians(-8), 4, 'X') @ o.matrix_world
    silinder((1.2, -.2, .1), .85, .2, PUTIH, .06); lama = set(bpy.data.objects); apel(0, 0, 1.35, MERAH, 1); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - lama: o.matrix_world = Matrix.Translation((1.2, -.2, .87)) @ o.matrix_world
    garis([(-.15, -.35, 1.0), (.2, -.4, 1.0)], .05, HITAM); silinder((.3, -.4, 1.0), .14, .22, HITAM, .005, (0, 90, 0), r2=.005)
    return (-14, 16, (0, 0, .9), 5.2)
def anotasi():
    for k in range(4):
        z = .14 + k * .4; o = silinder((0, 0, z), 1.35, .2, PUTIH if k < 3 else ABU, .05, n=128); o.scale = (1.15, .82, 1)
        if k == 3:
            for s in (-1, 1): o = silinder((s * .68, .03, z + .1), .52, .06, HITAM, .02); o.scale = (.85, 1.15, 1)
            silinder((0, .55, z + .1), .17, .07, PUTIH, .02); bola((.75, .22, z + .16), .2, KUNING, (1, 1, .4)); bola((-.72, -.12, z + .16), .24, MERAH, (1.2, .9, .4))
    garis([(.78, .2, 1.55), (1.45, -.45, 2.45)], .07, BIRU); silinder((.8, .18, 1.57), .1, .14, HITAM, .02, (35, 40, 0))
    return (-24, 34, (0, 0, .85), 5.0)
def piala():
    E = bahan('emas', '#F7B51E', .24, logam=.55); G = bahan('perunggu', '#E08A4A', .28, logam=.5); silinder((0, 0, .18), .62, .36, HITAM, .05); silinder((0, 0, .42), .42, .14, HITAM, .04)
    putaran([(.0, .5), (.36, .5), (.34, .56), (.12, .68), (.1, .95), (.2, 1.06), (.12, 1.14), (.3, 1.28), (.62, 1.62), (.78, 2.05), (.82, 2.5), (.86, 2.52), (.8, 2.5), (.72, 2.05), (.55, 1.66), (.0, 1.4)], E)
    for s in (-1, 1): garis([(s * (.72 + .42 * math.sin(math.radians(a))), 0, 2.02 + .42 * math.cos(math.radians(a)) - .06 * (a / 180)) for a in range(0, 200, 10)], .06, E)
    for x, y, r, m, pita in ((1.35, -.35, .5, E, BIRU), (2.15, -.75, .4, G, MERAH)):
        silinder((x, y, r + .02), r, .11, m, .04, (80, 0, 0)); silinder((x, y - .06, r + .02), r * .74, .05, m, .02, (80, 0, 0)); [garis([(x, y + .04, 2 * r), (x + s * .24, y + .3, 2 * r + .75)], .1, pita) for s in (-1, 1)]
    return (-22, 13, (.7, 0, 1.25), 5.6)
SEMUA = [sampah, matematika, kemudi, balap, replika, anotasi, piala]
for f in SEMUA:
    if MAU and f.__name__ not in MAU: continue
    globals().update({k: v for k, v in alat.mulai().items() if not k.startswith('__')}); random.seed(4); az, el, p, l = f(); alat.OUT = f'{FOLDER}/kecil_{f.__name__}.png'; selesai(az, el, p, *((l, (1280, 960)) if f is piala else (l * 1.42, (1460, 664))), (0, 0))
