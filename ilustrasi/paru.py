"""CT dari rontgen: dua film 2D menjadi volume irisan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; alat.mulai(); from alat import *
def paru(sisi):
    def f(bm):
        bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1)
        for v in bm.verts:
            x, y, z = v.co; t = (z + 1) / 2; lebar = .62 * (1 - .52 * t ** 1.7); dalam = .8 * (1 - .42 * t ** 1.8); x = x * lebar * (1 if x * sisi > 0 else .52); y *= dalam
            zz = z * 1.25
            if z < 0: zz += .42 * (-z) ** 2 * math.exp(-((x * sisi - .02) ** 2 + (y + .1) ** 2) * 3.2)
            v.co = (x + sisi * .52, y, zz)
    return dari_bm(f)
KANAN, KIRI = paru(1), paru(-1); Z0 = 1.95; N = 15; lo, hi = -1.25, 1.25; h = (hi - lo) / N
for me in (KANAN, KIRI):
    for i in range(N):
        a, b = lo + i * h, lo + (i + 1) * h - h * .24; bm = bmesh.new(); bm.from_mesh(me)
        for z, n in ((a, (0, 0, -1)), (b, (0, 0, 1))):
            r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=n, clear_outer=True); e = [q for q in r['geom_cut'] if isinstance(q, bmesh.types.BMEdge)]
            if e: bmesh.ops.holes_fill(bm, edges=e, sides=0)
        if not bm.faces: bm.free(); continue
        m = bpy.data.meshes.new('iris'); bm.to_mesh(m); bm.free(); o = taruh(m, 'iris', KUNING if i == 9 else MERAHMUDA, (0, 0, Z0), bev=.012, seg=2, halus=False)
silinder((0, .05, Z0 + 1.42), .1, .9, ABU, .03)
for s in (-1, 1): garis([(0, .05, Z0 + 1.0), (s * .12, .05, Z0 + .8), (s * .3, .05, Z0 + .62)], .07, ABU)
FILM = bahan('film', '#15181C', .22); CAHAYA = bahan('cahaya', '#C9D3DA', .6, 1, .25)
def film(loc, rz, samping):
    M = Matrix.Translation(loc) @ Matrix.Rotation(math.radians(rz), 4, 'Z'); p = kotak((0, 0, 0), (2.7, .07, 3.1), FILM, .06); p.matrix_world = M
    for me, s in ((KANAN, 1), (KIRI, -1)):
        if samping and s < 0: continue
        m = me.copy(); m.transform((Matrix.Diagonal((.86, .012, .86, 1)) @ Matrix.Rotation(math.radians(90), 4, 'Z') @ Matrix.Translation((-.5, 0, 0))) if samping else Matrix.Diagonal((.86, .012, .86, 1))); o = taruh(m, 'siluet', CAHAYA); o.matrix_world = M @ Matrix.Translation((0, -.045, 0))
TULANG = bahan('tulang', '#5B646C', .7)
for i in range(9): kotak((0, 2.7, Z0 - 1.2 + i * .28), (.17, .04, .2), TULANG, .03)
for i in range(6):   # rusuk di film depan
    for s in (-1, 1): z = Z0 + .72 - i * .3; garis([(s * (.1 + 1.02 * math.sin(math.radians(90 * k / 14))), 2.665, z + .1 * math.sin(math.radians(180 * k / 14)) - .34 * (k / 14) ** 2) for k in range(15)], .02, TULANG)
film((-.0, 2.75, Z0 - .1), 0, False); film((2.95, 0, Z0 - .1), -90, True)
tipis = bahan('tipis', '#6E777F', .8); X, Y, Z = 1.32, 1.0, 1.42   # rangka volume
for q in range(4):
    s, u = (-1, 1)[q & 1], (-1, 1)[q >> 1]
    for p in (((-X, s * Y, u * Z), (X, s * Y, u * Z)), ((s * X, -Y, u * Z), (s * X, Y, u * Z)), ((s * X, u * Y, -Z), (s * X, u * Y, Z))): garis([(x, y, z + Z0) for x, y, z in p], .011, tipis)
selesai(-38, 18, (.85, .9, 1.75), 12.6, geser=(-.2, .02))
