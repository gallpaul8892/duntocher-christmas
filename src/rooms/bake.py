"""Light a room with Blender's path tracer and write it out for the game: python3 bake.py [fast] id..."""
import bpy, sys, os, json, math, gzip, time, numpy as np, cv2; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import *; import mats; from mats import srgb, lin
P_, TEX, OUT = '/tmp/rooms/props/', '/tmp/rooms/tex/', HERE + '/out/'; KU = .889; FAST = 'fast' in sys.argv
B3 = lambda P: np.stack([P[..., 0], -P[..., 2], P[..., 1]], -1)                 # our y-up to Blender's z-up
GR = 'ltf'                                                                     # lamps, tree and candles, fire
_tx = {}
def picture(key):
    """a Blender image of a paint's colour, for bounced light"""
    if key in _tx: return _tx[key]
    p = f'{TEX}{key.replace(":", "_")}.png'
    if key.startswith('prop:'): p = P_ + key[5:] + '_c.png'
    elif not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(HERE + '/mats.py'):
        a, al = (mats.image(key[4:])[0], None) if key.startswith('img:') else mats.make(key)[:2]; a = (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8)[..., ::-1]; a = np.dstack([a, (al * 255).astype(np.uint8)]) if al is not None else a; cv2.imwrite(p, a)
    im = bpy.data.images.load(p); _tx[key] = im; return im
def material(key):
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; out = N['Material Output']; b = N['Principled BSDF']; img = N.new('ShaderNodeTexImage'); img.image = picture(key); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'tint'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; L.new(img.outputs['Color'], mx.inputs[6]); L.new(at.outputs['Color'], mx.inputs[7]); d = N.new('ShaderNodeBsdfDiffuse'); L.new(mx.outputs[2], d.inputs['Color']); sh = d.outputs[0]
    if key == 'fir': t = N.new('ShaderNodeBsdfTransparent'); q = N.new('ShaderNodeMixShader'); L.new(img.outputs['Alpha'], q.inputs[0]); L.new(t.outputs[0], q.inputs[1]); L.new(sh, q.inputs[2]); sh = q.outputs[0]
    if key == 'shade': t = N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (1, .74, .48, 1); q = N.new('ShaderNodeMixShader'); q.inputs[0].default_value = .70; L.new(t.outputs[0], q.inputs[1]); L.new(sh, q.inputs[2]); sh = q.outputs[0]
    L.new(sh, out.inputs['Surface']); N.remove(b); return m
def mesh(name, P, N, U, I, T, mi, keys, lm=None):
    me = bpy.data.meshes.new(name); me.vertices.add(len(P)); me.vertices.foreach_set('co', B3(P).astype(np.float32).ravel()); me.loops.add(I.size); me.loops.foreach_set('vertex_index', I.ravel().astype(np.int32)); me.polygons.add(len(I)); me.polygons.foreach_set('loop_start', np.arange(0, I.size, 3, dtype=np.int32)); me.polygons.foreach_set('material_index', mi.astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(I), bool)); [me.materials.append(M(k)) for k in keys]
    u = me.uv_layers.new(name='UV'); u.data.foreach_set('uv', U[I.ravel()].astype(np.float32).ravel())
    if lm is not None: v = me.uv_layers.new(name='LM'); v.data.foreach_set('uv', lm[I.ravel()].astype(np.float32).ravel())
    a = me.color_attributes.new('tint', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[T, np.ones(len(T))].astype(np.float32).ravel()); c = me.color_attributes.new('bake', 'FLOAT_COLOR', 'POINT'); me.update(); me.validate(); me.normals_split_custom_set_from_vertices(B3(N).astype(np.float32).tolist()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); GEO[name] = (P, N, I); return o
_m = {}
GEO = {}
def M(k):
    if k not in _m: _m[k] = material(k)
    return _m[k]
def aim(d): from mathutils import Vector; return Vector(B3(np.asarray(d, float)).tolist()).to_track_quat('-Z', 'Y').to_euler()
def pack(charts, dens, W=1024):
    """shelf-pack the lit surfaces into one picture"""
    it = sorted(charts.items(), key=lambda c: -c[1]['h']); x = y = sh = 0; pad = 2
    for k, c in it:
        w, h = c['w'] + 2 * pad, c['h'] + 2 * pad
        if x + w > W: x = 0; y += sh; sh = 0
        c['x'], c['y'] = x + pad, y + pad; x += w; sh = max(sh, h)
    return W, (y + sh + 7) // 8 * 8
def build(rm):
    bpy.ops.wm.read_factory_settings(use_empty=True); _tx.clear(); _m.clear(); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 4; sc.cycles.transparent_max_bounces = 16; sc.cycles.use_denoising = False; sc.cycles.sample_clamp_indirect = 6; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0; t0 = time.time()
    # the flat surfaces
    D = 1 / .024; ch = {}
    for f in rm.flat:
        c = ch.setdefault(f['chart'], dict(lo=np.full(2, 1e9), hi=np.full(2, -1e9), d=f['dens'], f=[])); c['lo'] = np.minimum(c['lo'], f['q'].min(0)); c['hi'] = np.maximum(c['hi'], f['q'].max(0)); c['f'].append(f)
    k = 1.
    while 1:
        for c in ch.values(): s = c['hi'] - c['lo']; e = D * k * c['d']; c['w'], c['h'] = [max(4, int(math.ceil(v * e))) for v in s]; c['s'] = np.array([c['w'], c['h']]) / np.maximum(s, 1e-6)
        W, H = pack(ch, D)
        if H <= 1024 and max(c['w'] for c in ch.values()) < W - 8: break
        k *= .94
    keys = sorted({f['mat'] for f in rm.flat}); P, N, U, L, I, T, mi = [], [], [], [], [], [], []; n = 0
    for c in ch.values():
        for f in c['f']:
            q = f['q']; sx, sy = mats.scale(f['mat']); P.append(f['P']); N.append(np.repeat(f['n'][None], len(q), 0)); U.append(f['uv'] * [sx, sy]); L.append(((q - c['lo']) * c['s'] + [c['x'], c['y']]) / [W, H]); T.append(np.repeat([f['tint']], len(q), 0)); I.append(np.array([[0, i, i + 1] for i in range(1, len(q) - 1)]) + n); mi.append(np.full(len(q) - 2, keys.index(f['mat']))); n += len(q)
    F = dict(P=np.concatenate(P), N=np.concatenate(N), U=np.concatenate(U), L=np.concatenate(L), I=np.concatenate(I), T=np.concatenate(T).astype(float), mi=np.concatenate(mi), keys=keys, W=W, H=H); F['mask'] = np.zeros((H, W), bool); [F['mask'].__setitem__((slice(H - c['y'] - c['h'], H - c['y']), slice(c['x'], c['x'] + c['w'])), True) for q, c in ch.items() if str(q).startswith(('floor', 'wall'))]; F['o'] = mesh('flat', F['P'], F['N'], F['U'], F['I'], F['T'], F['mi'], keys, F['L'])
    # everything else, lit at its corners
    parts, glow, ext = [], [], []
    for (tag, mat, tint), g in rm.g.items():
        if not g.P: continue
        p, nn, u, i = g.arr(); sx, sy = mats.scale(mat); u = u * [sx, sy]
        if mat.startswith('glow:') or mat == 'glass': glow.append((tag, mat, tint, p, nn, u, i)); continue
        if mat not in ('fir',): p, nn, u, i = tess(p, nn, u, i, LONG.get(mat, .20))
        parts.append(dict(tag=tag, mat=mat, tint=tint, P=p, N=nn, U=u, I=i))
    pr = {}
    for q in rm.inst:
        if q['n'] not in pr: pr[q['n']] = dict(np.load(P_ + q['n'] + '.npz'))
        g = pr[q['n']]; p = g['P'] * q['k'] @ q['R'].T + q['p']; parts.append(dict(tag=q['tag'], mat='prop:' + q['n'], tint=q['tint'], P=p, N=nrm(g['N'] / q['k'] @ q['R'].T), U=g['U'], I=g['I'], inst=q))
    for name, sel in (('solid', [p for p in parts if not p['tag']]), ('loose', [p for p in parts if p['tag']])):
        if not sel: continue
        keys = sorted({p['mat'] for p in sel}); n = 0; I = []
        for p in sel: p['at'] = (name, n); I.append(p['I'] + n); n += len(p['P'])
        o = mesh(name, np.concatenate([p['P'] for p in sel]), np.concatenate([p['N'] for p in sel]), np.concatenate([p['U'] for p in sel]), np.concatenate(I), np.concatenate([np.repeat([p['tint']], len(p['P']), 0) for p in sel]).astype(float), np.concatenate([np.full(len(p['I']), keys.index(p['mat'])) for p in sel]), keys); ext.append(o)
        if name == 'loose': o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
    # people are lit from a grid of little lanterns' worth of samples: six directions at each point
    gx, gz = max(4, round(rm.w / 1.1)), max(4, round(rm.d / 1.1)); ax = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); C = np.array([((i + .5) / gx * rm.w - rm.w / 2, .95, (j + .5) / gz * rm.d - rm.d / 2) for j in range(gz) for i in range(gx)]); pp = (C[:, None] + ax[None] * .10).reshape(-1, 3); pn = np.tile(ax, (len(C), 1)); tri = np.array([(0, 2, 4), (4, 2, 1), (1, 2, 5), (5, 2, 0), (4, 3, 0), (1, 3, 4), (5, 3, 1), (0, 3, 5)]); pi = np.concatenate([tri + 6 * k for k in range(len(C))]); o = mesh('probe', pp, pn, np.zeros((len(pp), 2)), pi, np.ones((len(pp), 3)) * .5, np.zeros(len(pi)), ['gloss']); o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_camera = False; ext.append(o)
    LT = []
    for l in rm.lights:
        if l.get('size'): d = bpy.data.lights.new('l', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = l['size']; d.energy = l['w'] * math.pi
        elif l.get('spot'): d = bpy.data.lights.new('l', 'SPOT'); d.spot_size = l['spot']; d.spot_blend = .7; d.shadow_soft_size = l['r']; d.energy = l['w'] * 2
        else: d = bpy.data.lights.new('l', 'POINT'); d.shadow_soft_size = l['r']; d.energy = l['w']
        d.color = l['c']; ob = bpy.data.objects.new('l', d); ob.location = B3(np.asarray(l['p'], float)); sc.collection.objects.link(ob); LT.append((l['g'], ob))
        if l.get('dir') is not None: ob.rotation_euler = aim(np.asarray(l['dir'], float))
    print(f'{rm.id}: built {time.time() - t0:.1f}s lightmap {W}x{H} (x{k:.2f}) flat {len(F["I"])} parts {len(parts)} verts {sum(len(p["P"]) for p in parts)} tris {sum(len(p["I"]) for p in parts)} props {len(pr)} lights {len(LT)}', flush=True); return sc, F, parts, glow, ext, LT, (C, gx, gz)
def light(rm, sc, F, parts, ext, LT, only=None):
    import pyoidn; dev = pyoidn.Device(); dev.commit(); t0 = time.time(); R = {}; W, H = F['W'], F['H']
    for m in _m.values():                                                       # every paint needs the picture being baked to picked out
        n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.name = 'BK'
    for g in GR:
        for k, o in LT: o.hide_render = k != g
        if not any(k == g for k, _ in LT): R[g] = None; continue
        im = bpy.data.images.new('b' + g, W, H, float_buffer=True, alpha=False); im.colorspace_settings.name = 'Non-Color'
        for m in _m.values(): n = m.node_tree.nodes['BK']; n.image = im; m.node_tree.nodes.active = n
        bpy.ops.object.select_all(action='DESELECT'); o = F['o']; o.select_set(True); bpy.context.view_layer.objects.active = o; o.data.uv_layers.active = o.data.uv_layers['LM']; [setattr(u, 'active_render', u.name == 'UV') for u in o.data.uv_layers]; sc.cycles.samples = 40 if FAST else 128
        if only: a, V = np.zeros((1, 1, 3), np.float32), {}
        else: bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='IMAGE_TEXTURES', margin=2, margin_type='EXTEND', uv_layer='LM', use_clear=True); a = np.zeros(W * H * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(H, W, 4)[::-1, :, :3].copy(); a = denoise(dev, a); V = {}
        for o in ext:
            if only and o.name != only: continue
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; me = o.data; me.color_attributes.active_color = me.color_attributes['bake']; me.color_attributes.render_color_index = me.color_attributes.find('bake'); sc.cycles.samples = 600 if o.name == 'probe' else 24 if FAST else 72
            bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS'); c = np.zeros(len(me.vertices) * 4, np.float32); me.color_attributes['bake'].data.foreach_get('color', c); c = c.reshape(-1, 4)[:, :3]; V[o.name] = c if o.name == 'probe' else smoothv(*GEO[o.name], c)
        R[g] = (a, V); print(f'  light {g} {time.time() - t0:.0f}s mean {a.mean():.3f} max {a.max():.2f}', flush=True)
    return R
def smoothv(P, N, I, c, it=2):
    E = np.unique(np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1), axis=0); a, b = E[:, 0], E[:, 1]; w = np.clip((N[a] * N[b]).sum(1), 0, 1) ** 8 * np.exp(-(np.linalg.norm(P[a] - P[b], axis=1) / .14) ** 2)
    K = np.round(P * 5e3).astype(np.int64); _, inv = np.unique(K, axis=0, return_inverse=True); inv = inv.ravel()          # corners that share a spot but not a normal stay apart; same spot, same way, act as one
    for _ in range(it): s = c * 1.; q = np.ones(len(P)); np.add.at(s, a, c[b] * w[:, None]); np.add.at(q, a, w); np.add.at(s, b, c[a] * w[:, None]); np.add.at(q, b, w); c = s / q[:, None]
    return c
def denoise(dev, a):
    import pyoidn; a = np.ascontiguousarray(a.astype(np.float32)); out = np.zeros_like(a)
    f = pyoidn.Filter(dev, pyoidn.OIDN_FILTER_TYPE_RT_LIGHTMAP); f.set_image('color', a, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_image('output', out, pyoidn.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.commit(); f.execute(); return out
def pano(rm, sc, glow, ext):
    """the room as a shiny thing standing in the middle of it would see it"""
    for tag, mat, tint, p, nn, u, i in glow:
        if mat == 'glass': continue
        m = bpy.data.materials.new('g'); m.use_nodes = True; nt = m.node_tree; e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*tint, 1); e.inputs[1].default_value = 9 if mat != 'glow:ember' else 4; k = f'{HERE}/tex/{mat[5:]}.png'
        if os.path.exists(k): q = nt.nodes.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(k); nt.links.new(q.outputs[0], e.inputs[0]); e.inputs[1].default_value = .5
        nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs['Surface']); me = bpy.data.meshes.new('g'); me.from_pydata(B3(p).tolist(), [], i.tolist()); me.materials.append(m); w = me.uv_layers.new(); w.data.foreach_set('uv', u[i.ravel()].astype(np.float32).ravel()); o = bpy.data.objects.new('g', me); sc.collection.objects.link(o); o.visible_diffuse = o.visible_shadow = False
    for o in sc.objects:
        if o.type == 'LIGHT': o.hide_render = False
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR' if hasattr(c, 'panorama_type') else None; o.location = B3(np.array(rm.meta.get('eye', (0, 1.35, .3)), float)); o.rotation_euler = (math.pi / 2, 0, 0); sc.render.resolution_x, sc.render.resolution_y = 512, 256; sc.cycles.samples = 24 if FAST else 96; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Raw'; s = sc.render.image_settings; s.file_format = 'OPEN_EXR'; s.color_depth = '32'; sc.render.filepath = f'/tmp/rooms/{rm.id}_pano.exr'; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(sc.render.filepath); a = np.zeros(512 * 256 * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(256, 512, 4)[::-1, :, :3].copy()
Z = lambda a: np.ascontiguousarray(a)
def write(rm, F, parts, glow, R, probe, pan):
    """one file per room: shapes, light, and the pictures of light"""
    C, gx, gz = probe; rm.done = set(); R = {g: None if R[g] is None else (R[g][0], {k: v.copy() for k, v in R[g][1].items()}) for g in R}; buf = bytearray(); H = dict(id=rm.id, name=rm.name, w=rm.w, d=rm.d, h=rm.h, **{k: v for k, v in rm.meta.items()}); mats_ = {}
    def put(a): a = a if isinstance(a, bytes) else Z(a).tobytes(); buf.extend(b'\0' * (-len(buf) % 4)); o = len(buf); buf.extend(a); return [o, len(a)]
    def use(k):
        if k in mats_ or k.startswith('glow:'): return
        if k.startswith('prop:'): mats_[k] = dict(p=k[5:]); return
        m = mats.MATS[k] if not k.startswith('img:') else {}; mats_[k] = dict(rough=m['rough'], metal=m.get('metal', 0), col=[round(float(c), 4) for c in m.get('col', (1, 1, 1))], **{q: 1 for q in ('glass', 'glow', 'alpha', 'sheen') if m.get(q)}) if m.get('flat') else dict(t=k.replace(':', '_'), metal=m.get('metal', 0), **{q: 1 for q in ('alpha', 'sheen') if m.get(q)})
    sc = []                                                                    # brightest corner for each kind of light
    for g in GR: q = R[g]; sc.append(1e-3 if q is None else float(max(np.percentile(q[0].max(2), 99.7), *[np.percentile(v.max(1), 99.0) for v in q[1].values()])))
    e8 = lambda a, s: (np.sqrt(np.clip(a / s, 0, 1)) * 255 + .5).astype(np.uint8); lum = np.median(sum(R[g][0] @ [.3, .59, .11] for g in GR if R[g] is not None)[F['mask']]); H['exp'] = round(float(rm.meta.get('want', .30) / max(lum, 1e-4)), 5); H['sc'] = [round(s, 5) for s in sc]
    def geo(P, N, U, I, T, light=None, L=None, M=None):
        n = len(P); lo, hi = U.min(0), U.max(0); sp = np.maximum(hi - lo, 1e-6); pm = float(np.abs(P).max()) + 1e-6; d = dict(n=n, i=len(I) * 3, s=pm, uv=[round(float(v), 6) for v in (*lo, *sp)], P=put(np.c_[np.round(P / pm * 32767), np.zeros(n)].astype(np.int16)), N=put(np.c_[np.round(N * 127), np.zeros(n) if M is None else np.round(M * 127)].astype(np.int8)), U=put(np.round((U - lo) / sp * 65535).astype(np.uint16)), I=put(I.astype(np.uint32 if n > 65535 else np.uint16)))
        if T is not None: d['T'] = put(np.c_[e8(T, 1), np.full(n, 255)].astype(np.uint8))
        if light is not None: d['L'] = put(light)
        if L is not None: d['LM'] = put(np.round(np.clip(L, 0, 1) * 65535).astype(np.uint16))
        return d
    vl = lambda name, a, n: np.concatenate([np.c_[e8(R[g][1][name][a:a + n], sc[i]) if R[g] is not None else np.zeros((n, 3), np.uint8), np.zeros(n, np.uint8)] for i, g in enumerate(GR)], 1).astype(np.uint8)
    out = []
    for i, k in enumerate(F['keys']): use(k); f = F['I'][F['mi'] == i]; q, inv = np.unique(f, return_inverse=True); out.append(dict(m=k, **geo(F['P'][q], F['N'][q], F['U'][q], inv.reshape(-1, 3), F['T'][q], None, F['L'][q])))
    H['flat'] = out; H['lm'] = dict(W=F['W'], H=F['H'], q=[None if R[g] is None else put(exact(e8(R[g][0], sc[i]))) for i, g in enumerate(GR)]); by = {}; inst = []
    for p in parts:
        n = len(p['P'])
        if p['mat'] in ('fir', 'leaf'):                                                   # needles catch light from all round; a flat card in the tracer does not
            u = np.clip((p['P'][:, 0] / rm.w + .5) * gx - .5, 0, gx - 1.001); v = np.clip((p['P'][:, 2] / rm.d + .5) * gz - .5, 0, gz - 1.001); a, b = u.astype(int), v.astype(int); fu, fv = (u - a)[:, None], (v - b)[:, None]
            for g in GR:
                if R[g] is None: continue
                q = R[g][1]['probe'].reshape(gz, gx, 6, 3).mean(2); m = q[b, a] * (1 - fu) * (1 - fv) + q[b, a + 1] * fu * (1 - fv) + q[b + 1, a] * (1 - fu) * fv + q[b + 1, a + 1] * fu * fv; w = R[g][1][p['at'][0]]; k = slice(p['at'][1], p['at'][1] + n)
                if ('fir', p['at']) not in rm.done: w[k] = w[k] * 1.4 + m * (.22 if g != 't' else .5) if p['mat'] == 'fir' else w[k] * .5 + m * .62
            rm.done.add(('fir', p['at']))
        if p['mat'] in ('eggshell', 'gloss') and p['at'] not in rm.done:             # paintwork shows every uneven corner, so spread its light a little further
            rm.done.add(p['at'])
            for g in GR:
                if R[g] is not None: w = R[g][1][p['at'][0]]; k = slice(p['at'][1], p['at'][1] + n); w[k] = smoothv(p['P'], p['N'], p['I'], w[k], 8)
        li = vl(p['at'][0], p['at'][1], n); use(p['mat'])
        if 'inst' in p: q = p['inst']; inst.append(dict(n=q['n'], tag=p['tag'], p=[round(float(v), 4) for v in q['p']], r=[round(float(v), 5) for v in q['R'].T.ravel()], k=[round(float(v), 4) for v in q['k']], c=[round(float(v), 4) for v in q['tint']], L=put(li)))
        else: by.setdefault((p['tag'], p['mat']), []).append((p, li))
    P2 = []
    for (tag, m), L in by.items():
        n = 0; I = []
        for p, _ in L: I.append(p['I'] + n); n += len(p['P'])
        P = np.concatenate([p['P'] for p, _ in L]); o = np.zeros(3)
        if tag: o = np.concatenate([p['P'] for (t, _), Q in by.items() if t == tag for p, _ in Q]); o = np.array([(o[:, 0].min() + o[:, 0].max()) / 2, o[:, 1].min(), (o[:, 2].min() + o[:, 2].max()) / 2]); P = P - o
        P2.append(dict(m=m, tag=tag, o=[round(float(v), 4) for v in o], **geo(P, np.concatenate([p['N'] for p, _ in L]), np.concatenate([p['U'] for p, _ in L]), np.concatenate(I), np.concatenate([np.repeat([p['tint']], len(p['P']), 0) for p, _ in L]).astype(float), np.concatenate([l for _, l in L]))))
    H['parts'] = P2; H['inst'] = inst; gl = {}
    for t in glow: gl.setdefault((t[0], t[1]), []).append(t)
    H['glow'] = []
    for (tag, m), L in gl.items():
        n = 0; I = []
        for t in L: I.append(t[6] + n); n += len(t[3])
        H['glow'].append(dict(m=m, tag=tag, **geo(np.concatenate([t[3] for t in L]), np.concatenate([t[4] for t in L]), np.concatenate([t[5] for t in L]), np.concatenate(I), np.concatenate([np.repeat([t[2]], len(t[3]), 0) for t in L]).astype(float)))); m == 'glass' and use(m)
    H['mats'] = mats_; H['probe'] = dict(nx=gx, nz=gz, q=put(np.concatenate([e8(R[g][1]['probe'], sc[i]) if R[g] is not None else np.zeros((len(C) * 6, 3), np.uint8) for i, g in enumerate(GR)], 1).astype(np.uint8)))
    ps = float(np.percentile(pan.max(2), 99.5)); H['pano'] = dict(s=round(ps, 5), q=put(cv2.imencode('.webp', e8(pan, ps)[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 90])[1].tobytes())); H['eye'] = list(rm.meta.get('eye', (0, 1.35, .3)))
    H['lamps'] = [[*[round(float(v), 3) for v in l['p']], *[round(c * l['w'], 3) for c in l['c']], GR.index(l['g'])] for l in rm.lights if not l.get('size') and l['w'] > 3]; H['pts'] = [[round(float(v), 3) for v in p] for p in rm.pts]; H['flames'] = [[round(float(v), 4) for v in f] for f in rm.flames]; H['solids'] = [[[[round(float(v), 3) for v in c] for c in q], round(float(a), 2), round(float(b), 2)] for q, a, b in rm.solids]
    for q in rm.inst:
        if q['solid'] and not q['tag']:
            g = np.load(P_ + q['n'] + '.npz')['P']; lo, hi = (g[:, [0, 2]] * q['k'][[0, 2]]).min(0), (g[:, [0, 2]] * q['k'][[0, 2]]).max(0); c = [(np.array([a, 0, b]) @ q['R'].T + q['p'])[[0, 2]] for a, b in ((lo[0], lo[1]), (hi[0], lo[1]), (hi[0], hi[1]), (lo[0], hi[1]))]; H['solids'].append([[[round(float(v), 3) for v in p] for p in c], round(float(q['p'][1]), 2), round(float(q['p'][1] + g[:, 1].max() * q['k'][1]), 2)])
    j = json.dumps(H, separators=(',', ':'), default=float).encode(); j += b' ' * (-(len(j) + 4) % 4); z = gzip.compress(np.uint32([len(j)]).tobytes() + j + bytes(buf), 9); open(OUT + f'r_{rm.id}.bin', 'wb').write(z)
    for k, m in mats_.items(): paint(k, m)
    for _, m in gl:
        for e in ('', '_d'):
            f = f'{HERE}/tex/{m[5:]}{e}.png'
            if os.path.exists(f): cv2.imwrite(OUT + f'g_{m[5:]}{e}.webp', cv2.imread(f), [cv2.IMWRITE_WEBP_QUALITY, 82])
    tr = sum(len(p['I']) for p in parts) + len(F['I']); print(f'{rm.id}: {len(z) // 1024} KB, {tr // 1000}k tris, draws {len(out) + len(P2) + len(inst) + len(H["glow"])}, paints {len(mats_)}, exposure {H["exp"]}, brightest {H["sc"]}', flush=True)
def pic(b, a, q): z = cv2.imencode('.webp', a, [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes(); o = len(b); b.extend(z); return [o, len(z)]
def box(f, H, b, z): j = json.dumps(H).encode(); j += b' ' * (-(len(j) + 4) % 4); d = np.uint32([len(j)]).tobytes() + j + bytes(b); open(OUT + f, 'wb').write(gzip.compress(d, z) if z else d)
def paint(k, m):
    """save the pictures a paint needs, once"""
    new = lambda f, src: not os.path.exists(OUT + f) or os.path.getmtime(OUT + f) < os.path.getmtime(src)
    if 'p' in m:
        n = m['p']; src = P_ + n + '.npz'
        if new(f'p_{n}.bin', src):
            g = dict(np.load(src)); b = bytearray(); H = {}; [(b.extend(b'\0' * (-len(b) % 4)), H.__setitem__(q, pic(b, cv2.imread(P_ + n + f'_{q}.png'), v))) for q, v in (('c', 82), ('n', 84))]
            for t in ('', 'g'):
                if t + 'P' not in g: continue
                P, N, U, I, M = (g[t + q] for q in 'PNUIM'); s = float(np.abs(P).max()); lo, sp = U.min(0), np.maximum(np.ptp(U, 0), 1e-6); d = dict(n=len(P), i=len(I) * 3, s=s, uv=[float(v) for v in (*lo, *sp)])
                for q, a in (('P', np.c_[np.round(P / s * 32767), np.zeros(len(P))].astype(np.int16)), ('N', np.c_[np.round(N * 127), np.round(np.clip(M, 0, 1) * 127)].astype(np.int8)), ('U', np.round((U - lo) / sp * 65535).astype(np.uint16)), ('I', I.astype(np.uint16 if len(P) < 65536 else np.uint32))): b.extend(b'\0' * (-len(b) % 4)); d[q] = [len(b), a.nbytes]; b.extend(Z(a).tobytes())
                H[t or 'm'] = d
            box(f'p_{n}.bin', H, b, 9)
    elif 't' in m:
        f = 'm_' + m['t'] + '.bin'
        if new(f, HERE + '/mats.py'):
            H = {}; b = bytearray()
            if k.startswith('img:'): a, ro = mats.image(k[4:]); al = nn = None; m['rough'] = ro
            else: a, al, nn, ro = mats.make(k)
            a = (srgb(np.clip(a, 0, 1)) * 255 + .5).astype(np.uint8)[..., ::-1]; a = np.dstack([a, (al * 255).astype(np.uint8)]) if al is not None else a; H['c'] = pic(b, a, 80)
            if nn is not None and nn.shape[0] > 8: r = min(nn.shape[0], 1024); b.extend(b'\0' * (-len(b) % 4)); H['n'] = pic(b, (np.dstack([nn[..., 0], nn[..., 1], ro]) * 255 + .5).astype(np.uint8)[..., ::-1], 80)
            box(f, H, b, 0)
def exact(a):
    """a light map as a lossless picture: a lossy one turns dim ceilings green and pink"""
    import io; from PIL import Image; b = io.BytesIO(); Image.fromarray(a).save(b, 'WEBP', lossless=True, quality=80, method=6); return b.getvalue()
if __name__ == '__main__':
    import rooms, public, pickle
    for i in [a for a in sys.argv[1:] if a not in ('fast', 'look', 'pack', 'probe')]:
        rm = rooms.ROOMS[i](); t = time.time()
        if os.environ.get('PLAIN'): i = 'e' + i; rm.id = 'e' + rm.id      # the same room without its Christmas things
        if 'pack' in sys.argv: S_ = pickle.load(open(f'/tmp/rooms/{i}.pkl', 'rb')); write(rm, *S_); continue
        sc, F, parts, glow, ext, LT, pb = build(rm)
        if 'probe' in sys.argv:                                                 # only the light that falls on people, sampled properly
            q = light(rm, sc, F, parts, ext, LT, 'probe'); S_ = pickle.load(open(f'/tmp/rooms/{i}.pkl', 'rb')); assert S_[4][1:] == pb[1:] and all(q[g] is None or q[g][1]['probe'].shape == S_[3][g][1]['probe'].shape for g in GR), i
            for g in GR:
                if q[g] is not None: S_[3][g][1]['probe'] = q[g][1]['probe']
            pickle.dump(S_, open(f'/tmp/rooms/{i}.pkl', 'wb')); write(rm, *S_); print(f'{i} probes in {time.time() - t:.0f}s', flush=True); continue
        if 'look' in sys.argv:                                                  # just the shapes, evenly lit
            sh = lambda n: (.24 + .16 * n[:, 1:2] + .06 * n[:, 2:3]) * np.ones((1, 3)); R = {g: (np.full((F['H'], F['W'], 3), .30 if g == 'l' else .01, np.float32), {o.name: sh(GEO[o.name][1]) * (1 if g == 'l' else .02) for o in ext}) for g in GR}; pan = np.full((256, 512, 3), .25, np.float32); write(rm, F, parts, glow, R, pb, pan); continue
        R = light(rm, sc, F, parts, ext, LT); pan = pano(rm, sc, glow, ext); F.pop('o'); pickle.dump((F, parts, glow, R, pb, pan), open(f'/tmp/rooms/{i}.pkl', 'wb')); write(rm, F, parts, glow, R, pb, pan); print(f'{i} done in {time.time() - t:.0f}s', flush=True)
