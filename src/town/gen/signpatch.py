"""paint some signs of the first sheet over again in place, leaving the layout alone. python3 signpatch.py name name ..."""
import sys, json, cv2, numpy as np, signs, art, cairocffi as cairo
H, T = signs.H, signs.T; F = H + '/../out/sheet.webp'; img = cv2.imread(F); HH, SZ = img.shape[:2]; SG = json.load(open(T + 'signs.json')); fns = {n: (w, h, f) for n, w, h, f in art.items}
for n in sys.argv[1:]:
    u0, v0, u1, v1, _ = SG[n]; x, y, w, h = round(u0 * SZ), round((1 - v1) * HH), round((u1 - u0) * SZ), round((v1 - v0) * HH); w0, h0, fn = fns[n]; P = 6
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w + 2 * P, h + 2 * P); c = cairo.Context(s); c.save(); c.translate(P, P); c.rectangle(0, 0, w, h); c.clip(); c.scale(w / w0, h / h0); fn(c, w0, h0); c.restore(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h + 2 * P, -1, 4)[:, :w + 2 * P, :3].copy(); a[P:P+h, :P] = a[P:P+h, P:P+1]; a[P:P+h, P+w:] = a[P:P+h, P+w-1:P+w]; a[:P] = a[P]; a[P+h:] = a[P+h-1]; f = a.astype(np.float32) * (1 - (.10 * np.maximum(0, 1 - np.linspace(0, 1, h + 2 * P)[:, None, None] * 5)))
    img[y-P:y+h+P, x-P:x+w+P] = np.clip(f, 0, 255); print(n, x, y, w, h); cv2.imwrite(f'/tmp/p_{n}.png', img[y:y+h, x:x+w])
cv2.imwrite(F, img, [cv2.IMWRITE_WEBP_QUALITY, 92])
