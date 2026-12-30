"""World model: robot gudang membayangkan langkah berikutnya sebelum bergerak."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; alat.mulai(); from alat import *
random.seed(3); lempeng((0, 0, .1), 7.6, 5.4, .2, PUTIH, .5); L = .2
def rak(x, y, n=3):
    for i in range(n + 1):
        for dy in (-.38, .38): kotak((x + i * 1.25, y + dy, L + 1.35), (.07, .07, 2.7), BIRU, .01)
    for z in (.35, 1.15, 1.95):
        kotak((x + n * .625, y, L + z), (n * 1.25 + .07, .86, .07), JINGGA, .015)
        for i in range(n):
            a = x + .12 + i * 1.25
            while a < x + (i + 1) * 1.25 - .32:
                w, h = random.uniform(.26, .5), random.uniform(.26, .58)
                if a + w > x + (i + 1) * 1.25 - .06: break
                if random.random() < .86: kotak((a + w / 2, y + random.uniform(-.04, .04), L + z + .035 + h / 2), (w - .03, .6, h), random.choice((KARDUS, KARDUS, PUTIH, KUNING, MERAHMUDA)), .025)
                a += w
rak(-3.3, 1.75, 3); rak(.95, 1.75, 2)
def robot(x, y, rz, sendi, mat=None, kot=None):
    m = lambda a: mat or a; T = Matrix.Translation((x, y, L)) @ Matrix.Rotation(math.radians(rz), 4, 'Z'); lama = set(bpy.data.objects)
    kotak((0, 0, .3), (1.15, .78, .3), m(PUTIH), .08); kotak((0, 0, .47), (.95, .62, .06), m(HITAM), .02)
    for sx in (-.38, .38):
        for sy in (-.33, .33): silinder((sx, sy, .13), .13, .13, m(HITAM), .03, (90, 0, 0))
    silinder((.28, 0, .56), .15, .16, m(TUA), .03); p = Vector((.28, 0, .66)); s = 0.
    for i, (pj, d) in enumerate(zip((.62, .56, .34), sendi)):
        s += d; b = p + Vector((math.sin(math.radians(s)), 0, math.cos(math.radians(s)))) * pj; garis([p, b], .088 - i * .012, m(PUTIH)); silinder(p, .115 - i * .012, .25 - i * .03, m(TUA), .03, (90, 0, 0)); p = b
    kotak(p, (.12, .3, .1), m(HITAM), .02, (0, s, 0)); v = Vector((math.sin(math.radians(s)), 0, math.cos(math.radians(s)))); [kotak(p + v * .14 + Vector((0, sy, 0)), (.05, .04, .22), m(HITAM), .01, (0, s, 0)) for sy in (-.17, .17)]; kotak(p + v * .27, (.3, .3, .3), kot or MERAH, .03, (0, s, 0))
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - lama: o.matrix_world = T @ o.matrix_world
robot(-2.25, -1.15, 8, (12, 62, 52))
for i, (x, y, rz, sd, a, b) in enumerate(((-.5, -1.2, 4, (18, 55, 40), '#B4BABF', '#E98A80'), (1.25, -.95, 14, (12, 48, 32), '#D3D6D9', '#EDBDB7'))):
    lama = set(bpy.data.objects); robot(x, y, rz, sd, bahan(f'h{i}', a, .9), bahan(f'm{i}', b, .9))
    for o in set(bpy.data.objects) - lama: o.visible_shadow = False
P = [(-2.25, -1.15), (-.5, -1.2), (1.25, -.95), (2.75, -.3)]
for i in range(26):
    t = i / 25 * 3; k = min(int(t), 2); f = t - k; a, b = P[k], P[k + 1]; q = [a[j] + (b[j] - a[j]) * f for j in (0, 1)]; silinder((q[0], q[1] - .72, L + .006), .035, .012, MERAH, .002)
selesai(-28, 30, (0, .1, 1.05), 16.4, geser=(-.19, .05))
