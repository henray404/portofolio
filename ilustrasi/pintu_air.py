"""Pintu air: kamera membaca sampah yang menumpuk."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; alat.mulai(); from alat import *
random.seed(7); lempeng((0, 0, .1), 7.4, 5.2, .2, PUTIH, .5)
for y in (-1.95, 1.95): kotak((0, y, .75), (7.0, .8, 1.1), PUTIH, .06); kotak((0, y, 1.31), (6.9, .7, .05), HIJAU, .02)
kotak((0, 0, .42), (6.96, 3.1, .5), AIR, .02); W = .68; X = 1.3
for y in (-1.62, -.0, 1.62): kotak((X, y, 1.45), (.42, .3, 2.5), ABU, .05)
kotak((X, 0, 2.8), (.62, 3.9, .24), KUNING, .05)
for y in (-.81, .81): kotak((X, y, 1.12), (.12, 1.32, 1.5), JINGGA, .03); garis([(X, y, 1.8), (X, y, 3.1)], .045, TUA); silinder((X, y, 3.14), .26, .07, HITAM, .02); [kotak((X - .07, y, z), (.04, 1.3, .06), HITAM, .01) for z in (.95, 1.35, 1.7)]
n = 0; letak = []
while n < 95:
    u = random.random() ** 1.7; x = X - .38 - u * 2.1; y = random.uniform(-1.4, 1.4) * (1 - .25 * u); r = random.choice((.09, .12, .15, .19))
    if any((x - a) ** 2 + (y - b) ** 2 < (.62 * (r + c)) ** 2 for a, b, c in letak): n += .2; continue
    letak.append((x, y, r)); n += 1; z = W + r * .3 + random.random() * .1 * (1 - u); t = random.random(); W2 = random.choice((MERAH, MERAH, KUNING, PUTIH, BIRU, JINGGA, HIJAU)); R = (random.uniform(-25, 25), random.uniform(-25, 25), random.uniform(0, 180))
    if t < .4: kotak((x, y, z), (r * 1.9, r * 1.3, r * .9), W2, .03, R)
    elif t < .75: silinder((x, y, z), r * .5, r * 2.8, W2, .03, (90 + R[0], 0, R[2]))
    else: bola((x, y, z), r * .8, W2, (1, 1, .8))
for x, y, r in ((-2.9, .6, .12), (-2.5, -.8, .1), (-3.1, -.3, .09)): bola((x, y, W + .03), r, MERAH, (1.3, 1, .6))
K = Vector((-1.9, 1.95, 1.3)); garis([K, K + Vector((0, 0, 2.1)), K + Vector((.12, -.35, 2.25))], .05, TUA); k = K + Vector((.2, -.5, 2.22)); q = (Vector((.2, 0, W)) - k).to_track_quat('X', 'Z'); o = kotak(k, (.5, .26, .24), HITAM, .05); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
o = silinder(k + q @ Vector((.27, 0, 0)), .09, .1, PUTIH, .02); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q @ Vector((0, 0, 1)).rotation_difference(Vector((1, 0, 0)))
sinar = bahan('sinar', '#E0301E', 1, .13, .1); kaki = [(-1.35, -1.35, W + .24), (.98, -1.35, W + .24), (.98, 1.35, W + .24), (-1.35, 1.35, W + .24)]; mata = tuple(k + q @ Vector((.33, 0, 0)))
for a, b in zip(kaki, kaki[1:] + kaki[:1]): bidang([mata, a, b], sinar)
garis(kaki, .014, MERAH, True); [garis([mata, a], .007, MERAH) for a in kaki]
for x, y in ((-2.9, 1.95), (3.0, 1.95), (3.0, -1.95), (2.35, -1.95)): silinder((x, y, 1.45), .05, .35, KARDUS); bola((x, y, 1.87), .34, HIJAU, (1, 1, 1.1))
selesai(-30, 32, (0, 0, 1.15), 15.4, geser=(-.19, .02))
