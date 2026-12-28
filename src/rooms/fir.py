"""A fir spray modelled needle by needle and rendered flat, for the Christmas tree and the garlands: colour+alpha and normals."""
import bpy, math, random, numpy as np, cv2, sys
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def build(seed, L=1.0):
    r = random.Random(seed); V, F, M = [], [], []
    def quad(a, b, w, n, m, taper=.35):
        a, b, n = map(np.asarray, (a, b, n)); d = b - a; d = d / (np.linalg.norm(d) + 1e-9); s = np.cross(d, n); s /= np.linalg.norm(s) + 1e-9; k = len(V); V.extend([a - s * w, a + s * w, b + s * w * taper, b - s * w * taper]); F.append((k, k + 1, k + 2, k + 3)); M.append(m)
    def twig(p, d, ln, lev):
        n = max(6, int(ln / .010)); p = np.array(p, float); d = np.array(d, float); q = p.copy(); st = ln / n; up = np.array([0, 0, 1.]); side = 1
        for i in range(n):
            t = i / n; nd = d + np.array([r.gauss(0, .05), r.gauss(0, .05), r.gauss(0, .02)]); nd /= np.linalg.norm(nd); e = q + nd * st; quad(q, e, (.0075 if lev == 0 else .0045) * (1 - .6 * t), up, 1, .95); s = np.cross(nd, up)
            for k in range(5 if lev else 6):                                # needles all round, mostly to the sides
                a = r.uniform(-1.25, 1.25) if k % 2 else math.pi + r.uniform(-1.25, 1.25); o = s * math.cos(a) + up * math.sin(a) * .75; dr = o * r.uniform(.75, 1.0) + nd * r.uniform(.35, .8); dr /= np.linalg.norm(dr); l = r.uniform(.036, .052) * (1 - .35 * t ** 3); b = q + nd * st * r.random(); quad(b, b + dr * l, .0021, up + o * .4, 0 if r.random() < .8 else 2, .45)
            if lev < 2 and i > n * .10 and i % max(2, int(n / (15 if lev == 0 else 7))) == 0 and t < .93:
                side = -side; dd = nd * r.uniform(.75, 1.0) + s * side * r.uniform(.75, 1.05); dd /= np.linalg.norm(dd); twig(q, dd, ln * (.50 if lev == 0 else .42) * (1 - t * .72) * r.uniform(.85, 1.15) * (1.0 if lev == 0 else 1.), lev + 1)
            q = e; d = nd * .985 + np.array([0, .015, 0])
        for k in range(9): a = k / 9 * 6.28; o = np.array([math.cos(a), .9, math.sin(a) * .5]); o /= np.linalg.norm(o); quad(q, q + o * .035, .002, up, 2, .45)
    twig((0, 0, 0), (0, 1, 0), L, 0); return np.array(V), F, M
MAT = []
for c in ((.030, .082, .026), (.115, .062, .030), (.062, .140, .040)):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .5; MAT.append(m)
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = 1.06; co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); co.location = (0, .52, 2); sc.camera = co
su = bpy.data.lights.new('s', 'SUN'); su.energy = 2.2; su.angle = 1.2; so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = (.5, .2, 0); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = False; sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 768; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
for i, sd in enumerate((3, 11)):
    V, F, M = build(sd); me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F); [me.materials.append(m) for m in MAT]; me.polygons.foreach_set('material_index', M); o = bpy.data.objects.new('t', me); sc.collection.objects.link(o); print('quads', len(F)); sc.render.filepath = f'/tmp/rooms/fir{i}.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o)
a = [cv2.imread(f'/tmp/rooms/fir{i}.png', -1) for i in (0, 1)]; im = np.concatenate(a, 1)
# colour runs out past the needles so the edges stay green at a distance
rgb, al = im[..., :3].astype(np.float32), im[..., 3].astype(np.float32) / 255; b, k = rgb * al[..., None], al.copy()
out = np.where(al[..., None] > .5, rgb, 0); wt = (al > .5).astype(np.float32); acc = out.copy(); W = wt.copy()
for s in (2, 5, 12, 30, 80): g = cv2.GaussianBlur(out, (0, 0), s); h = cv2.GaussianBlur(wt, (0, 0), s); m = (W < .5) & (h > 1e-3); acc[m] = (g / np.maximum(h, 1e-4)[..., None])[m]; W[m] = 1
im = np.dstack([np.clip(acc, 0, 255), np.clip(al * 255 * 1.12, 0, 255)]).astype(np.uint8); cv2.imwrite('/tmp/rooms/fir.png', im)
v = im[..., :3].astype(float) * (im[..., 3:] / 255.) + 210 * (1 - im[..., 3:] / 255.); cv2.imwrite('/tmp/fir.jpg', v)
