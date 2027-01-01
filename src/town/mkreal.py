"""Builds src/08c-real.js from the old shader text plus the streaming town code in realtown.js"""
o = open('/home/claude/game/town/old-08c-real.js').read().split('\n')
sh = '\n'.join(o[7:90])                                                     # NOISE .. KIND
sh = sh[:sh.index('  const LIGHT')] and sh
import re
i = sh.index("  const NOISE = `"); j = sh.index("  const LIGHT = `")
sh = """  const NOISE = `float h21(vec2 p){ uvec2 q=uvec2(ivec2(floor(p))+ivec2(1000000))*uvec2(1597334673u,3812015801u); uint n=(q.x^q.y)*1597334673u; return float(n>>8)*(1./16777215.); }
    float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
    float ign(vec2 p){ return fract(52.9829189*fract(dot(floor(p),vec2(.06711056,.00583715)))); }`;
""" + sh[j:]
sh = sh.replace("uniform vec3 uLampP[NL]; ", "").replace("uniform float uAM,uEnvK,uTime,uCut; uniform vec3 uCam;", "uniform float uAM,uEnvK,uTime,uCut,uTA; uniform vec3 uCam,uLO;")
sh = sh.replace("${SCL.toFixed(1)}+vec3(${LO.map(v => v.toFixed(1)).join()})", "160.+uLO")
sh = sh.replace("void main(){ vec3 N=normalize(vN),V=normalize(uCam-vP); float dist", "void main(){ if(uTA<1.&&ign(gl_FragCoord.xy)>uTA) discard; vec3 N=normalize(vN),V=normalize(uCam-vP); float dist")
sh = sh.replace("exp(-d/210.)", "exp(-d/HAZE)").replace("vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.050", "\n    #define HAZE 330.\n    vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.050").replace("exp(-d/620.))*.8", "exp(-d/1500.))*.85")
# more ground
sh = sh.replace("    cloth: { rough: '.95' }", """    kerb2: { ground: 1, tex: 'dash', tile: .9, bump: '.8', code: `{ float j=abs(fract(vU.x/.65+.5)-.5)*.65; alb*=.45+.55*smoothstep(.003,.012,j); }` },
    ashlar: { tex: 'harl', tile: .62, bump: '1.0', mix: '.25', code: `{ vec2 q=vec2(vU.x,vU.y/.218); float r=floor(q.y),w=.33+.24*h21(vec2(r,5.)); q.x=q.x/w+h21(vec2(r,9.))*5.; vec2 id=vec2(floor(q.x),r),f=fract(q); float a0=.5*h21(id+21.); if(f.x<a0){ id.x-=1.; f.x+=1.; a0=.5*h21(id+21.); } float a1=1.+.5*h21(id+vec2(1.,0.)+21.), ex=min(f.x-a0,a1-f.x)*w,ey=min(f.y,1.-f.y)*.218,e=min(ex,ey);
      vec2 fq=fwidth(vU); float fr_=max(fq.x,fq.y),fw=1.-smoothstep(.012,.05,fr_),f2=1.-smoothstep(.10,.34,fr_),a=h21(id+11.),b=h21(id+31.); alb*=mix(vec3(1.),mix(vec3(1.20,1.08,.88),vec3(.70,.72,.76),smoothstep(.30,1.,a))*(.80+.36*b),f2); alb*=mix(1.,.90+.20*vn(vU*8.+id*7.),fw); alb*=mix(1.,mix(.42,1.,smoothstep(.003,.011,e)),fw);
      float sx=f.x-a0<a1-f.x?-1.:1.,sy=f.y<.5?-1.:1.; n=normalize(n+(T*sx*(1.-smoothstep(.004,.020,ex))+B*sy*(1.-smoothstep(.004,.020,ey)))*.55*fw); }` },
    ash2: { tex: 'harl', tile: .62, bump: '.45', mix: '.12', code: `{ vec2 q=vec2(vU.x,vU.y/.345); float r=floor(q.y),w=.62+.42*h21(vec2(r,5.)); q.x=q.x/w+h21(vec2(r,9.))*5.; vec2 id=vec2(floor(q.x),r),f=fract(q); float ex=min(f.x,1.-f.x)*w,ey=min(f.y,1.-f.y)*.345,e=min(ex,ey);
      vec2 fq=fwidth(vU); float fr_=max(fq.x,fq.y),fw=1.-smoothstep(.014,.05,fr_),f2=1.-smoothstep(.14,.45,fr_),a=h21(id+11.),b=h21(id+31.); alb*=mix(vec3(1.),mix(vec3(1.07,1.02,.94),vec3(.90,.92,.95),a)*(.91+.16*b),f2); alb*=mix(1.,.93+.14*vn(vU*7.+id*3.),fw); alb*=mix(1.,mix(.58,1.,smoothstep(.002,.008,e)),fw);
      float sk=smoothstep(.46,.86,vn(vec2(vU.x*1.15,vU.y*.20)+3.)*.62+vn(vec2(vU.x*4.2,vU.y*.55))*.38); alb*=mix(vec3(1.),vec3(.60,.58,.57),sk*.62); alb*=.93+.14*vn(vU*.45);
      float sx=f.x<.5?-1.:1.,sy=f.y<.5?-1.:1.; n=normalize(n+(T*sx*(1.-smoothstep(.003,.012,ex))+B*sy*(1.-smoothstep(.003,.012,ey)))*.35*fw); }` },
    vclad: { rough: '.55', noDirt: 1, code: `{ float x=vU.x/.145,f=abs(fract(x)-.5),fx=fwidth(x),fw=1.-smoothstep(.25,.7,fx); alb*=mix(.93,mix(1.04,.70,smoothstep(.30,.44,f)),fw); n=normalize(n+T*sign(fract(x)-.5)*smoothstep(.24,.36,f)*(1.-smoothstep(.40,.5,f))*.8*fw); alb*=.94+.12*vn(vec2(vU.x*.9,vU.y*.3)); }` },
    pblock: { tex: 'harl', tile: .8, bump: '.8', mix: '.08', code: `{ vec2 q=vec2(vU.x/.31,vU.y/.157); float r=floor(q.y); q.x+=.5*mod(r,2.); vec2 f=fract(q); float ex=min(f.x,1.-f.x)*.31,ey=min(f.y,1.-f.y)*.157,e=min(ex,ey); vec2 fq=fwidth(vU); float fw=1.-smoothstep(.010,.04,max(fq.x,fq.y)); alb*=mix(1.,mix(.80,1.,smoothstep(.002,.008,e)),fw); n=normalize(n+(T*(f.x<.5?-1.:1.)*(1.-smoothstep(.003,.012,ex))+B*(f.y<.5?-1.:1.)*(1.-smoothstep(.003,.012,ey)))*.5*fw); }` },
    mud: { ground: 1, tex: 'grass', tile: 1.3, bump: '1.4', mix: '.5', noDirt: 1, code: `{ vec3 t2=texture2D(uD2,vU/1.9).rgb/.22; float w=vn(vP.xz*.9)*.6+vn(vP.xz*3.1)*.4; alb=mix(alb,alb*vec3(1.22,1.06,.82)*t2,smoothstep(.3,.7,w)); alb*=.75+.5*vn(vP.xz*.23); }` },
    pitch: { ground: 1, tex: 'grass', tile: 1.5, bump: '1.', mix: '.4', noDirt: 1, code: `alb*=.86+.28*step(.5,fract(vP.x*.09));` },
    tar: { ground: 1, shine: 1, tex: 'road', tile: 1.9, bump: '1.', mix: '.3', code: `{ float w=vn(vP.xz*.9)*.6+vn(vP.xz*3.)*.4; alb*=.8+.4*w; }` },
    slab: { ground: 1, tex: 'dash', tile: 1.4, bump: '.7', mix: '.3', code: `{ vec2 q=vP.xz/vec2(.43,.43); q.x+=step(.5,fract(q.y*.5))*.5; vec2 f=abs(fract(q)-.5); float e=max(f.x,f.y); vec2 fq=fwidth(vP.xz/.43); float fw=1.-smoothstep(.15,.5,max(fq.x,fq.y)); alb*=1.+(.26*h21(floor(q))-.13)*fw; alb*=mix(.96,mix(1.,.42,smoothstep(.470,.488,e)),fw); }` },
    mono: { ground: 1, tex: 'dash', tile: 1.1, bump: '.8', mix: '.2', code: `{ vec2 q=vP.xz/.071; float r=floor(q.y); q.x=q.x*.5+.5*mod(r,2.); vec2 f=abs(fract(q)-.5); vec2 fq=fwidth(vP.xz/.071); float fw=1.-smoothstep(.2,.6,max(fq.x,fq.y)); alb*=.97+(.5*h21(floor(q))-.25)*fw; alb*=mix(.84,mix(1.,.38,smoothstep(.40,.47,max(f.x*1.02,f.y))),fw); }` },
    pave2: { ground: 1, shine: 1, tex: 'road', tile: 1.12, bump: '.75', mix: '.15', code: `{ float w=vn(vP.xz*.6)*.55+vn(vP.xz*2.1)*.45; alb*=.82+.36*w; alb*=mix(vec3(1.),vec3(1.05,1.,.92),vn(vP.xz*.11+5.)); }` },
    patch: { ground: 1, shine: 1, lift: 1, tex: 'road', tile: 1.2, bump: '.7', mix: '.12', code: `alb*=.88+.24*vn(vP.xz*2.7);` },
    grate: { ground: 1, lift: 1, rough: '.5', code: `{ vec2 e=abs(vU-.5); float b=max(smoothstep(.17,.23,abs(fract(vU.x*6.)-.5)),smoothstep(.05,.03,e.y)); b=max(b,step(.42,max(e.x,e.y))); alb*=mix(.10,1.,b); }` },
    chips: { ground: 1, tex: 'rubble2', tile: .34, bump: '1.5', mix: '.2', code: `alb*=.8+.4*vn(vP.xz*17.);` },
    water: { ground: 1, shine: 1, nosnow: 1, noDirt: 1, rough: '.12', only: 0, code: `{ vec2 q=vec2(vU.x*1.6,vU.y*.9-uTime*.75); float a=vn(q*2.6)+.5*vn(q*6.1+uTime*.4),b=vn(q.yx*2.9+4.)+.5*vn(q*5.3-uTime*.5); n=normalize(N+vec3(a-.75,0.,b-.75)*.34); float rf=smoothstep(.62,.85,vn(vU*vec2(.8,.33))); float fo=smoothstep(.70,.95,vn(q*vec2(3.1,2.2))*.6+vn(q*7.7)*.4+rf*.34-.10); alb=mix(vec3(.020,.017,.012),vec3(.62,.65,.67),fo); rough=mix(.07,.7,fo); spec=.03; }` },
    canal: { ground: 1, shine: 1, nosnow: 1, noDirt: 1, rough: '.08', only: 0, code: `{ vec2 q=vP.xz; float a=vn(q*.9+uTime*.11)+.5*vn(q*2.7-uTime*.17),b=vn(q.yx*1.0+7.-uTime*.09)+.5*vn(q.yx*2.4+uTime*.15); n=normalize(N+vec3(a-.75,0.,b-.75)*.045); alb=vC.rgb*(.8+.4*vn(q*.21)); rough=.06; spec=.04;\n#ifdef NIGHT\n float ic=smoothstep(.50,.60,vn(q*.23)*.62+vn(q*1.3)*.26+vn(q*5.1)*.12); alb=mix(alb,vec3(.20,.23,.25)*(.7+.6*vn(q*2.1)),ic*.75); rough=mix(rough,.42,ic); n=normalize(mix(n,N,ic));\n#endif\n }` },
    river: { ground: 1, shine: 1, nosnow: 1, noDirt: 1, rough: '.10', only: 0, code: `{ vec2 q=vP.xz+vec2(-.42,-.9)*uTime*.22; float a=vn(q*.42+uTime*.13)+.5*vn(q*1.35-uTime*.21)+.25*vn(q*3.7+uTime*.4),b=vn(q.yx*.47+7.-uTime*.12)+.5*vn(q.yx*1.5+uTime*.24)+.25*vn(q.yx*3.9-uTime*.37); float d_=length(uCam-vP),k_=mix(.17,.05,smoothstep(20.,260.,d_)); n=normalize(N+vec3(a-.87,0.,b-.87)*k_); alb=vC.rgb; rough=mix(.09,.26,smoothstep(20.,320.,d_)); spec=.04; }` },
    cloth: { rough: '.95' }""")
sh = sh.replace("cov=${k.nosnow ? '0.'", "cov=${k.nosnow ? '0.'")
sh = sh.replace("${k.ground ? `vec3 m=(mq.x", "${k.ground && !k.nosnow ? `vec3 m=(mq.x").replace("${k.ground ? `float wet=1.-cov;", "${k.ground && !k.nosnow ? `float wet=1.-cov;").replace("${k.ground ? `else { alb*=", "${k.ground && !k.nosnow ? `else { alb*=")
sh = sh.replace('const VERT = `attribute vec4 aL;', 'const VERT = `uniform vec3 uLO; attribute vec4 aL;')
# walls: a little weather, no mould
sh = sh.replace("alb*=1.-vC.a*(.34*smoothstep(.42,.85,s)+.16*smoothstep(.5,.9,big)); alb*=1.+(big-.5)*.16;", "float st_=vn(vec2(vU.x*3.1,vU.y*.09)+7.); alb*=1.-vC.a*(.17*smoothstep(.45,.9,s)*mix(1.,st_*1.5,step(hor,.6))+.10*smoothstep(.5,.9,big)); alb*=1.+(big-.5)*.12;")
sh = sh.replace("*2.4*smoothstep(9.,2.,dist)", "*1.2*smoothstep(6.,1.2,dist)").replace("step(.93,g)", "step(.982,g)")
# compacted ruts are smooth
sh = sh.replace("n=normalize(mix(n,ns,cov));", "n=normalize(mix(n,normalize(mix(ns,bn,${k.ground ? 'smoothstep(.93,.5,m.r)*.6' : '0.'})),cov));")
# snow: cleaner, softly drifted, with real footprints where people walked
sh = sh.replace("mix(1.,dot(sd,vec3(.33)),.45); sa*=1.-trod*(.12+.20*z);", "mix(1.,dot(sd,vec3(.33)),.13)*(.93+.14*vn(vP.xz*.37)); sa*=1.-trod*(.06+.12*z)-.30*fp; { float cp=smoothstep(.93,.50,m.r)*${k.ground ? '1.' : '0.'}; sa=mix(sa,sa*vec3(.60,.61,.64)*(.86+.28*z),cp); }")
sh = sh.replace("vec2 q=sn.xy*.9+ln.xy*mix(1.15,.5,trod);", """vec2 q=sn.xy*.45+ln.xy*mix(1.15,.7,trod)+(vec2(vn(vP.xz*.9+31.),vn(vP.xz*.9+77.))-.5)*.5; float fp=0.;
          ${k.ground ? `if(trod>.09&&dist<15.){ vec2 kc=floor(vP.xz/5.5); float wd=h21(kc+.5)*6.283; mat2 W=mat2(cos(wd),-sin(wd),sin(wd),cos(wd)); vec2 c=(W*(vP.xz-kc*5.5))*vec2(4.3,2.7)+kc*41.,id=floor(c); c.y+=.5*mod(id.x,2.); id=floor(c); float a=(h21(id+17.)-.5)*.9,o=smoothstep(15.,7.,dist)*step(h21(id+9.),min(trod,.46)*.95-.10); vec2 f=fract(c)-.5-(vec2(h21(id+3.),h21(id+5.))-.5)*.18; f/=vec2(4.3,2.7); f=mat2(cos(a),-sin(a),sin(a),cos(a))*f/vec2(.047,.118); if(h21(id+1.)>.75) f.y=-f.y; vec2 e1=(f-vec2(0.,.34))/vec2(1.,.66),e2=(f+vec2(0.,.70))/vec2(.80,.34); float r1=length(e1),r2=length(e2),r=min(r1,r2); vec2 e=r1<r2?e1:e2; float rim=smoothstep(.55,.95,r)*smoothstep(1.45,1.,r); fp=o*(1.-smoothstep(.70,1.08,r))*.8; vec2 g=((e/max(r,.01))*mat2(cos(a),-sin(a),sin(a),cos(a)))*W; q=mix(q,q*.5+g*rim*1.25,o*step(r,1.45)*(.55+.45*h21(id+21.))); }  { }` : ''}""")
h = """// ============================================================ the photo-real town (Settings, "Photo-real town")
// All of Duntocher north of the main road, Hardgate and Faifley, on a snowy Christmas Eve or by day. Made in advance by town/gen
// (Python): footprints and streets from OpenStreetMap, ground heights from EU-DEM, surfaces from scanned CC0 materials, every lamp's and
// window's light worked out beforehand. It is cut into tiles that load as you walk, so nothing here is fetched until it is needed.
const REAL = { on: false, mode: 0, busy: false, base: 'real/' };        // mode: 0 off, 1 day, 2 snowy night
{
  const SUNC = 'vec3(3.35,3.08,2.62)';
"""
def sub(a, b):
    global sh
    assert a in sh, a[:80]; sh = sh.replace(a, b)
sub("return c>.1?(.4+1.9*(1.-c*c))*clamp((c-.1)/.14,0.,1.)*(.55+.45*c):0.;", "return c>.16?(.4+1.9*(1.-c*c))*clamp((c-.16)/.20,0.,1.)*(.55+.45*c):0.;")
sub("road: { ground: 1, shine: 1, tex: 'road', tile: 2.1,", "road: { ground: 1, shine: 1, tex: 'road', tile: 1.5,")
sub("tex: 'harl', tile: 1.25, bump: '1.5', mix: '.35' }", "tex: 'harl', tile: 1.25, bump: '1.5', mix: '.14' }"); sub("tex: 'dash', tile: 1.15, bump: '1.5', mix: '.35' }", "tex: 'dash', tile: 1.15, bump: '1.5', mix: '.14' }")
sub("alb*=.8+.45*vn(vP.xz*.12); }`, noDirt: 1 }", "alb*=.8+.45*vn(vP.xz*.12); float st=smoothstep(.42,.62,length(N.xz)); if(st>0.) alb=mix(alb,vC.rgb*texture2D(uD,(abs(N.x)>abs(N.z)?vP.zy:vP.xy)/1.5).rgb/.22*.9,st); }`, noDirt: 1 }")
sub("tex: 'brick', tile: 1.5, bump: '1.', mix: '.3' }", "tex: 'brick', tile: 1.5, bump: '1.', mix: '.10' }")
sub("alb*=.7+.6*smoothstep(.3,.42,r);", "alb*=.90+.22*smoothstep(.3,.42,r);")
sub("envAt(Rg,.02),clamp(f,0.,.95));", "envAt(Rg,.09),clamp(f,0.,.92));")
sub("vec3 e=envAt(Rg,.02);", "vec3 e=envAt(Rg,.09);")
sub("(tx*1.9+.10)*vC.rgb*1.75", "(tx*1.9+.06)*vC.rgb*1.5")
sub("float kd=clamp(max(dot(n,Ld),0.)/max(dot(N,Ld),.22),0.,2.4);", "float kd=clamp(max(dot(n,Ld),0.)/max(dot(N,Ld),mix(.22,.42,cov)),0.,mix(2.4,1.55,cov));")
i_ = sh.index('      #ifdef NIGHT\n      ${k.blend && k.ground'); sh = sh[:i_] + sh[i_:].replace("pow(1.-nv,5.); vec3 sp=", "pow(1.-nv,5.); fr*=1.-.78*cov; vec3 sp=", 1)
sub("vec3 envAt(vec3 d,float r){ return uEnvK>0.?textureLod(uEnv,d,r*7.).rgb:vec3(.5,.62,.8); }", "vec3 envAt(vec3 d,float r){ vec3 q=uEnvK>0.?textureLod(uEnv,d,r*7.).rgb:vec3(.5,.62,.8); return q.x+q.y+q.z<900.?q:vec3(.05); }      // a bad pixel must not feed on itself: the reflections are drawn with the last reflections")
# the scooter's headlight: a warm cone on whatever it points at
sub("#define HAZE 330.", """uniform vec4 uHL,uTL; uniform vec3 uHD,uHS;
    vec3 headL(vec3 p,vec3 n){ if(uHL.w<.01) return vec3(0.); vec3 o=vec3(0.); bool two=dot(uHS,uHS)>1e-4;
      for(int i=0;i<2;i++){ if(i==1&&!two) break; vec3 l=uHL.xyz+uHS*(i==0?1.:-1.)-p; float d2=dot(l,l); if(d2>2500.) continue; l*=inversesqrt(d2+.001); float c=dot(-l,uHD),s=two?smoothstep(.86,.99,c)*.72+smoothstep(.62,.95,c)*.16:smoothstep(.80,.985,c)*.8+smoothstep(.60,.93,c)*.2; o+=vec3(1.,.93,.80)*(uHL.w*3.2*s*(.22+.78*max(dot(n,l),0.))*(two?smoothstep(2500.,300.,d2)/(2.2+d2*.034):smoothstep(1600.,200.,d2)/(1.6+d2*.055))); }
      if(uTL.w>.01){ vec3 q=uTL.xyz-p; float r2=dot(q,q); if(r2<30.) o+=vec3(1.,.045,.025)*uTL.w*(.2+.8*max(dot(n,q*inversesqrt(r2+.001)),0.))*smoothstep(30.,4.,r2)/(.35+r2*1.3); } return o; }
    #define HAZE 330.""")
sub("mix(1.+.35*(n.y-N.y),kd,dw*.92)*ao;", "mix(1.+.35*(n.y-N.y),kd,dw*.92)*ao; dif+=alb*headL(vP,n)*ao;")
open('/home/claude/game/src/08c-real.js', 'w').write(h + sh + '\n' + open('/home/claude/game/town/realtown.js').read())
