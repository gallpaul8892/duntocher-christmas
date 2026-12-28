"""Ready-made CC0 models (Poly Haven) cut down to size for a phone: python3 props.py name...  ->  /tmp/rooms/props/name.npz + colour and normal/rough pictures"""
import bpy, sys, os, glob, json, math, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import tess, nrm; from mats import lin, srgb
RAW, OUT = '/tmp/ph/raw/', '/tmp/rooms/props/'
BUD = dict(Sofa_01=4100, GothicBed_01=9000, vintage_grandfather_clock_01=6000, Chandelier_01=11000, Chandelier_02=11000, Chandelier_03=12000, vintage_cabinet_01=11000, dining_chair_02=3600, throw_pillows_01=3000, electric_stove=9000, mantel_clock_01=4500, tea_set_01=7000, carrot_cake=3000, strawberry_chocolate_cake=3500, brass_candleholders=5000, wine_bottles_01=4500, bar_chair_round_01=3600, CashRegister_01=5000, dartboard=1800, book_encyclopedia_set_01=5000, side_table_tall_01=2600, wooden_bowl_01=1500, food_apple_01=500, bananas=1800, food_lime_01=300, food_pears_asian_01=500, food_pomegranate_01=500, lemon=300, yellow_onion=600, wicker_basket_01=6000, wicker_basket_02=4000, wooden_barrels_01=6000, wine_barrel_01=3500, hanging_picture_frame_01=900, hanging_picture_frame_02=900, hanging_picture_frame_03=1500, fancy_picture_frame_01=900, fancy_picture_frame_02=4500, old_bed_frame=9000, chess_set=9000, wooden_stool_01=2400, wooden_stool_02=2400, pot_enamel_01=1800, brass_pot_01=1200, brass_pan_01=900, vintage_electric_kettle=3000, television_02=2300, marble_bust_01=4000, desk_lamp_arm_01=4500, modern_wooden_cabinet=5000, modern_coffee_table_02=3500, gothic_coffee_table=6000, drawer_cabinet=6000, ornate_mirror_01=5000, Rockingchair_01=6000, Lantern_01=4000, wooden_lantern_01=4000, garden_gnome=3000, rubber_boots=5000, treasure_chest=7000, vintage_oil_lamp=3500, wooden_candlestick=1500, long_life_food=1200, croissant=900, jug_01=1500, ceramic_vase_01=1500, ceramic_vase_02=1500, ceramic_vase_03=1500, antique_ceramic_vase_01=1500, brass_vase_01=1600, boombox=4000, ukulele=3000, Ukulele_01=3000, hanging_industrial_lamp=3000, round_wooden_table_01=3200, round_wooden_table_02=2600, painted_wooden_sofa=3200, vintage_microscope=5000, vintage_suitcase=3000, globe=3000)
SMALL = 256
def go(name):
    bpy.ops.wm.read_factory_settings(use_empty=True); f = glob.glob(f'{RAW}{name}/1k/*.gltf')
    if not f: print('MISSING', name); return
    J = json.load(open(f[0])); amode = {m['name']: m.get('alphaMode', 'OPAQUE') for m in J.get('materials', [])}; d = os.path.dirname(f[0]) + '/'; bpy.ops.import_scene.gltf(filepath=f[0]); obs = [o for o in bpy.data.objects if o.type == 'MESH']; dg = bpy.context.evaluated_depsgraph_get()
    img = lambda i: d + J['images'][J['textures'][i]['source']]['uri']
    M = [m['name'] for m in J.get('materials', [])]; TX = []
    for m in J.get('materials', []):
        p = m.get('pbrMetallicRoughness', {}); q = lambda k, s=p: img(s[k]['index']) if k in s else None; TX.append(dict(c=q('baseColorTexture'), r=q('metallicRoughnessTexture'), n=q('normalTexture', m), cf=p.get('baseColorFactor', [1, 1, 1, 1]), mf=p.get('metallicFactor', 1), rf=p.get('roughnessFactor', 1), a=m.get('alphaMode', 'OPAQUE')))
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); me = o.data; n0 = sum(len(p.vertices) - 2 for p in me.polygons); B = BUD.get(name, 6000)
    if n0 > B: md = o.modifiers.new('d', 'DECIMATE'); md.ratio = B / n0; md.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier='d')
    md = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t'); me = o.data; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(42)) if n0 > B else None
    nl = len(me.loops); co = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); vi = np.zeros(nl, int); me.loops.foreach_get('vertex_index', vi); no = np.zeros(nl * 3); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3); uv = np.zeros(nl * 2); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); mi = np.zeros(len(me.polygons), int); me.polygons.foreach_get('material_index', mi); names = [m.name.split('.')[0] if m else '' for m in me.materials]
    slot = [next((k for k, q in enumerate(M) if q == (me.materials[i].name if me.materials[i] else '')), next((k for k, q in enumerate(M) if q.split('.')[0] == nm), 0)) for i, nm in enumerate(names)]; mi = np.array([slot[i] for i in mi]); lm = np.repeat(mi, 3)
    # each paint gets its own corner of one picture
    use = sorted(set(mi.tolist())); vis = [k for k in use if TX[k]['a'] != 'BLEND']; n = max(1, math.ceil(math.sqrt(len(vis)))); R = SMALL if n0 < 900 and max(o.dimensions) < .35 else 512; R = 1024 if n >= 3 else R; c = R // n; at = np.zeros((R, R, 3), np.float32); an = np.zeros((R, R, 3), np.float32); an[:] = (.5, .5, .6); mt = np.zeros(nl); U = uv.copy(); wrapu = 0
    for j, k in enumerate(vis):
        x, y = j % n * c, j // n * c; t = TX[k]; L = lambda p: cv2.imread(p)[..., ::-1].astype(np.float32) / 255; z = lambda a: cv2.resize(a, (c, c), interpolation=cv2.INTER_AREA); col = lin(z(L(t['c']))) * np.array(t['cf'][:3]) if t['c'] else np.ones((c, c, 3), np.float32) * np.array(t['cf'][:3]); nn = z(L(t['n'])) if t['n'] else np.full((c, c, 3), (.5, .5, 1), np.float32); rm = L(t['r']) if t['r'] and os.path.exists(t['r']) else np.ones((8, 8, 3), np.float32) * [1, .45 / max(.05, t['rf']), 0 if t['r'] else 1]; s = lm == k; q = uv[s]; fl = np.floor(np.repeat(q.reshape(-1, 3, 2).min(1), 3, 0) + 1e-4)
        if len(vis) > 1 or np.ptp(q) > 1.02: wrapu = max(wrapu, float((q - fl).max()))
        q = q - fl; q01 = np.clip(q, 0, 1) if len(vis) > 1 else q; h, w = rm.shape[:2]; mt[s] = rm[np.clip(((1 - q01[:, 1] % 1.0001) * (h - 1)).astype(int), 0, h - 1), np.clip((q01[:, 0] % 1.0001 * (w - 1)).astype(int), 0, w - 1), 2] * t['mf']; at[y:y + c, x:x + c] = col; an[y:y + c, x:x + c] = np.dstack([nn[..., 0], nn[..., 1], z(rm)[..., 1] * t['rf']]); e = .6 / c if n > 1 else 0; U[s] = np.stack([(x + np.clip(q01[:, 0], e, 1 - e) * c) / R, 1 - (y + (1 - np.clip(q01[:, 1], e, 1 - e)) * c) / R], 1) if n > 1 else q01
    P = co[vi][:, [0, 2, 1]] * [1, 1, -1]; N = no[:, [0, 2, 1]] * [1, 1, -1]; big = np.ptp(P, 0).max()
    if big > 20: P = P / 100
    keep = np.isin(lm, vis); gl = ~keep; res = {}
    lo, hi = P[keep].min(0), P[keep].max(0); P = P - [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2]
    for tag, s in (('', keep), ('g', gl)):
        if not s.any(): continue
        K = np.round(np.concatenate([P[s] * 2e4, N[s] * 60, U[s] * 4096, mt[s][:, None] * 8], 1)).astype(np.int64); _, ix, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); p_, n_, u_, i_, m_ = tess(P[s][ix], nrm(N[s][ix]), U[s][ix], inv.reshape(-1, 3), min(.30, max(.16, big / (100 if big > 20 else 1) * .16)) * (1.8 if n0 > 8000 else 1) if tag == '' else 9, mt[s][ix][:, None]); a = np.linalg.norm(np.cross(p_[i_[:, 1]] - p_[i_[:, 0]], p_[i_[:, 2]] - p_[i_[:, 0]]), axis=1) > 1e-10; res.update({tag + 'P': p_, tag + 'N': n_, tag + 'U': u_, tag + 'I': i_[a], tag + 'M': m_[:, 0]})
    np.savez(OUT + name + '.npz', **res); cv2.imwrite(OUT + name + '_c.png', (srgb(np.clip(at, 0, 1)) * 255 + .5).astype(np.uint8)[..., ::-1]); cv2.imwrite(OUT + name + '_n.png', (np.clip(an, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1])
    print(f'{name}: tris {n0} -> {len(res["I"])} verts {len(res["P"])} glass {len(res.get("gI", []))} size {np.ptp(res["P"], 0).round(2)} tex {R}/{n} metal {mt[keep].mean():.2f} wrap {wrapu:.2f}', flush=True)
if __name__ == '__main__':
    for n in sys.argv[1:]:
        if n != '-f' and (not os.path.exists(OUT + n + '.npz') or '-f' in sys.argv): go(n)
