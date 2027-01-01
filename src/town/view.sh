#!/bin/sh
cd /home/claude/game; rm -f $1*.jpg
# town/view.sh prefix W H 'name x z yaw pitch dist' ...   (env RM=1 day / 2 night; dist 0 = player hidden, eye at the spot; a 7th value lifts the eye)
python3 - "$@" <<'P'
import sys,subprocess,os
pre,W,H=sys.argv[1:4]
sh=["-|window.__T0=performance.now(); G.S.hello=1; G.S.told.buy=1; G.start(); G.REAL.still=0; await G.setReal(%s); await new Promise(r=>setTimeout(r,60)); document.querySelector('#hud').style.display='none'; const b=document.querySelector('#banner'); b.style.display='none'; const t=document.querySelector('#toast'); if(t) t.style.display='none'; return [G.REAL.on, Math.round(performance.now()-window.__T0), document.querySelector('#realnote').textContent.slice(0,60)]"%os.environ.get('RM','2')]
FV=os.environ.get('FV','0')
for v in sys.argv[4:]:
    q=v.split(); n,x,z,y,p,d=q[:6]; up=q[6] if len(q)>6 else 0
    sh.append(f"{n}|const D=G.REAL.debug(); await G.REAL.go({x},{z},{y}); G.cam.pitch={p}; G.cam.dist={d}; G.cam.d={d}*.72; for(let i=0;i<12;i++) G.step(.03); if({d}==0){{ G.me.grp.visible=false; const c=G.camera,q=G.pl; c.position.set(q.x,D.ground(q.x,q.z)+1.15+{up},q.z); c.lookAt(q.x-Math.sin({y}),c.position.y-({p}),q.z-Math.cos({y})); if({FV}){{ c.fov={FV}; c.updateProjectionMatrix(); }} D.refill(true); D.grass(); }} D.reenv(); const I=G.renderer.info; I.autoReset=false; I.reset(); return new Promise(r=>setTimeout(()=>{{ G.draw(); r([Math.round(G.pl.x),Math.round(G.pl.z),I.render.calls,I.render.triangles,I.memory.textures,D.tiles.size]) }},0))")
subprocess.run(['python3','real/shot.py',W,H,os.environ.get('SC','1'),pre,*sh])
P
