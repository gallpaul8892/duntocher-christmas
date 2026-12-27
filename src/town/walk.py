"""walk.py x z yaw speed frames [dt] [W H] : walks from a spot, keeps every frame in /tmp/w_###.jpg, then finds where frames disagree with their neighbours"""
import sys, os, subprocess, glob, cv2, numpy as np
x, z, y, sp, n = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); dt = float(sys.argv[6]) if len(sys.argv) > 6 else 1 / 30; W, H = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (900, 520); snow = os.environ.get('SNOW', '0')
[os.remove(f) for f in glob.glob('/tmp/w_*.jpg')]
sh = [f"-|G.start(); await G.setReal({os.environ.get('RM', '2')}); await new Promise(r=>setTimeout(r,60)); document.querySelector('#hud').style.display='none'; document.querySelector('#banner').style.display='none'; const t=document.querySelector('#toast'); if(t) t.style.display='none'; await G.REAL.go({x},{z},{y}); G.cam.pitch=.08; G.cam.dist=4; for(let i=0;i<14;i++) G.step(.03); const D=G.REAL.debug(); if({snow}==0&&G.REAL.flakes) G.REAL.flakes.visible=false; return 1"]
sh += [f"{i:03d}|G.stick.y={-1 if sp else 0}; G.S.run={1 if sp > 4 else 0}; if({snow}==0&&G.REAL.flakes) G.REAL.flakes.visible=false; G.step({dt}); return null" for i in range(n)]
subprocess.run(['python3', 'real/shot.py', str(W), str(H), '1', '/tmp/w_', *sh], cwd='/home/claude/game')
F = [cv2.imread(f).astype(np.float32) for f in sorted(glob.glob('/tmp/w_*.jpg'))]; print(len(F), 'frames'); mean = np.zeros(F[0].shape[:2], np.float32); worst = []
for i in range(1, len(F) - 1): d = np.abs(F[i] - (F[i - 1] + F[i + 1]) / 2).max(2); d = cv2.GaussianBlur(d, (0, 0), 2); mean = np.maximum(mean, d); worst.append((float(np.percentile(d, 99.7)), i))
worst.sort(reverse=True); print('worst frames', [(i, round(v, 1)) for v, i in worst[:8]]); hm = cv2.applyColorMap(np.clip(mean * 4, 0, 255).astype(np.uint8), cv2.COLORMAP_INFERNO); i = worst[0][1]
cv2.imwrite('/tmp/s.jpg', np.vstack([np.hstack([F[i - 1], F[i]]), np.hstack([F[i + 1], hm.astype(np.float32)])]), [cv2.IMWRITE_JPEG_QUALITY, 88])
