"""TB-Vector: ruang tunggu, susunan mikrofon menunjuk arah orang yang batuk."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; alat.mulai(); from alat import *
lempeng((0, 0, .1), 7.4, 5.4, .2, PUTIH, .5); L = .2
def orang(x, y, mat, put=0):
    bola((x, y, L + .78), .235, mat, (1, .82, 1.5)); bola((x, y, L + 1.36), .185, mat)
    for s in (-.1, .1): silinder((x + s, y - .2, L + .44), .085, .42, mat, .08, (90, 0, 0)); silinder((x + s, y - .4, L + .22), .075, .44, mat, .06)
for by, isi in ((.55, (0, 1, 1, 1)), (1.95, (1, 1, 0, 1))):
    kotak((.55, by, L + .36), (4.6, .55, .1), KUNING, .04); kotak((.55, by + .27, L + .78), (4.6, .07, .5), KUNING, .03)
    for x in (-1.5, .55, 2.6): kotak((x, by, L + .16), (.08, .45, .32), TUA, .02)
    for i, a in enumerate(isi):
        if a: orang(-1.2 + i * 1.17, by, (PUTIH, BIRU, PUTIH, MERAHMUDA, PUTIH, UNGU, PUTIH, BIRU)[i + (4 if by > 1 else 0)])
S0 = (-1.2 + 1.17, .55); 
for o in [o for o in bpy.data.objects if o.name.startswith(('bola', 'silinder')) and abs(o.location.x - S0[0]) < .2 and abs(o.location.y - S0[1] + .15) < .5]: o.data.materials[0] = MERAH
tanaman(3.15, .75, L, 1.25); tanaman(-2.9, 2.1, L, 1.25)
M = Vector((-2.35, -1.55, L)); silinder(M + Vector((0, 0, .03)), .3, .06, HITAM, .02); silinder(M + Vector((0, 0, .75)), .03, 1.45, TUA); silinder(M + Vector((0, 0, 1.52)), .36, .11, HITAM, .04)
for i in range(4): a = math.radians(45 + 90 * i); silinder(M + Vector((.26 * math.cos(a), .26 * math.sin(a), 1.585)), .035, .03, PUTIH, .005)
d = Vector((S0[0] - M.x, S0[1] - .2 - M.y, 0)); arah = math.atan2(d.y, d.x); jauh = d.length; tembus = bahan('sinar', '#E0301E', 1, .42, .1); g = L + .006
bidang([(M.x, M.y, g)] + [(M.x + (jauh + .25) * math.cos(arah + q), M.y + (jauh + .25) * math.sin(arah + q), g) for q in (math.radians(-11 + 22 * i / 20) for i in range(21))], tembus)
garis([(M.x + .95 * math.cos(q), M.y + .95 * math.sin(q), L + .01) for q in (math.radians(5 * i) for i in range(72))], .008, TUA, True)
for i in range(24):
    q = math.radians(15 * i); r1 = .84 if i % 6 == 0 else .9; garis([(M.x + r * math.cos(q), M.y + r * math.sin(q), L + .01) for r in (r1, .95)], .008, TUA)
kepala = Vector((S0[0], S0[1], L + 1.5)); ke = M + Vector((0, 0, 1.5)) - kepala; ke.z = 0; ke.normalize(); sam = ke.cross(Vector((0, 0, 1)))
for r in (.5, .8, 1.1): garis([kepala + ke * r * math.cos(q) + sam * r * math.sin(q) for q in (math.radians(-30 + 60 * i / 30) for i in range(31))], .026, MERAH)
selesai(-32, 33, (0, 0, .6), 14.6, geser=(-.17, .02))
