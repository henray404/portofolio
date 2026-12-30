"""EEG: peta kepala sebagai relief, elektroda 10-20 sebagai jarum, satu puncak merah."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alat, math; alat.mulai(); from alat import *
R = 2.0; silinder((0, 0, .16), R + .16, .32, PUTIH, .08, n=160)
PUN = [((.72, .55), .95, .34), ((-.75, -.55), .34, .5), ((-.7, .8), .22, .35), ((.4, -.95), .26, .4)]
def tinggi(x, y): return .36 + sum(h * math.exp(-((x - c[0]) ** 2 + (y - c[1]) ** 2) / (2 * s * s)) for c, h, s in PUN) * max(0, 1 - (math.hypot(x, y) / R) ** 6)
def f(bm):
    nr, na = 110, 260; ring = [[bm.verts.new((r * math.cos(a), r * math.sin(a), tinggi(r * math.cos(a), r * math.sin(a)))) for a in (2 * math.pi * j / na for j in range(na))] for r in (R * (i + 1) / nr for i in range(nr))]; c = bm.verts.new((0, 0, tinggi(0, 0)))
    for j in range(na): bm.faces.new((c, ring[0][j], ring[0][(j + 1) % na])); [bm.faces.new((ring[i][j], ring[i + 1][j], ring[i + 1][(j + 1) % na], ring[i][(j + 1) % na])) for i in range(nr - 1)]
m = bahan('relief', '#F1F2F3'); t = m.node_tree; N = t.nodes; g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .36; mr.inputs[2].default_value = 1.32
t.links.new(g.outputs['Position'], s.inputs[0]); t.links.new(s.outputs[2], mr.inputs[0]); t.links.new(mr.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], N['Principled BSDF'].inputs['Base Color']); E = r.color_ramp; E.interpolation = 'CONSTANT'
E.elements[0].color = (.03, .13, .85, 1); E.elements[1].position = .86; E.elements[1].color = (.75, .02, .01, 1)
for p, w in ((.045, (.02, .38, .9, 1)), (.12, (.03, .66, .68, 1)), (.21, (.12, .68, .28, 1)), (.32, (.62, .78, .06, 1)), (.44, (1, .62, .02, 1)), (.57, (1, .33, .02, 1)), (.71, (.95, .12, .02, 1))): e = E.elements.new(p); e.color = w
taruh(dari_bm(f), 'relief', m)
bidang_h = [(-.3, R + .1), (.3, R + .1), (0, R + .52)]; me = dari_bm(lambda bm: (lambda g: bmesh.ops.translate(bm, vec=(0, 0, .3), verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)]))(bmesh.ops.extrude_face_region(bm, geom=[bm.faces.new([bm.verts.new((x, y, .01)) for x, y in bidang_h])]))); taruh(me, 'hidung', PUTIH, bev=.05)
for s in (-1, 1): kotak((s * (R + .2), 0, .16), (.22, .8, .3), PUTIH, .1)
E1020 = [(-.31, .95), (.31, .95), (-.81, .59), (-.4, .5), (0, .5), (.4, .5), (.81, .59), (-1, 0), (-.5, 0), (0, 0), (.5, 0), (1, 0), (-.81, -.59), (-.4, -.5), (0, -.5), (.4, -.5), (.81, -.59), (-.31, -.95), (.31, -.95)]
for x, y in E1020:
    x, y = x * R * .82, y * R * .82; z = tinggi(x, y); garis([(x, y, z), (x, y, z + .42)], .016, TUA); bola((x, y, z + .46), .085, HITAM)
selesai(-24, 36, (0, 0, .5), 9.4, geser=(-.2, .02))
