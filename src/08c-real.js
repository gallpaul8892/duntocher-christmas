// ============================================================ the photo-real town (Settings, "Photo-real town")
// All of Duntocher north of the main road, Hardgate and Faifley, on a snowy Christmas Eve or by day. Made in advance by town/gen
// (Python): footprints and streets from OpenStreetMap, ground heights from EU-DEM, surfaces from scanned CC0 materials, every lamp's and
// window's light worked out beforehand. It is cut into tiles that load as you walk, so nothing here is fetched until it is needed.
const REAL = { on: false, mode: 0, busy: false, base: 'real/' };        // mode: 0 off, 1 day, 2 snowy night
{
  const SUNC = 'vec3(3.35,3.08,2.62)';
  const NOISE = `float h21(vec2 p){ uvec2 q=uvec2(ivec2(floor(p))+ivec2(1000000))*uvec2(1597334673u,3812015801u); uint n=(q.x^q.y)*1597334673u; return float(n>>8)*(1./16777215.); }
    float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
    float ign(vec2 p){ return fract(52.9829189*fract(dot(floor(p),vec2(.06711056,.00583715)))); }`;
  const LIGHT = `
    #ifdef NIGHT
    #define SKYG .19
    #else
    #define SKYG 1.95
    #endif
    uniform sampler2D uLS,uLA,uGS,uGA,uPS,uSky; uniform samplerCube uEnv; uniform mat4 uPM; uniform vec4 uG0,uG1; uniform vec3 uSun; uniform float uAM,uEnvK,uTime,uCut,uTA; uniform vec3 uCam,uLO;
    vec2 gUV(vec2 p){ return vec2((dot(p,uG1.xy)-uG0.x)*uG0.z,(dot(p,uG1.zw)-uG0.y)*uG0.w); }
    vec3 skyAt(vec3 d){ float a=atan(d.x,d.z)-atan(uSun.x,uSun.z); vec3 c=texture2D(uSky,vec2(fract(.5-a/6.28318),clamp(asin(clamp(d.y,0.,1.))/1.5708,.004,.996))).rgb; return c*c*4.*SKYG; }
    vec3 envAt(vec3 d,float r){ vec3 q=uEnvK>0.?textureLod(uEnv,d,r*7.).rgb:vec3(.5,.62,.8); return q.x+q.y+q.z<900.?q:vec3(.05); }      // a bad pixel must not feed on itself: the reflections are drawn with the last reflections
    
    #ifdef NIGHT
    uniform sampler2D uMask,uSnD,uSnN,uLump; uniform vec3 uNear[4]; uniform vec3 uLampC; uniform float uLampI,uPSk;
    
    uniform vec4 uHL,uTL; uniform vec3 uHD,uHS;
    vec3 headL(vec3 p,vec3 n){ if(uHL.w<.01) return vec3(0.); vec3 o=vec3(0.); bool two=dot(uHS,uHS)>1e-4;
      for(int i=0;i<2;i++){ if(i==1&&!two) break; vec3 l=uHL.xyz+uHS*(i==0?1.:-1.)-p; float d2=dot(l,l); if(d2>2500.) continue; l*=inversesqrt(d2+.001); float c=dot(-l,uHD),s=two?smoothstep(.86,.99,c)*.72+smoothstep(.62,.95,c)*.16:smoothstep(.80,.985,c)*.8+smoothstep(.60,.93,c)*.2; o+=vec3(1.,.93,.80)*(uHL.w*3.2*s*(.22+.78*max(dot(n,l),0.))*(two?smoothstep(2500.,300.,d2)/(2.2+d2*.034):smoothstep(1600.,200.,d2)/(1.6+d2*.055))); }
      if(uTL.w>.01){ vec3 q=uTL.xyz-p; float r2=dot(q,q); if(r2<30.) o+=vec3(1.,.045,.025)*uTL.w*(.2+.8*max(dot(n,q*inversesqrt(r2+.001)),0.))*smoothstep(30.,4.,r2)/(.35+r2*1.3); } return o; }
    #define HAZE 330.
    vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.050,.062,.092),1.-exp(-d/HAZE)); }
    float lampPat(float c){ return c>.16?(.4+1.9*(1.-c*c))*clamp((c-.16)/.20,0.,1.)*(.55+.45*c):0.; }
    #else
    vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.62,.72,.86),(1.-exp(-d/1500.))*.85); }
    #endif
    `;
  const VERT = `uniform vec3 uLO; attribute vec4 aL; attribute vec4 aC; varying vec3 vP,vN; varying vec2 vU; varying vec4 vC; varying vec4 vL;
    void main(){ vec3 p=position*160.+uLO; vP=p; vN=normal; vU=uv; vC=vec4(aC.rgb*aC.rgb,aC.a*1.275); vL=vec4(aL.xy,floor(aL.z*65535.+.5),aL.w); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
  const FRAG = k => `precision highp float; varying vec3 vP,vN; varying vec2 vU; varying vec4 vC; varying vec4 vL; uniform sampler2D uD,uD2,uN,uA; uniform float uTile; ${NOISE}${LIGHT}
    float shadeMe(vec3 p){ vec4 q=uPM*vec4(p,1.); vec3 c=q.xyz/q.w*.5+.5; if(any(lessThan(c.xy,vec2(.02)))||any(greaterThan(c.xy,vec2(.98)))||c.z<.30||c.z>.62) return 1.; float s=0.; for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) s+=texture2D(uPS,c.xy+vec2(i,j)*.007).a; return 1.-s/9.; }
    void main(){ if(uTA<1.&&ign(gl_FragCoord.xy)>uTA) discard; vec3 N=normalize(vN),V=normalize(uCam-vP); float dist=length(uCam-vP);
      float sun=0.; vec3 amb;
      #ifdef NIGHT
      vec3 E,Dv; vec2 mq=gUV(vP.xz); bool gnd=vL.z>.5&&vL.z<1.5; if(vL.z>1.5){ E=vec3(vL.xy,vL.w); Dv=vec3(0.); } else if(gnd){ E=texture2D(uGA,mq).rgb; Dv=texture2D(uGS,mq).rgb*2.-1.; if(mq.x<.002||mq.x>.998||mq.y<.004||mq.y>.996){ E=vec3(.165,.185,.225); Dv=vec3(0.,.4,0.); } } else { E=texture2D(uLA,vL.xy).rgb; Dv=texture2D(uLS,vL.xy).rgb*2.-1.; } E*=E*uAM; float dw=min(length(Dv),1.); vec3 Ld=Dv/max(dw,.001); amb=E;
      #else
      if(vL.z>1.5){ sun=vL.x; amb=vec3(.86,.97,1.17)*vL.y*uAM; } else { vec2 q=vL.z>.5?gUV(vP.xz):vL.xy; bool g=vL.z>.5; vec3 a=g?texture2D(uGA,q).rgb:texture2D(uLA,q).rgb; amb=a*a*uAM; sun=g?texture2D(uGS,q).r:texture2D(uLS,q).r; if(g&&(q.x<.002||q.x>.998||q.y<.002||q.y>.998)){ sun=1.; amb=vec3(.52,.64,.86); } }
      #endif
      vec3 T=abs(N.y)>.98?vec3(1,0,0):normalize(cross(vec3(0,1,0),N)),B=cross(N,T); vec3 alb=vC.rgb; float rough=${k.rough || '.75'},spec=.04,ao=1.; vec3 n=N; vec3 add=vec3(0.); float alpha=1.;
      ${k.tex ? `vec2 tu=vU/uTile; vec3 t=texture2D(uD,tu).rgb/.22; float l2=dot(texture2D(uD,tu*.31+.37).rgb,vec3(.33))/.22;
      t*=mix(1.,clamp(l2,.55,1.6),${k.mix || '.4'}); alb*=t; vec3 nm=texture2D(uN,tu*${k.ns || '1.'}).rgb; vec2 xy=(nm.rg*2.-1.)*${k.bump || '1.'}; n=normalize(N+T*xy.x+B*xy.y); rough=clamp(nm.b*${k.rk || '1.'},.3,1.);` : ''}
      ${k.code || ''}
      #ifdef NIGHT
      float cov=0.; vec3 em=vec3(0.);
      { float z=vn(vP.xz*2.1)*.5+vn(vP.xz*6.7)*.3+vn(vP.xz*21.)*.2;
        ${k.ground && !k.nosnow ? `vec3 m=(mq.x<.002||mq.x>.998||mq.y<.004||mq.y>.996)?vec3(1.,0.,.2):texture2D(uMask,mq).rgb; float e=(texture2D(uMask,mq+uG1.xz*uG0.zw*.09).r-m.r),e2=(texture2D(uMask,mq+uG1.yw*uG0.zw*.09).r-m.r); cov=smoothstep(.10,.42,m.r+(z-.5)*.55*(1.-m.r*.55))*smoothstep(.35,.6,N.y); float trod=m.g; vec3 bn=normalize(N+vec3(-e,0.,-e2)*1.1*(1.-m.r*.5));` : k.snow ? `cov=1.; float trod=0.; vec3 m=vec3(1.,0.,0.),bn=N;` : `cov=${k.nosnow ? '0.' : 'smoothstep(.42,.72,N.y+(z-.5)*.6)+smoothstep(.80,.97,z+.24*(vn(vU*vec2(3.,1.2))-.5))*.0'}; float trod=0.; vec3 m=vec3(1.,0.,0.),bn=N;`}
        if(cov>.003){ vec2 su=vP.xz+vP.y*.3; vec3 sd=texture2D(uSnD,su/1.9).rgb/.22; vec3 sn=texture2D(uSnN,su/1.9).rgb*2.-1.,ln=texture2D(uLump,su/2.7).rgb*2.-1.; vec2 q=sn.xy*.45+ln.xy*mix(1.15,.7,trod)+(vec2(vn(vP.xz*.9+31.),vn(vP.xz*.9+77.))-.5)*.5; float fp=0.;
          ${k.ground ? `if(trod>.09&&dist<15.){ vec2 kc=floor(vP.xz/5.5); float wd=h21(kc+.5)*6.283; mat2 W=mat2(cos(wd),-sin(wd),sin(wd),cos(wd)); vec2 c=(W*(vP.xz-kc*5.5))*vec2(4.3,2.7)+kc*41.,id=floor(c); c.y+=.5*mod(id.x,2.); id=floor(c); float a=(h21(id+17.)-.5)*.9,o=smoothstep(15.,7.,dist)*step(h21(id+9.),min(trod,.46)*.95-.10); vec2 f=fract(c)-.5-(vec2(h21(id+3.),h21(id+5.))-.5)*.18; f/=vec2(4.3,2.7); f=mat2(cos(a),-sin(a),sin(a),cos(a))*f/vec2(.047,.118); if(h21(id+1.)>.75) f.y=-f.y; vec2 e1=(f-vec2(0.,.34))/vec2(1.,.66),e2=(f+vec2(0.,.70))/vec2(.80,.34); float r1=length(e1),r2=length(e2),r=min(r1,r2); vec2 e=r1<r2?e1:e2; float rim=smoothstep(.55,.95,r)*smoothstep(1.45,1.,r); fp=o*(1.-smoothstep(.70,1.08,r))*.8; vec2 g=((e/max(r,.01))*mat2(cos(a),-sin(a),sin(a),cos(a)))*W; q=mix(q,q*.5+g*rim*1.25,o*step(r,1.45)*(.55+.45*h21(id+21.))); }  { }` : ''} vec3 Ts=abs(bn.y)>.98?vec3(1,0,0):normalize(cross(vec3(0,1,0),bn)),Bs=cross(bn,Ts); vec3 ns=normalize(bn+(Ts*q.x+Bs*q.y)*.62);
          vec3 sa=vec3(.80,.82,.86)*mix(1.,dot(sd,vec3(.33)),.13)*(.93+.14*vn(vP.xz*.37)); sa*=1.-trod*(.06+.12*z)-.30*fp; { float cp=smoothstep(.93,.50,m.r)*${k.ground ? '1.' : '0.'}; sa=mix(sa,sa*vec3(.60,.61,.64)*(.86+.28*z),cp); } sa=mix(sa,vec3(.30,.30,.31),(1.-smoothstep(.25,.95,cov))*.65*m.b); 
          ${k.ground && !k.nosnow ? `float wet=1.-cov; alb*=mix(1.,.42,wet*m.b+.15); rough=mix(rough,mix(.42,.21,smoothstep(.3,.7,z)),m.b*wet); n=normalize(mix(n,N,.55*m.b));` : ''}
          alb=mix(alb,sa,cov); n=normalize(mix(n,normalize(mix(ns,bn,${k.ground ? 'smoothstep(.93,.5,m.r)*.6' : '0.'})),cov)); rough=mix(rough,.62,cov); }
        ${k.ground && !k.nosnow ? `else { alb*=mix(1.,.42,m.b+.15); rough=mix(rough,mix(.40,.20,smoothstep(.3,.7,z)),m.b); n=normalize(mix(n,N,.55*m.b)); }` : ''}
      }
      #endif
      ${k.noDirt ? '' : `{ float hor=abs(N.y); vec2 q=mix(vec2(vU.x*1.7,vU.y*.22),vP.xz*.55,step(.6,hor)); float s=vn(q*1.6+7.)*.6+vn(q*4.7)*.4; float big=vn(vP.xz*.21+vP.y*.17+3.); float st_=vn(vec2(vU.x*3.1,vU.y*.09)+7.); alb*=1.-vC.a*(.17*smoothstep(.45,.9,s)*mix(1.,st_*1.5,step(hor,.6))+.10*smoothstep(.5,.9,big)); alb*=1.+(big-.5)*.12; }`}
      #ifdef NIGHT
      ${k.blend && k.ground ? 'alpha*=1.-cov;' : ''}
      E*=1.-(1.-shadeMe(vP))*uPSk*min(1.,dw*1.25); float kd=clamp(max(dot(n,Ld),0.)/max(dot(N,Ld),mix(.22,.42,cov)),0.,mix(2.4,1.55,cov)); vec3 dif=alb*E*mix(1.+.35*(n.y-N.y),kd,dw*.92)*ao; dif+=alb*headL(vP,n)*ao;
      if(cov>.5){ float g=h21(floor(vP.xz*95.)+floor(vP.y*40.)); vec3 gn=normalize(n+(vec3(h21(floor(vP.zx*95.)),h21(floor(vP.xz*95.)+3.),h21(floor(vP.xz*95.)+9.))-.5)*1.5); add+=E*step(.982,g)*pow(max(dot(reflect(-V,gn),Ld),0.),26.)*1.2*smoothstep(6.,1.2,dist); }
      float nv=max(dot(n,V),.05); vec3 R=reflect(-V,n); float fr=spec+(max(1.-rough,spec)-spec)*pow(1.-nv,5.); fr*=1.-.78*cov; vec3 sp=envAt(R,rough)*fr*(1.-rough*.7)*ao*1.1;
      ${k.shine ? `for(int i=0;i<4;i++){ vec3 l=uNear[i]-vP; float d2=dot(l,l); l*=inversesqrt(d2); float nl=max(dot(n,l),0.); if(nl<=0.) continue; vec3 Hh=normalize(V+l); float nh=max(dot(n,Hh),0.),vh=max(dot(V,Hh),0.),a2=pow(max(rough,.2),4.); float D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)),F=spec+(1.-spec)*pow(1.-vh,5.); float G=.25/(mix(nl,1.,rough*.5)*mix(nv,1.,rough*.5)+.04); sp+=uLampC*(uLampI*lampPat(l.y)/(d2+.3))*nl*min(D*F*G,26.)*(1.-cov)*1.6; }` : ''}
      vec3 col=dif+sp+add; ${(k.postN ?? k.post) || ''}
      gl_FragColor=vec4(hazed(col,vP-uCam),alpha);
      #else
      sun*=shadeMe(vP);
      float nl=max(dot(n,uSun),0.); vec3 dif=alb*(amb*(1.+.45*(n.y-N.y))*ao+${SUNC}*nl*sun);
      vec3 Hh=normalize(V+uSun); float nh=max(dot(n,Hh),0.),nv=max(dot(n,V),.05),vh=max(dot(V,Hh),0.),a2=rough*rough*rough*rough; float D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)); float F=spec+(1.-spec)*pow(1.-vh,5.); float G=.25/(mix(nl,1.,rough*.5)*mix(nv,1.,rough*.5)+.05);
      vec3 sp=${SUNC}*nl*sun*min(D*F*G,6.); float fr=spec+(max(1.-rough,spec)-spec)*pow(1.-nv,5.); vec3 R=reflect(-V,n); sp+=envAt(R,rough)*fr*(1.-rough*.75)*ao*clamp(dot(amb,vec3(.6)),0.,1.);
      vec3 col=dif+sp+add; ${k.post || ''}
      gl_FragColor=vec4(hazed(col,vP-uCam),alpha);
      #endif
    }`;
  const KIND = {
    road: { ground: 1, shine: 1, tex: 'road', tile: 1.5, bump: '1.1', mix: '.25', code: `{ float w=vn(vP.xz*.35)*.6+vn(vP.xz*1.3)*.4; alb*=.86+.30*w; }` },
    buff: { ground: 1, shine: 1, tex: 'road', tile: 1.7, bump: '1.2', mix: '.2', code: `{ float w=vn(vP.xz*.5)*.6+vn(vP.xz*2.3)*.4; alb*=.82+.34*w; alpha=smoothstep(.16,.42,w+.25-vC.a*.12); }`, blend: 1, noDirt: 1 },
    pave: { ground: 1, shine: 1, tex: 'pave', tile: 2.9, bump: '.9', mix: '.35', code: `{ float w=vn(vP.xz*.6)*.55+vn(vP.xz*2.1)*.45; alb*=.80+.42*w; vec2 q=vP.xz*.17; float pt=step(.68,h21(floor(vec2(dot(q,vec2(.94,-.34)),dot(q,vec2(.34,.94))*2.)))); alb*=1.-.13*pt; }` },
    grass: { ground: 1, tex: 'grass', tile: 1.5, bump: '1.3', mix: '.5', code: `{ vec3 t2=texture2D(uD2,vU/2.6).rgb/.22; float w=smoothstep(.38,.75,vn(vP.xz*.55)*.6+vn(vP.xz*1.9)*.4); alb=mix(alb,vec3(.105,.112,.036)*t2,w*.5); alb*=.8+.45*vn(vP.xz*.12); float st=smoothstep(.42,.62,length(N.xz)); if(st>0.) alb=mix(alb,vC.rgb*texture2D(uD,(abs(N.x)>abs(N.z)?vP.zy:vP.xy)/1.5).rgb/.22*.9,st); }`, noDirt: 1 },
    kerb: { ground: 1, tex: 'dash', tile: .9, bump: '.8' }, rubble: { tex: 'rubble', tile: 1.18, bump: '1.1', mix: '.3' }, rubble2: { tex: 'rubble2', tile: 1.55, bump: '1.4', mix: '.4', code: 'alb=mix(alb,vec3(.055,.06,.03),smoothstep(.62,.9,vn(vP.xz*1.1+vP.y*2.))*.5);' }, brick: { tex: 'brick', tile: 1.5, bump: '1.', mix: '.10' },
    harl: { tex: 'harl', tile: 1.25, bump: '1.5', mix: '.14' }, dash: { tex: 'dash', tile: 1.15, bump: '1.5', mix: '.14' }, plain: { tex: 'plain', tile: 1.6, bump: '.8', rk: '.8' }, slate: { tex: 'slate', tile: 3.0, bump: '1.4', rk: '.9', mix: '.45' }, tile: { tex: 'slate', tile: 4.3, bump: '1.8', mix: '.4' }, felt: { tex: 'road', tile: 2 }, shut: { tex: 'shut', tile: 1.3, bump: '1.2', rk: '.8', mix: '.1' },
    kerb2: { ground: 1, tex: 'dash', tile: .9, bump: '.8', code: `{ float j=abs(fract(vU.x/.65+.5)-.5)*.65; alb*=.45+.55*smoothstep(.003,.012,j); }` },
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
    canal: { ground: 1, shine: 1, nosnow: 1, noDirt: 1, rough: '.08', only: 0, code: `{ vec2 q=vP.xz; float a=vn(q*.9+uTime*.11)+.5*vn(q*2.7-uTime*.17),b=vn(q.yx*1.0+7.-uTime*.09)+.5*vn(q.yx*2.4+uTime*.15); n=normalize(N+vec3(a-.75,0.,b-.75)*.045); alb=vC.rgb*(.8+.4*vn(q*.21)); rough=.06; spec=.04;
#ifdef NIGHT
 float ic=smoothstep(.50,.60,vn(q*.23)*.62+vn(q*1.3)*.26+vn(q*5.1)*.12); alb=mix(alb,vec3(.20,.23,.25)*(.7+.6*vn(q*2.1)),ic*.75); rough=mix(rough,.42,ic); n=normalize(mix(n,N,ic));
#endif
 }` },
    river: { ground: 1, shine: 1, nosnow: 1, noDirt: 1, rough: '.10', only: 0, code: `{ vec2 q=vP.xz+vec2(-.42,-.9)*uTime*.22; float a=vn(q*.42+uTime*.13)+.5*vn(q*1.35-uTime*.21)+.25*vn(q*3.7+uTime*.4),b=vn(q.yx*.47+7.-uTime*.12)+.5*vn(q.yx*1.5+uTime*.24)+.25*vn(q.yx*3.9-uTime*.37); float d_=length(uCam-vP),k_=mix(.17,.05,smoothstep(20.,260.,d_)); n=normalize(N+vec3(a-.87,0.,b-.87)*k_); alb=vC.rgb; rough=mix(.09,.26,smoothstep(20.,320.,d_)); spec=.04; }` },
    cloth: { rough: '.95' }, trim: { rough: '.5' }, metal: { shine: 1, rough: '.45' },
    clad: { rough: '.7', code: `{ float y=fract(vU.y*7.); n=normalize(N+B*(y-.5)*-.35); alb*=.72+.28*smoothstep(0.,.14,y); ao=smoothstep(0.,.1,y)*.4+.6; }` },
    tact: { ground: 1, rough: '.8', code: `{ vec2 q=fract(vU*21.)-.5; float r=length(q); n=normalize(N+(T*q.x+B*q.y)*2.2*smoothstep(.2,.3,r)*smoothstep(.42,.34,r)); vec2 e=abs(fract(vU*3.5)-.5); alb*=.9+.1*step(max(e.x,e.y),.485); alb*=.85+.3*h21(floor(vU*3.5)); }` },
    iron: { ground: 1, rough: '.5', code: `{ vec2 q=abs(fract(vU*9.)-.5); float r=max(q.x,q.y); n=normalize(N+(T*(q.x-.25)+B*(q.y-.25))*.7); alb*=.90+.22*smoothstep(.3,.42,r); vec2 e=abs(vU-.5); alb*=step(max(e.x,e.y),.47)*.7+.3; }` },
    paint: { ground: 1, rough: '.62', tex: 'road', tile: 2.1, bump: '.8', mix: '.0', blend: 1, noDirt: 1, code: `{ float w=vn(vP.xz*9.)*.45+vn(vP.xz*31.)*.35+vn(vP.xz*1.7)*.2; float lum=dot(t,vec3(.33)); alb=vC.rgb*(.72+.28*lum)*(.82+.3*vn(vP.xz*2.6)); alpha=smoothstep(vC.a*.62,vC.a*.62+.22,w+(lum-1.)*.10+.10)*.95; }` },
    sign: { nosnow: 1, rough: '.45', noDirt: 1, code: 'alb=texture2D(uA,vU).rgb*.92;', postN: 'col+=texture2D(uA,vU).rgb*vC.rgb*vec3(1.35,1.24,1.02);' },
    snow: { snow: 1, noDirt: 1 }, print: { ground: 1, noDirt: 1, blend: 1, only: 2, postN: `{ vec2 q=vU*2.-1.; float s=min(length((q-vec2(.42,0.))/vec2(.56,.92)),length((q-vec2(-.62,0.))/vec2(.34,.74))); float a=smoothstep(1.02,.82,s); float tread=.8+.2*step(.5,fract(vU.x*7.)); col=vec3(.50,.52,.57)*E*mix(.55,.85,smoothstep(.4,1.,s))*tread+vec3(.9)*E*smoothstep(.93,1.0,s)*.12; alpha=a*(.55+.35*vC.r); }` },
    glass: { nosnow: 1, rough: '.5', noDirt: 1, code: 'alb=texture2D(uA,vU).rgb*.72; sun*=.35;', postN: `{ vec3 tx=texture2D(uA,vU).rgb; vec2 w=vec2(vn(vP.xy*1.9+vP.z*1.7),vn(vP.zy*1.7+9.))-.5; vec3 g=normalize(N+T*w.x*.018+B*w.y*.018),Rg=reflect(-V,g); float f=.07+.93*pow(1.-max(dot(g,V),0.),4.); col=mix(tx*E*.5+(tx*1.9+.06)*vC.rgb*1.5,envAt(Rg,.09),clamp(f,0.,.92)); float fz=smoothstep(.55,1.,length(fract(vU*vec2(7.,5.))-.5)*1.1+vn(vP.xy*9.+vP.z*7.)*.5-.25); col+=vec3(.5,.55,.62)*E*fz*.0; }`, post: `{ vec2 w=vec2(vn(vP.xy*1.9+vP.z*1.7),vn(vP.zy*1.7+9.))-.5; vec3 g=normalize(N+T*w.x*.018+B*w.y*.018),Rg=reflect(-V,g); float f=.09+.91*pow(1.-max(dot(g,V),0.),4.); vec3 e=envAt(Rg,.09); col=mix(col,e,clamp(f,0.,.95)); col+=${SUNC}*sun*pow(max(dot(Rg,uSun),0.),900.)*18.; }` },
    clear: { nosnow: 1, rough: '.3', noDirt: 1, blend: 1, post: '{ vec3 Rg=reflect(-V,N); float f=.10+.9*pow(1.-abs(dot(N,V)),4.); col=envAt(Rg,.05)*.9+vec3(.05); alpha=f*.75+.07; }' },
    glow: { nosnow: 1, noDirt: 1, post: 'col=vC.rgb*2.6;', postN: 'col=vC.rgb*mix(3.2,9.,step(.9,vC.r));' }
  };
  const X0 = -672, Z0 = -768, TS = 96, VX = -24, NX = 56, NZ = 40, SEC = 384, SM = .7114, GM = 3, NEAR = touch ? 86 : 104, DROP = touch ? 116 : 138;
  let RS, kit, tre, far, uni, finR, ps, saved, cube, cubeB, have = 0, night = false, vis, visT, lastPool = [1e9, 0, 0, 0]; const T = {}, own = [], tiles = new Map(), pools = {}, mats = {}, zero = new THREE.Vector3();
  // ---------------------------------------------------------------- the small things: one shader for all of them
  const KV = `attribute vec4 aC,aQ; attribute vec2 aS; attribute uvec4 i0,i1,i2,i3; uniform vec4 uF; varying vec3 vP,vN,vC,vA,vB; varying vec2 vU,vL; varying float vD; flat varying vec4 vR,vG,vW; flat varying ivec4 vI; flat varying vec4 vM; ${NOISE}${LIGHT}
    vec4 u8(uint v){ return vec4(float(v&255u),float((v>>8)&255u),float((v>>16)&255u),float(v>>24))/255.; }
    void main(){ vec4 a=uintBitsToFloat(i0),b=uintBitsToFloat(i1),A=u8(i2.x),B=u8(i2.y); int part=int(aQ.z*255.+.5); vec3 p=position; float d=length(a.xyz-uCam); vD=d;
      if(d>uF.w+.5||d<uF.x-.5
      #ifndef NIGHT
        ||part==5
      #endif
      ){ gl_Position=vec4(2.,2.,2.,1.); return; }
      #if MODE==1
        p.xy+=vec2(aS.x*b.z,aS.y*b.w);
      #elif MODE==2
        p*=b.z;
      #else
        p*=b.z/${SM};
      #endif
      #ifdef SWAY
        { vec2 q=a.xz; float k=clamp(position.y,0.,1.),s=vn((q+p.xz)*.13+uTime*.35)-.5; p.x+=s*SWAY*k*k; p.z+=(vn((q.yx+p.zx)*.17-uTime*.3)-.5)*SWAY*.75*k*k; if(part==8) p.y+=sin(uTime*2.1+(p.x+q.x)*2.3+(p.z+q.y)*1.9)*.007; }
      #endif
      p.y+=p.x*a.w; vec2 U=b.xy; vP=a.xyz+vec3(U.x*p.x-U.y*p.z,p.y,U.y*p.x+U.x*p.z);
      #if MODE==1 && defined(NIGHT)
        if(part==5) vP.y-=.016*smoothstep(.40,.75,vn(vP.xz*1.9));      // the snow on a rail is not even
      #endif
      vN=vec3(U.x*normal.x-U.y*normal.z,normal.y,U.y*normal.x+U.x*normal.z); vU=uv; vC=aC.rgb*aC.rgb; float tn=aC.a; vA=A.rgb*A.rgb; vB=B.rgb*B.rgb; vL=aC.rg; if(part!=8&&part!=9&&part!=4) vC*=tn>.75?vB:tn>.25?vA:vec3(1.);
      vR=vec4(unpackSnorm2x16(i2.z),unpackSnorm2x16(i2.w))*3.; vG=vec4(unpackSnorm2x16(i3.x),unpackSnorm2x16(i3.y))*3.; vW=vec4(unpackSnorm2x16(i3.z),unpackSnorm2x16(i3.w))*3.; vI=ivec4(part,int(A.a*255.+.5),int(B.a*255.+.5),int(h21(floor(a.xz*7.))*255.)); vM=vec4(aQ.x,aQ.y,aQ.w,B.a); 
      #if MODE==1
        if(part!=8) vL=vec2(0.);
      #endif
      gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`;
  const KF = `precision highp float; varying vec3 vP,vN,vC,vA,vB; varying vec2 vU,vL; varying float vD; flat varying vec4 vR,vG,vW; flat varying ivec4 vI; flat varying vec4 vM; uniform vec4 uF; uniform sampler2D uKit,uKitA,uLeaf,uBk,uBkN; ${NOISE}${LIGHT}
    vec4 kt(vec2 u){ return vec4(texture2D(uKit,u).rgb,texture2D(uKitA,u).r); }
    vec3 sh(vec3 n){ vec4 q=vec4(n,1.); return max(vec3(dot(vR,q),dot(vG,q),dot(vW,q)),vec3(0.)); }
    const vec3 PAL[8]=vec3[8](vec3(1.,.60,.26),vec3(1.,.68,.34),vec3(1.,.52,.20),vec3(1.,.76,.46),vec3(.95,.84,.66),vec3(.75,.82,1.),vec3(1.,.45,.30),vec3(1.,.70,.42));
    void main(){ float g=ign(gl_FragCoord.xy); if(uF.w<900.&&g<smoothstep(uF.z,uF.w,vD)) discard; if(uF.y>0.&&g>=smoothstep(uF.x,uF.y,vD)) discard;
      int part=vI.x; vec3 N=normalize(vN),V=normalize(uCam-vP); float ao=vM.z,rough=max(vM.x,.04),spec=vM.y; vec3 alb=vC,add=vec3(0.),n=N; float alpha=1.; vec3 L1=vec3(dot(vec3(vR.x,vG.x,vW.x),vec3(.33)),dot(vec3(vR.y,vG.y,vW.y),vec3(.33)),dot(vec3(vR.z,vG.z,vW.z),vec3(.33))); float vsun=vM.w;
      #ifdef LEAFY
      if(part==8){ vec4 t=texture2D(uLeaf,vU); vec2 sz=vec2(2048.,1536.),dx=dFdx(vU*sz),dy=dFdy(vU*sz); float mip=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy))));
        #ifdef NIGHT
        float a=uCut>.3?t.a*(1.+mip*.55):t.a*1.3; if(a<max(uCut,.14)) discard; if(!gl_FrontFacing&&dot(N,V)<0.) N=-N; vec3 e=sh(normalize(N*.7+V*.25)); vec3 c=t.rgb*e*(.30+.70*vL.y)*.95;
        #if MODE==1
        float sn=smoothstep(.30,.55,min(t.r,min(t.g,t.b))); c=mix(mix(vec3(dot(c,vec3(.33))),c,.8)*vA*.62,c,sn);
        #endif
        gl_FragColor=vec4(hazed(c,vP-uCam),clamp(a,0.,1.)); return;
        #else
        float a=t.a*(1.+mip*.28); a=(a-.42)/max(fwidth(a),.001)+.5; if(a<uCut) discard; float nl=dot(N,uSun),w=clamp(nl*.62+.38,0.,1.),tr=pow(max(dot(-V,uSun),0.),3.); float rn=float(vI.w)/255.; vec3 al=t.rgb*vec3(.72,.70,.64);
        #if MODE==1
        al*=vA*1.22;
        #else
        al*=mix(vec3(1.16,1.04,.72),vec3(.74,.86,.84),rn)*(.84+.32*fract(rn*7.3));
        #endif
         vec3 e=sh(N); vec3 c=al*(e*(.25+.75*vL.y)*1.05+${SUNC}*vL.x*vsun*w*.62)+al*vec3(1.2,1.2,.3)*${SUNC}*vL.x*vsun*(.07+.5*tr); gl_FragColor=vec4(hazed(c,vP-uCam),clamp(a,0.,1.)); return;
        #endif
      }
      if(part==9){ vec2 u=vec2(vU.x*2.,vU.y*24.); vec3 t=texture2D(uBk,u).rgb/.22*vec3(.105,.092,.068),nm=texture2D(uBkN,u).rgb,T=normalize(cross(vec3(0,1,.01),N)),B=cross(N,T); vec2 q=nm.rg*2.-1.; n=normalize(N+T*q.x*1.2+B*q.y*1.2); t=mix(t,vec3(.05,.06,.025),smoothstep(.5,.8,vn(vP.xz*3.+vP.y))*.4);
        #ifdef NIGHT
        float sc=smoothstep(.46,.66,max(N.y*1.25,dot(N,vec3(-.62,.10,.70))*.60)+(vn(vP.xz*8.+vP.y*3.)-.5)*.50+(vn(vec2(vP.x*23.+vP.z*17.,vP.y*11.))-.5)*.45); t=mix(t*.8,vec3(.80,.82,.86),sc); gl_FragColor=vec4(hazed(t*(sh(n)*(.4+.6*vL.y)+headL(vP,n)),vP-uCam),1.); return;
        #else
        gl_FragColor=vec4(hazed(t*(sh(n)*(.3+.7*vL.y)+${SUNC}*vL.x*vsun*max(dot(n,uSun),0.)),vP-uCam),1.); return;
        #endif
      }
      if(part==10){ float w=vn(vP.xz*9.+vP.y*7.)*.6+vn(vP.xz*31.+vP.y*23.)*.4; alb=vA*(.6+.8*w); alb=mix(alb,vec3(.05,.065,.022),smoothstep(.45,.75,N.y*.6+w*.5)*.7); rough=.7; vec3 rq=vec3(vn(vP.zy*5.),vn(vP.xz*5.),vn(vP.xy*5.))-.5; n=normalize(N+rq*.7); spec=.03;
        #ifdef NIGHT
        { float sc=smoothstep(.30,.52,N.y+(w-.5)*.5); alb=mix(alb*.8,vec3(.80,.82,.86),sc); n=normalize(mix(n,N,sc*.6)); rough=mix(rough,.8,sc); }
        #endif
        }
      #endif
      vec3 T=abs(N.y)>.98?vec3(1,0,0):normalize(cross(vec3(0,1,0),N)),Bt=cross(N,T); float gl=0.,wear=vn(vP.xz*2.3+vP.y*1.7)*.6+vn(vP.xz*9.+vP.y*7.)*.4;
      if(part==0||part==7){ alb*=.84+.30*wear; if(part==7){ float w=vn((vP.xz+vP.y*.7)*60.); alb*=.82+.36*w; } }
      if(part==1){ int k=vI.y; vec3 Vt=vec3(dot(V,T),dot(V,Bt),max(dot(V,N),.2)); vec2 u=clamp(vU-Vt.xy/Vt.z*.055,.004,.996); vec4 t=kt(vec2((float(k%8)+u.x)*.125,1.-(float(k/8)+1.-u.y)*.125)); int cd=vI.z; vec2 w=vec2(vn(vP.xy*1.9+vP.z*1.7),vn(vP.zy*1.7+9.))-.5; vec3 gn=normalize(N+T*w.x*.018+Bt*w.y*.018),Rg=reflect(-V,gn);
        #ifdef NIGHT
        float lv=float(cd&15)/15.; vec3 pc=PAL[(cd>>4)&7]; float f=.06+.94*pow(1.-max(dot(gn,V),0.),4.4); vec3 c=t.rgb*(sh(N)*.45+pc*lv*2.7)+t.rgb*t.a*3.; c=mix(c,envAt(Rg,.08),clamp(f,0.,.92)); float fr=smoothstep(.42,.5,max(abs(vU.x-.5),abs(vU.y-.5))+.05*vn(vP.xz*40.+vP.y*40.))*smoothstep(.55,.0,vU.y); c=mix(c,vec3(.7,.75,.82)*sh(N),fr*.55); gl_FragColor=vec4(hazed(c,vP-uCam),1.); return;
        #else
        float f=.08+.92*pow(1.-max(dot(gn,V),0.),4.); vec3 c=t.rgb*(sh(N)*.46+${SUNC}*vsun*max(dot(N,uSun),0.)*.18); c=mix(c,envAt(Rg,.08),clamp(f*1.15+.03,0.,.90)); c+=${SUNC}*vsun*pow(max(dot(Rg,uSun),0.),900.)*14.; gl_FragColor=vec4(hazed(c,vP-uCam),1.); return;
        #endif
      }
      if(part==2){ 
        #ifdef CAR
        { int c=int(vM.z*255.+.5); float k=c==1?uLit.x*8.:c==2?uLit.x*2.2:c==3?uLit.y*1.5+uLit.z*6.:c==4?uLit.z*7.:uLit.w; gl_FragColor=vec4(vC*k+vC*.10*sh(N)+envAt(reflect(-V,N),.12)*.06,1.); return; }
        #endif
        #ifdef NIGHT
        gl_FragColor=vec4(hazed(vC*9.,vP-uCam),1.); 
        #else
        gl_FragColor=vec4(hazed(vec3(.55)*(sh(N)+${SUNC}*vsun*max(dot(N,uSun),0.)),vP-uCam),1.);
        #endif
        return; }
      if(part==3){ vec2 u=vU; if(vM.x<.36&&vM.x>.34){ int k=vI.y; u=vec2((float(k)+u.x)*.0625,.625+u.y*.125); } vec4 t=kt(u); alb*=t.rgb; }
      if(part==4){ vec4 t=kt(vU);
        #ifdef PANE
        if(t.a>.20) discard; { vec3 g=gl_FrontFacing?N:-N,q=reflect(-V,g); float f=.05+.95*pow(1.-max(dot(g,V),0.),4.6); vec3 e=envAt(q,.04)*f; e+=sh(g)*.006;
        #ifdef NIGHT
        for(int i=0;i<4;i++){ vec3 l=uNear[i]-vP; float d2=dot(l,l); l*=inversesqrt(d2); e+=uLampC*(uLampI*lampPat(l.y)/(d2+.3))*pow(max(dot(q,l),0.),420.)*.8; }
        #endif
        gl_FragColor=vec4(e,clamp(uTint+f*.8,0.,.97)); return; }
        #endif
        #ifdef CAR
        #ifndef LOW
        if(t.a<.20) discard; if(!gl_FrontFacing){ gl_FragColor=vec4(vec3(.050,.052,.056)*(sh(-N)*.5+.02),1.); return; }
        #endif
        t.a=t.a<.20?t.a:t.a<.7?.5+(t.a-.5)*.5:t.a;
        #endif
        float gs=1.-smoothstep(.10,.26,t.a),pt=smoothstep(.72,.95,t.a); vec3 pc_=max(vA,vec3(.016)); float wp=clamp(t.a*2.-1.,0.,1.); alb=mix(max(t.rgb-wp,0.)+wp*pc_,t.rgb*pc_,smoothstep(.86,.97,wp)); rough=mix(mix(.62,.20,pt),.04,gs); spec=mix(.05,.07,gs); gl=pt+gs>.5?1.:0.; if(t.a>.72){ float sp=h21(floor(vU*vec2(9000.,7000.))); 
        #ifdef CAR
        alb*=.97+.06*sp; }
        #else
        alb*=.92+.16*sp; }
        #endif

        #ifdef NIGHT
        vec3 an=abs(N); an/=an.x+an.y+an.z; float fz=smoothstep(.50,.78,N.y*.72+(vn(vP.zy*6.)*an.x+vn(vP.xz*6.)*an.y+vn(vP.xy*6.)*an.z)*.30+(vn(vP.zy*31.)*an.x+vn(vP.xz*31.)*an.y+vn(vP.xy*31.)*an.z)*.20); fz*=pt;
        #ifdef CAR
        fz*=.025;
        #endif
        alb=mix(alb,vec3(.78,.80,.85),fz*.85); rough=mix(rough,.7,fz); alb=mix(alb,alb*.6+vec3(.10,.095,.085),smoothstep(.55,.0,vP.y-floor(vP.y))*0.);
        #endif
      }
      #ifdef NIGHT
      if(part==5){ vec2 su=vP.xz+vP.y*.3; vec3 sd=texture2D(uSnD,su/1.9).rgb/.22,sn=texture2D(uSnN,su/1.9).rgb*2.-1.,ln=texture2D(uLump,su/2.7).rgb*2.-1.; vec2 q=sn.xy*.5+ln.xy; n=normalize(N+(T*q.x+Bt*q.y)*.55); alb=vec3(.80,.82,.86)*mix(1.,dot(sd,vec3(.33)),.15); rough=.62; }
      #endif
      vec3 E=sh(n)*ao;
      #ifdef NIGHT
      E+=headL(vP,n)*ao;
      #endif
      vec3 col=alb*E; float nv=max(dot(n,V),.05); vec3 R=reflect(-V,n); float fr=spec+(max(1.-rough,spec)-spec)*pow(1.-nv,5.);
      #ifdef NIGHT
      col+=envAt(R,rough)*fr*(1.-rough*.7)*ao*1.1; float lm=dot(E,vec3(.33));
      if(gl>0.||spec>.2){ for(int i=0;i<4;i++){ vec3 l=uNear[i]-vP; float d2=dot(l,l); l*=inversesqrt(d2); float nl=max(dot(n,l),0.); if(nl<=0.) continue; vec3 Hh=normalize(V+l); float nh=max(dot(n,Hh),0.),a2=pow(max(rough,.12),4.),D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)); col+=uLampC*(uLampI*lampPat(l.y)/(d2+.3))*nl*min(D*spec*2.,14.); } }
      if(part==5){ vec3 gn=normalize(n+(vec3(h21(vP.zx*95.),h21(vP.xz*95.+3.),h21(vP.xz*95.+9.))-.5)*1.5); vec3 Ld=normalize(L1+.0001); col+=E*step(.98,h21(vP.xz*95.+floor(vP.y*40.)))*pow(max(dot(reflect(-V,gn),Ld),0.),26.)*1.2*smoothstep(6.,1.2,vD); }
      #else
      float nl=max(dot(n,uSun),0.); vec3 Hh=normalize(V+uSun); float nh=max(dot(n,Hh),0.),a2=pow(max(rough,.12),4.),D=a2/(3.1416*pow(nh*nh*(a2-1.)+1.,2.)); col+=alb*${SUNC}*nl*vsun*ao+${SUNC}*nl*vsun*min(D*spec*2.,8.); col+=envAt(R,rough)*fr*(1.-rough*.75)*ao*clamp(dot(E,vec3(.6)),0.,1.);
      #endif
      gl_FragColor=vec4(hazed(col+add,vP-uCam),alpha); }`;
  // ---------------------------------------------------------------- seen from a distance
  const BV = `attribute vec4 aC; uniform sampler2D uVis; varying vec3 vP,vC; flat varying float vF; ${NOISE}${LIGHT} void main(){ vec3 p=(modelMatrix*vec4(position,1.)).xyz; int id=int(aId*65535.+.5); vF=texelFetch(uVis,ivec2(id/256-64+${-VX},id%256),0).r; vP=p; vC=aC.rgb*aC.rgb*uFS; gl_Position=vF>=.999?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(p,1.); }`.replace('attribute vec4 aC;', 'attribute vec4 aC; attribute float aId; uniform float uFS;');
  const BF = `precision highp float; varying vec3 vP,vC; flat varying float vF; ${NOISE}${LIGHT} void main(){ if(vF>0.&&ign(gl_FragCoord.xy)<vF) discard; gl_FragColor=vec4(hazed(vC,vP-uCam),1.); }`;
  const mk = (vs, fs, u, o = {}) => { const m = new THREE.ShaderMaterial({ uniforms: { ...uni, ...u }, vertexShader: vs, fragmentShader: fs, ...o, defines: { ...(night ? { NIGHT: 1 } : {}), ...o.defines } }); own.push(m); return m; };
  const again = async (f, n = 4) => { for (let i = 1; ; i++) try { return await f(i); } catch (e) { if (i >= n) throw e; await new Promise(r => setTimeout(r, 350 * i * i)); } };   // one dropped file shouldn't lose the town
  const pic = (f, o = {}) => again(i => new Promise((ok, no) => new THREE.TextureLoader().load(REAL.base + f + (i > 1 ? '?' + i : ''), t => { t.wrapS = t.wrapT = o.clamp ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; t.colorSpace = o.srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = o.an ?? (Q.tier === 'high' ? 8 : 4); if (o.flat) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } t.onUpdate = () => { t.image?.close?.(); }; ok(t); }, undefined, () => no(new Error('missing ' + f)))));
  const bin = f => again(async i => { const r = await fetch(REAL.base + f + (i > 1 ? '?' + i : '')); if (!r.ok) throw new Error('missing ' + f); let b = await r.arrayBuffer(); const u = new Uint8Array(b); if (u[0] === 31 && u[1] === 139) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); const hl = new Uint32Array(b, 0, 1)[0]; return { h: JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))), b, at: 4 + hl }; });
  const free = g => { for (const a of [...Object.values(g.attributes), g.index]) a?.onUpload?.(function () { this.array = null; }); return g; };
  const BALL = new THREE.Sphere(new THREE.Vector3(), 1e5);
  const addTo = (p, g, m, o = 0, cull = null) => { const q = new THREE.Mesh(g, m); g.boundingSphere = cull || BALL; q.frustumCulled = !!cull; q.matrixAutoUpdate = false; q.renderOrder = o; p.add(q); return q; };

  function drop() {                                                 // hand back everything that belongs to one look only
    packUp(); TR.out(); TRN.out(); scrap(); if (LIFE.on) LIFE.out(); if (sleigh.parent === RS && RS) (REAL.sp || scene).add(sleigh); if (me.grp.parent === RS && RS) scene.add(me.grp); for (const k of [...tiles.keys()]) lose(k); for (const k of [...secs.keys()]) loseSec(k); secM = null; lampG = null; for (const m of own) m.dispose(); own.length = 0; RS?.traverse(o => o.geometry?.dispose()); for (const k of ['sky', 'leaf', 'land', 'impo']) { T[k]?.dispose(); delete T[k]; } cube?.dispose(); cubeB?.dispose(); ps?.rt.dispose(); RS = null; have = 0; for (const k in pools) delete pools[k]; for (const k in mats) delete mats[k]; REAL.flakes = null;
  }
  // ---------------------------------------------------------------- models that are placed many times
  // name: [far edge of full detail, start of its fade, model used beyond, how far that goes]
  const LOD = { win1: [58, 'winf', 112], win2: [58, 'winf', 112], win3: [58, 'winf', 112], win4: [58, 'winf', 112], wins: [58, 'winf', 112], winp: [58, 'winf', 112], winf: [112], door: [112], gar: [112], wreath: [34], dish: [70], aerial: [64], pot: [90], cowl: [90], metre: [40], light: [70], lamp8: [150], lamp6: [150], lamp10: [180], lamp10d: [180], busflag: [90], busshel: [120], signal: [110], beacon: [90], armco: [90], palis: [84], postbox: [80], bench: [60], litter: [60], goal: [120], swing: [80], slide: [80], bin: [80], cab: [90], sign20: [100], bollard: [70], guard: [80], rail: [66], tim: [100], pal: [70], gate: [60], pole: [130], dryer: [64], shed: [112], rock: [46], snowman: [80],
    car_hatch: [24, 'car_hatch_l', 125], car_saloon: [24, 'car_saloon_l', 125], car_suv: [24, 'car_suv_l', 125], car_van: [24, 'car_van_l', 125], hedge: [20, 'hedge_l', 112], b0: [26, 'b0_l', 95], b1: [26, 'b1_l', 95], ...Object.fromEntries([0, 1, 2, 3, 5, 6, 7, 8, 9].map(i => ['t' + i, [i > 4 ? 30 : 34, 't' + i + '_l', 98]])) };
  function geom(src, m) {
    const [a, n, i, ni] = m, g = new THREE.InstancedBufferGeometry(), dv = new DataView(src.b, src.at + a, n * 36), P = new Float32Array(n * 3), N = new Int8Array(n * 4), U = new Uint16Array(n * 2), C = new Uint8Array(n * 4), K = new Uint8Array(n * 4), L = new Float32Array(n * 2), u8 = new Uint8Array(src.b, src.at + a, n * 36);
    for (let k = 0; k < n; k++) { const o = k * 36; for (let j = 0; j < 3; j++) P[k * 3 + j] = dv.getFloat32(o + j * 4, true); for (let j = 0; j < 4; j++) { N[k * 4 + j] = dv.getInt8(o + 12 + j); C[k * 4 + j] = u8[o + 20 + j]; K[k * 4 + j] = u8[o + 24 + j]; } U[k * 2] = dv.getUint16(o + 16, true); U[k * 2 + 1] = dv.getUint16(o + 18, true); L[k * 2] = dv.getFloat32(o + 28, true); L[k * 2 + 1] = dv.getFloat32(o + 32, true); }
    g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2, true)); g.setAttribute('aC', new THREE.BufferAttribute(C, 4, true)); g.setAttribute('aQ', new THREE.BufferAttribute(K, 4, true)); g.setAttribute('aS', new THREE.BufferAttribute(L, 2)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(src.b, src.at + i, ni).slice(), 1)); return g;
  }
  function pool(name, fade) {                                         // one buffer per model, refilled from the loaded tiles
    const src = kit.h.m[name] ? kit : tre, m = src.h.m[name]; if (!m) return null; const g = geom(src, m), leafy = src === tre, st = m[4]; if (name === 'palis' && !night) { const c = g.getAttribute('aC').array; for (let i = 0; i < c.length; i++) if (i % 4 < 3) c[i] *= .76; }   // weathered steel, not white, in the sun
    const mode = st ? 1 : leafy ? 2 : 0, sway = /^t/.test(name) ? '.16' : null, key = [mode, leafy, sway, fade.join()].join('|'); const M = mats[key] ??= mk(KV, KF, { uF: { value: new THREE.Vector4(...fade) }, uKit: { value: T.kit }, uKitA: { value: T.kita }, uLeaf: { value: T.leaf }, uBk: { value: T.bark }, uBkN: { value: T.barkN } }, { side: leafy ? THREE.DoubleSide : THREE.FrontSide, alphaToCoverage: leafy, defines: { MODE: mode, ...(leafy ? { LEAFY: 1 } : {}), ...(sway ? { SWAY: sway } : {}) } });
    const q = { name, g, cap: 0, n: 0, mesh: addTo(RS, g, M, leafy ? 3 : 0) }; grow(q, 64); return q;
  }
  function grow(q, cap) {
    q.cap = cap; q.buf = new Uint32Array(cap * 16); q.f = new Float32Array(q.buf.buffer); if (q.ib) q.g.dispose(); q.ib = new THREE.InstancedInterleavedBuffer(q.buf, 16); q.ib.setUsage(THREE.DynamicDrawUsage); for (let i = 0; i < 4; i++) { const a = new THREE.InterleavedBufferAttribute(q.ib, 4, i * 4); a.gpuType = THREE.IntType; q.g.setAttribute('i' + i, a); } q.g.instanceCount = 0;
  }
  // ---------------------------------------------------------------- the car you're driving: the same paint and light as the parked ones, on a body that moves
  const CARV = KV.slice(0, KV.indexOf('attribute vec4 aC,aQ;')) + `attribute vec4 aC,aQ; uniform vec4 uS0[3],uS1[3]; uniform vec3 uPaint; uniform vec4 uAt; varying vec3 vP,vN,vC,vA,vB; varying vec2 vU,vL; varying float vD; varying vec4 vR,vG,vW; flat varying ivec4 vI; flat varying vec4 vM; ${NOISE}${LIGHT}
    void main(){ int part=int(aQ.z*255.+.5); vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vD=length(vP-uCam); vN=mat3(modelMatrix)*normal; vU=uv; vC=aC.rgb*aC.rgb; vA=vB=uPaint; vL=vec2(1.); if(part!=4&&aC.a>.25) vC*=uPaint; float k=clamp(dot(vP.xz-uAt.xy,uAt.zw)*.34+.5,0.,1.); vR=mix(uS0[0],uS1[0],k); vG=mix(uS0[1],uS1[1],k); vW=mix(uS0[2],uS1[2],k); vI=ivec4(part,0,0,0); vM=vec4(aQ.x,aQ.y,aQ.w,uS0[0].w>99.?0.:uSunK); gl_Position=projectionMatrix*viewMatrix*w; }`.replace('uniform vec4 uAt;', 'uniform vec4 uAt; uniform float uSunK;');
  const CARF = KF.replace('flat varying vec4 vR,vG,vW;', 'varying vec4 vR,vG,vW; uniform vec4 uLit; uniform float uTint;');
  const garage = {}; REAL.car = async kind => {                              // one file each, fetched the first time it's wanted
    const src = garage[kind] ??= await bin(`v_${kind}.bin`), H = src.h, G = new THREE.Group(), img = async (n, o) => { const t = tex(await bmp(src, H.img[n]), o); return t; }, rgb = await img('rgb', { mip: 1 }), al = await img('a', { red: true, mip: 1 }); rgb.colorSpace = THREE.SRGBColorSpace; rgb.anisotropy = 8;
    const u = { uF: { value: new THREE.Vector4(-2, -1, 900, 1e4) }, uKit: { value: rgb }, uKitA: { value: al }, uLeaf: { value: null }, uBk: { value: null }, uBkN: { value: null }, uS0: { value: [0, 1, 2].map(() => new THREE.Vector4(0, .1, 0, .3)) }, uS1: { value: [0, 1, 2].map(() => new THREE.Vector4(0, .1, 0, .3)) }, uPaint: { value: new THREE.Color('#a01818') }, uAt: { value: new THREE.Vector4(0, 0, 0, 1) }, uSunK: { value: 1 }, uLit: { value: new THREE.Vector4(1, 1, 0, 1) }, uTint: { value: kind === 'sport' ? .12 : .42 } };
    const M = (o, d) => new THREE.ShaderMaterial({ uniforms: { ...uni, ...u }, vertexShader: CARV, fragmentShader: CARF, ...o, defines: { ...(night ? { NIGHT: 1 } : {}), MODE: 0, CAR: 1, ...d } }), body = M({ side: THREE.DoubleSide }), pane = M({ side: THREE.DoubleSide, transparent: true, depthWrite: false, premultipliedAlpha: true }, { PANE: 1 }), mats = [body, pane];
    const flat = n => { const g0 = geom(src, H.m[n]), g = new THREE.BufferGeometry(); for (const k of ['position', 'normal', 'uv', 'aC', 'aQ']) g.setAttribute(k, g0.attributes[k]); g.setIndex(g0.index); return g; }, put = (g, m, o, p = G) => { const q = new THREE.Mesh(g, m); q.renderOrder = o; q.frustumCulled = false; p.add(q); return q; };
    const shell = flat('body'); const chassis = new THREE.Group(); G.add(chassis); put(shell, body, 0, chassis); put(flat('in'), body, 0, chassis); if (H.m.glass) put(flat('glass'), pane, 5, chassis); else { const g = new THREE.BufferGeometry(); for (const k in shell.attributes) g.setAttribute(k, shell.attributes[k]); g.setIndex(shell.index); g.setDrawRange(0, H.meta.shell); put(g, pane, 5, chassis); }
    const wg = flat('wheel'), wheels = []; for (const [i, z] of H.meta.ax.entries()) for (const s of [-1, 1]) { const st = new THREE.Group(), sp = put(wg, body, 0, st); st.position.set(s * H.meta.track, H.meta.r, z); sp.rotation.y = s > 0 ? Math.PI : 0; G.add(st); wheels.push({ st, sp, s, front: i === 1 }); }
    return { G, chassis, wheels, meta: H.meta, u, mats, kind, dispose() { G.removeFromParent(); mats.forEach(m => m.dispose()); rgb.dispose(); al.dispose(); G.traverse(o => o.geometry?.dispose()); } };
  };
  // the same cars for the traffic: one set of shapes and skins a model, shared by every one of that model on the road
  let fleet = {}; REAL.fleet = kind => fleet[kind] ??= (async () => {
    const src = garage[kind] ??= await bin(`v_${kind}.bin`), H = src.h, rgb = tex(await bmp(src, H.img.rgb), { mip: 1 }), al = tex(await bmp(src, H.img.a), { red: true, mip: 1 }); rgb.colorSpace = THREE.SRGBColorSpace;
    const flat = n => { const g0 = geom(src, H.m[n]), g = new THREE.BufferGeometry(); for (const k of ['position', 'normal', 'uv', 'aC', 'aQ']) g.setAttribute(k, g0.attributes[k]); g.setIndex(g0.index); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, .5, 0), H.meta.L * .7); return g; }, F = { kind, meta: H.meta, rgb, al, lo: flat('lo') };
    if (H.m.body) { F.body = flat('body'); F.in = H.m.in && flat('in'); F.wheel = flat('wheel'); F.drv = H.m.drv && flat('drv'); const g = new THREE.BufferGeometry(), S1 = H.m.glass ? flat('glass') : F.body; for (const k in S1.attributes) g.setAttribute(k, S1.attributes[k]); g.setIndex(S1.index); if (!H.m.glass) g.setDrawRange(0, H.meta.shell); g.boundingSphere = F.body.boundingSphere; F.pane = g; } return F; })();
  REAL.moving = F => {
    const u = { uF: { value: new THREE.Vector4(-2, -1, 900, 1e4) }, uKit: { value: F.rgb }, uKitA: { value: F.al }, uLeaf: { value: null }, uBk: { value: null }, uBkN: { value: null }, uS0: { value: [0, 1, 2].map(() => new THREE.Vector4(0, .1, 0, .3)) }, uS1: { value: [0, 1, 2].map(() => new THREE.Vector4(0, .1, 0, .3)) }, uPaint: { value: new THREE.Color('#a01818') }, uAt: { value: new THREE.Vector4(0, 0, 0, 1) }, uSunK: { value: 1 }, uLit: { value: new THREE.Vector4(1, 1, 0, 1) }, uTint: { value: .62 } };
    const M = (o, d) => new THREE.ShaderMaterial({ uniforms: { ...uni, ...u }, vertexShader: CARV, fragmentShader: CARF, ...o, defines: { ...(night ? { NIGHT: 1 } : {}), MODE: 0, CAR: 1, ...d } }), low = M({ side: THREE.DoubleSide }, { LOW: 1 }), mats = [low], put = (g, m, o, p) => { const q = new THREE.Mesh(g, m); q.renderOrder = o; p.add(q); return q; }, G = new THREE.Group(), lo = put(F.lo, low, 0, G), wheels = []; let hi = null, chassis = G;
    if (F.body) { hi = new THREE.Group(); chassis = new THREE.Group(); hi.add(chassis); G.add(hi); const body = M({ side: THREE.DoubleSide }), pane = M({ side: THREE.DoubleSide, transparent: true, depthWrite: false, premultipliedAlpha: true }, { PANE: 1 }); mats.push(body, pane); put(F.body, body, 0, chassis); if (F.in) put(F.in, body, 0, chassis); if (F.drv) put(F.drv, body, 0, chassis); put(F.pane, pane, 5, chassis); for (const [i, z] of F.meta.ax.entries()) for (const s of [-1, 1]) { const st = new THREE.Group(), sp = put(F.wheel, body, 0, st); st.position.set(s * F.meta.track, F.meta.r, z); hi.add(st); wheels.push({ st, sp, s, front: i === 1 }); } hi.visible = false; }
    return { G, hi, lo, chassis, wheels, meta: F.meta, u, mats, kind: F.kind, dispose() { G.removeFromParent(); mats.forEach(m => m.dispose()); } };
  };
  const scrap = () => { for (const k in fleet) fleet[k].then(F => { F.rgb.dispose(); F.al.dispose(); for (const n of ['lo', 'body', 'drv', 'in', 'wheel', 'pane']) F[n]?.dispose(); }).catch(() => 0); fleet = {}; };
  // the light where it stands, front and back, as the parked cars have it
  REAL.carLight = (c, x, z, hx, hz, k) => {
    const u = c.u; u.uAt.value.set(x, z, hx, hz); [[u.uS0, -1.1], [u.uS1, 1.1]].forEach(([S, o]) => { const l = lightAt(x + hx * o, z + hz * o); let a, b, w, d; if (night) { const q = l || { e: [.16, .18, .22], d: [0, .4, 0], w: .4 }; const n = Math.hypot(...q.d) || 1; d = q.d.map(v => v / n); w = q.w; a = q.e.map((v, i) => v * CARK[0] + [.020, .026, .040][i]); b = q.e.map(v => v * w * CARK[1]); } else { d = [0, 1, 0]; const t = typeof l === 'number' ? l : 1; a = [.62, .70, .86].map(v => v * (.55 + .45 * t)); b = [.10, .12, .16]; }
      S.value.forEach((v, i) => { v.x = lerp(v.x, b[i] * d[0], k); v.y = lerp(v.y, b[i] * d[1] + a[i] * .12, k); v.z = lerp(v.z, b[i] * d[2], k); v.w = lerp(v.w, a[i], k); }); }); u.uSunK.value = night ? 0 : lerp(u.uSunK.value, lightAt(x + uni.uSun.value.x * .6, z + uni.uSun.value.z * .6) ?? 1, k);
  }; const CARK = REAL.CARK = [.92, 1.0];
  function refill(force) {
    const e = camera.position, d = Math.hypot(e.x - lastPool[0], e.y - lastPool[1], e.z - lastPool[2]); if (!force && d < 1.5) return; lastPool = [e.x, e.y, e.z];
    for (const k in pools) pools[k].n = 0; const put = (q, src, o) => { if (q.n >= q.cap) { const old = q.buf; grow(q, q.cap * 2); q.buf.set(old); } const t = q.n++ * 16, b = q.buf; for (let i = 0; i < 16; i++) b[t + i] = src[o + i]; };
    for (const t of tiles.values()) if (t.inst) for (const nm in t.inst) {
      const L = LOD[nm]; if (!L) continue; const { u, f } = t.inst[nm], P = pools[nm], F = L[1] ? pools[nm + '>'] : null, r0 = L[0] + 3, r1 = L[1] ? L[0] * .8 - 3 : 1e9, r2 = L[2] ? L[2] + 3 : 0;
      for (let o = 0; o < u.length; o += 16) { const x = f[o] - e.x, y = f[o + 1] - e.y, z = f[o + 2] - e.z, q = Math.sqrt(x * x + y * y + z * z); if (q < r0) put(P, u, o); if (F && q > r1 && q < r2) put(F, u, o); }
    }
    for (const k in pools) { const q = pools[k]; q.g.instanceCount = q.n; q.mesh.visible = q.n > 0; if (q.n) { q.ib.clearUpdateRanges(); q.ib.addUpdateRange(0, q.n * 16); q.ib.needsUpdate = true; } }
  }
  // ---------------------------------------------------------------- tiles
  const key = (i, j) => (i + 40) * 100 + j, keyI = k => Math.floor(k / 100) - 40, keyJ = k => k % 100; let index = null, busyN = 0;
  const bmp = async (src, q) => { const blob = new Blob([new Uint8Array(src.b, src.at + q[0], q[1])], { type: 'image/webp' }); return createImageBitmap(blob); };
  const tex = (im, o = {}) => { const t = new THREE.Texture(im); t.flipY = false; t.colorSpace = THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; if (o.red) t.format = THREE.RedFormat; if (o.mip) { t.anisotropy = 4; } else { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } t.needsUpdate = true; t.onUpdate = () => { im.close?.(); t.onUpdate = null; }; return t; };
  const small = document.createElement('canvas'); small.width = small.height = 128; const sg = small.getContext('2d', { willReadFrequently: true }), peek = im => { sg.drawImage(im, 0, 0, 128, 128); return sg.getImageData(0, 0, 128, 128).data; };
  const tick = () => new Promise(r => setTimeout(r, 0));
  function un(K, b, o, n, c) {                                       // undo dz() of the baker: byte planes of differences back into numbers (n rows of c)
    const out = new K(n * c), W = K.BYTES_PER_ELEMENT, src = new Uint8Array(b, o, n * c * W); if (W === 1) for (let k = 0; k < c; k++) { let v = 0; const p = k * n; for (let i = 0, q = k; i < n; i++, q += c) out[q] = v = (v + src[p + i]) & 255; }
    else if (W === 2) for (let k = 0; k < c; k++) { let v = 0; const p = k * 2 * n, r = p + n; for (let i = 0, q = k; i < n; i++, q += c) out[q] = v = (v + (src[p + i] | src[r + i] << 8)) & 65535; }
    else { const u = K === Uint32Array ? out : new Uint32Array(out.buffer); for (let k = 0; k < c; k++) { let v = 0; const p = k * 4 * n; for (let i = 0, q = k; i < n; i++, q += c) u[q] = v = (v + (src[p + i] | src[p + n + i] << 8 | src[p + 2 * n + i] << 16 | src[p + 3 * n + i] << 24)) >>> 0; } } return out;
  }
  const flatUV = (p, n, lo) => { const o = new Float32Array(n * 2), k = 160 / 65535; for (let i = 0; i < n; i++) { o[i * 2] = lo[0] + p[i * 4] * k; o[i * 2 + 1] = -lo[2] - p[i * 4 + 2] * k; } return o; };      // ground is textured straight from where it lies
  async function fetchTile(i, j) {
    const k = key(i, j), t = { i, j, k, fade: 0, state: 'load' }; tiles.set(k, t); busyN++; const run = have || 'first';
    try {
      const s = await bin(`t_${i}_${j}_${night ? 'n' : 'd'}.bin`), H = s.h; if (tiles.get(k) !== t) return; t.H = { g: H.g }; const ims = {}; for (const n in H.img) { ims[n] = await bmp(s, H.img[n]); if (tiles.get(k) !== t) return; }
      t.u = {}; for (const n in ims) { if (n === (night ? 'ga' : 'gs')) t.pE = peek(ims[n]); if (night && n === 'gs') t.pD = peek(ims[n]); t.u[n] = tex(ims[n], { red: !night && (n === 'ls' || n === 'gs'), mip: n === 'ga' || n === 'gs' || n === 'mk' }); if (REAL.on) { renderer.initTexture(t.u[n]); await tick(); if (tiles.get(k) !== t) return; } }
      const arr = (K, o, n) => new K(s.b, s.at + o, n), dz = (K, o, n, c) => un(K, s.b, s.at + o, n, c), G = t.grp = new THREE.Group(); G.matrixAutoUpdate = false; const cx = X0 + (i + .5) * TS, cz = Z0 + (j + .5) * TS, lo = H.lo, ball = new THREE.Sphere(new THREE.Vector3(cx, lo[1] + 14, cz), 88); t.lo = new THREE.Vector3(...lo); t.g0 = new THREE.Vector4(H.g[0], H.g[1], H.g[2], H.g[2]); let nm = 0;
      for (const [n, m] of Object.entries(H.mesh)) {
        const kd = KIND[n]; if (n === 'print') continue; if (!kd) { console.warn('no look for', n); continue; } const [nv, p, nr, uv, c, l, ix, ni, w] = m, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(dz(Uint16Array, p, nv, 4), 4, true)); g.setAttribute('normal', new THREE.BufferAttribute(dz(Int8Array, nr, nv, 4), 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(uv < 0 ? flatUV(g.attributes.position.array, nv, lo) : dz(Float32Array, uv, nv, 2), 2)); g.setAttribute('aC', new THREE.BufferAttribute(dz(Uint8Array, c, nv, 4), 4, true)); g.setAttribute('aL', new THREE.BufferAttribute(dz(Uint16Array, l, nv, 4), 4, true)); g.setIndex(new THREE.BufferAttribute(dz(w ? Uint32Array : Uint16Array, ix, ni, 1), 1));
        const M = surf(n), q = addTo(G, free(g), M, kd.blend ? (n === 'clear' ? 6 : n === 'buff' ? 1 : n === 'print' ? 4 : 2) : 0, ball); q.onBeforeRender = () => use(M, t); if (REAL.on && ++nm % 4 === 0) { await tick(); if (tiles.get(k) !== t) return; }
      }
      t.inst = {}; for (const n in H.inst) { const [o, c] = H.inst[n], u = H.pk ? new Uint32Array(dz(Uint16Array, o, c, 32).buffer) : arr(Uint32Array, o, c * 16).slice(); t.inst[n] = { u, f: new Float32Array(u.buffer) }; }
      if (H.bulb) t.bulb = H.pk ? new Uint32Array(dz(Uint16Array, H.bulb[0], H.bulb[1], 8).buffer) : arr(Uint32Array, H.bulb[0], H.bulb[1] * 4).slice(); if (H.tuft) t.tuft = arr(Float32Array, H.tuft[0], H.tuft[1] * 4).slice(); t.hm = dz(Uint16Array, H.hm[1], H.hm[0] * H.hm[0], 1); t.hn = H.hm[0]; t.hb = H.hb ?? -20;
      { const f = REAL.solid?.[i + '_' + j], b = H.box; if (f && b.length && f[0] === b.length && f[1] === b[0][0][0] && f[2] === b[b.length - 1][b[b.length - 1].length - 1][0]) { const no = new Set(f[3]); H.box = [...b.filter((_, n) => !no.has(n)), ...f[4]]; } }      // nothing stops you that you can't see
      t.cells = new Map(); t.solid = H.box.filter(p => p.length > 3); for (const p of H.box) solid(t, p);
      RS.add(G); t.state = 'ready'; if (!REAL.on) t.fade = 1; else t.fade = .001; dirty = true;
    } catch (e) { tiles.delete(k); if (!REAL.on) throw e; console.warn('tile', i, j, e.message); index.delete(k); setTimeout(() => index.add(k), 6000); } finally { busyN--; }
  }
  let dirty = false;
  function lose(k) { const t = tiles.get(k); if (!t) return; tiles.delete(k); if (t.grp) { t.grp.removeFromParent(); t.grp.traverse(o => o.geometry?.dispose()); } for (const n in t.u || {}) t.u[n].dispose(); setVis(t.i, t.j, 0); dirty = true; }
  function solid(t, p) {
    const L = []; let area = 0; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; area += a[0] * b[1] - b[0] * a[1]; } area = Math.abs(area / 2); const seg = (a, b, w, h) => { const dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz); if (l < .01) return; L.push({ x: (a[0] + b[0]) / 2, z: (a[1] + b[1]) / 2, ux: dx / l, uz: dz / l, hw: l / 2, hd: w, h }); };
    if (p.length === 4 && area > .001) { const [a, b, c] = p, l = Math.hypot(b[0] - a[0], b[1] - a[1]), w = Math.hypot(c[0] - b[0], c[1] - b[1]); if (Math.abs((b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])) < .06 * l * w) L.push({ x: (a[0] + c[0]) / 2, z: (a[1] + c[1]) / 2, ux: (b[0] - a[0]) / l, uz: (b[1] - a[1]) / l, hw: l / 2, hd: w / 2, h: area > 5 ? 9 : 1 }); else for (let i = 0; i < 4; i++) seg(p[i], p[(i + 1) % 4], .06, 9); }
    else if (p.length > 4 && area > 3) for (let i = 0; i < p.length; i++) seg(p[i], p[(i + 1) % p.length], .06, 9); else for (let i = 0; i < p.length - 1; i++) seg(p[i], p[i + 1], .05, 1);
    for (const c of L) { const r = c.hw * Math.abs(c.ux) + c.hd * Math.abs(c.uz) + .95, s = c.hw * Math.abs(c.uz) + c.hd * Math.abs(c.ux) + .95; for (let i = Math.floor((c.x - r) / 6); i <= Math.floor((c.x + r) / 6); i++) for (let j = Math.floor((c.z - s) / 6); j <= Math.floor((c.z + s) / 6); j++) { const k = i * 4096 + j; (t.cells.get(k) || t.cells.set(k, []).get(k)).push(c); } }
  }
  const boxes = (x, z) => { const k = Math.floor(x / 6) * 4096 + Math.floor(z / 6), o = []; for (const t of tiles.values()) { const c = t.cells?.get(k); if (c) o.push(...c); } return o; };
  KIND.sign2 = KIND.sign3 = KIND.sign4 = KIND.sign; KIND.bark = KIND.plain;
  const surf = n => mats['s_' + n] ??= (k => mk(VERT, FRAG(k), { uD: { value: T['t_' + k.tex] || null }, uN: { value: T['n_' + k.tex] || null }, uTile: { value: k.tile || 1 }, ...(n === 'sign2' ? { uA: { value: T.sheet2 } } : n === 'sign3' ? { uA: { value: T.sheet3 } } : n === 'sign4' ? { uA: { value: T.sheet4 } } : {}) }, k.blend ? { transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: n === 'clear' ? THREE.DoubleSide : THREE.FrontSide } : k.lift ? { polygonOffset: true, polygonOffsetFactor: -1.5, polygonOffsetUnits: -2 } : {}))(KIND[n]);
  function use(M, t) { const u = M.uniforms; u.uLS.value = t.u.ls || BLACK; u.uLA.value = t.u.la || BLACK; u.uGS.value = t.u.gs; u.uGA.value = t.u.ga; u.uMask.value = t.u.mk; u.uG0.value = t.g0; u.uLO.value = t.lo; u.uTA.value = t.fade; M.uniformsNeedUpdate = true; }
  const BLACK = (() => { const t = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); t.needsUpdate = true; return t; })();
  function setVis(i, j, v) { const n = Math.round(v * 255), o = j * NX + i - VX; if (vis[o] !== n) { vis[o] = n; visT.needsUpdate = true; } }
  function stream(x, z, dt) {
    const want = []; for (const k of index) { const i = keyI(k), j = keyJ(k), ax = X0 + i * TS, az = Z0 + j * TS, d = Math.hypot(Math.max(ax - x, 0, x - ax - TS), Math.max(az - z, 0, z - az - TS)); if (d < NEAR) { if (!tiles.has(k)) want.push([d, i, j]); } else if (d > DROP && tiles.has(k)) lose(k); }
    secStream(x, z, dt); want.sort((a, b) => a[0] - b[0]); while (busyN < 2 && want.length) { const [, i, j] = want.shift(); fetchTile(i, j); }
    for (const t of tiles.values()) if (t.state === 'ready' && t.fade < 1) { t.fade = Math.min(1, t.fade + dt / .7); setVis(t.i, t.j, t.fade); } else if (t.state === 'ready') setVis(t.i, t.j, 1);
    if (dirty) { dirty = false; refill(true); bulbs(); }
  }
  // ---------------------------------------------------------------- Christmas lights
  let BU;
  function bulbs() {
    if (!night) return; let n = 0; for (const t of tiles.values()) if (t.bulb) n += t.bulb.length / 4; if (!BU) { const g = new THREE.BufferGeometry(); BU = new THREE.Points(g, mk(`attribute vec4 aB; varying vec3 vC; varying float vK; uniform float uPx; ${NOISE}${LIGHT} void main(){ vec4 v=viewMatrix*vec4(position,1.); gl_Position=projectionMatrix*v; float d=-v.z,s=uPx*.060/max(d,.2); float a=min(1.,s/2.4); gl_PointSize=clamp(s,2.4,26.); int c=int(aB.x*255.+.5); vC=c==0?vec3(1.,.62,.26):c==1?vec3(.55,.76,1.):c==2?vec3(1.,.13,.07):c==3?vec3(.10,.85,.20):c==4?vec3(.14,.30,1.):vec3(1.,.52,.05); float tw=.82+.18*sin(uTime*(1.1+aB.z*2.3)+aB.z*61.); vK=a*tw*aB.y*1.6*smoothstep(118.,86.,d)*exp(-d/330.); }`, `precision highp float; varying vec3 vC; varying float vK; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; float c=smoothstep(.55,.12,r); gl_FragColor=vec4((vC*(c*5.5+exp(-r*3.2)*1.1)+vec3(1.)*smoothstep(.3,.0,r)*2.2)*vK,1.); }`, { uPx }, { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); BU.frustumCulled = false; BU.matrixAutoUpdate = false; BU.renderOrder = 7; RS.add(BU); }
    const p = new Float32Array(n * 3), c = new Uint8Array(n * 4); let o = 0; for (const t of tiles.values()) if (t.bulb) { const f = new Float32Array(t.bulb.buffer), b = new Uint8Array(t.bulb.buffer); for (let i = 0; i < t.bulb.length / 4; i++, o++) { p[o * 3] = f[i * 4]; p[o * 3 + 1] = f[i * 4 + 1]; p[o * 3 + 2] = f[i * 4 + 2]; c.set(b.subarray(i * 16 + 12, i * 16 + 16), o * 4); } }
    BU.geometry.dispose(); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('aB', new THREE.BufferAttribute(c, 4, true)); g.boundingSphere = BALL; BU.geometry = free(g); BU.visible = n > 0;
  }
  // ---------------------------------------------------------------- grass near your feet
  let TU;
  function grass() {
    const e = camera.position, A = TU.g.attributes.aI, b = A.array; let n = 0; for (const t of tiles.values()) if (t.tuft) { const f = t.tuft; for (let o = 0; o < f.length; o += 4) { const x = f[o] - e.x, z = f[o + 2] - e.z; if (x * x + z * z < 1600 && n < TU.cap) { b[n * 4] = f[o]; b[n * 4 + 1] = f[o + 1]; b[n * 4 + 2] = f[o + 2]; b[n * 4 + 3] = f[o + 3]; n++; } } } TU.g.instanceCount = n; A.clearUpdateRanges(); A.addUpdateRange(0, n * 4); A.needsUpdate = true; TU.mesh.visible = n > 0;
  }
  // ---------------------------------------------------------------- trees far off: pictures of the real ones, taken once
  const IK = [0, 1, 2, 3, 5, 6, 7, 8, 9];
  function impostors() {
    const rt = T.impo = new THREE.WebGLRenderTarget(2304, 1024, { samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, anisotropy: 4 }), sc = new THREE.Scene(), cm = new THREE.OrthographicCamera(-.6, .6, 1.08, -.03, -3, 3), old = renderer.getRenderTarget(), ac = renderer.autoClear;
    const M = new THREE.ShaderMaterial({ uniforms: { uLeaf: { value: T.leaf }, uBk: { value: T.bark } }, side: THREE.DoubleSide, vertexShader: `attribute vec4 aC,aQ; varying vec2 vU; varying vec3 vL; varying vec3 vN; void main(){ vU=uv; vL=vec3(aC.rg,aQ.z*255.); vN=normalMatrix*normal; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `precision highp float; varying vec2 vU; varying vec3 vL; varying vec3 vN; uniform sampler2D uLeaf,uBk; void main(){ vec4 t=texture2D(uLeaf,vU); if(vL.z<8.5){ if(t.a<.35) discard; gl_FragColor=vec4(sqrt(t.rgb*(.30+.70*vL.y)),1.); } else gl_FragColor=vec4(sqrt(${night ? 'mix(vec3(.05,.045,.036),vec3(.7,.72,.76),smoothstep(.2,.8,normalize(vN).y+.25))' : 'vec3(.10,.088,.066)'}*(.4+.6*vL.y)),1.); }` });
    renderer.setRenderTarget(rt); renderer.setClearColor('#000', 0); renderer.clear(); renderer.autoClear = false; const q = new THREE.Mesh(undefined, M); q.frustumCulled = false; sc.add(q);
    IK.forEach((k, i) => { const g = geom(tre, tre.h.m['t' + k]), p = new THREE.BufferGeometry(); for (const n of ['position', 'normal', 'uv', 'aC', 'aQ']) p.setAttribute(n, g.attributes[n]); p.setIndex(g.index); q.geometry = p; for (let v = 0; v < 4; v++) { q.rotation.y = night ? v * 1.57 : v * .0 + (v % 2) * 3.14; q.updateMatrixWorld(true); rt.viewport.set(i * 256, v * 256, 256, 256); rt.scissor.set(i * 256, v * 256, 256, 256); rt.scissorTest = true; renderer.setRenderTarget(rt); renderer.render(sc, cm); } p.dispose(); });
    rt.viewport.set(0, 0, 2304, 1024); rt.scissorTest = false; renderer.setRenderTarget(old); renderer.autoClear = ac; M.dispose(); return rt.texture;
  }
  // ---------------------------------------------------------------- getting everything ready
  async function load(say, at) {
    let done = 0; const all = [], P = (p, w = 1) => { all.push(w); return p.then(r => { done += w; say(done / all.reduce((a, b) => a + b, 0)); return r; }); }, M = night ? 'n' : 'd', get = (k, f, o) => T[k] ? null : P(pic(f, o)).then(t => T[k] = t);
    const names = [...new Set(Object.entries(KIND).filter(([, k]) => k.tex).map(([, k]) => k.tex))], jobs = [...names.flatMap(n => [get('t_' + n, `t_${n}.webp`, { srgb: 1 }), get('n_' + n, `n_${n}.jpg`)]), get('turf', 't_turf.webp', { srgb: 1 }), get('bark', 't_bark.webp', { srgb: 1 }), get('barkN', 'n_bark.jpg'), get('sheet', 'sheet.webp', { srgb: 1, clamp: 1 }), get('sheet2', 'sheet2.webp', { srgb: 1, clamp: 1 }), get('sheet3', 'sheet3.webp', { srgb: 1, clamp: 1 }), get('sheet4', 'sheet4.webp', { srgb: 1, clamp: 1 }), get('kit', 'kit.webp', { srgb: 1, clamp: 1 }), get('kita', 'kita.webp', { clamp: 1 }), get('leaf', `leaf_${M}.webp`, { srgb: 1, clamp: 1, an: 4 }), get('sky', (night ? 'n' : '') + 'sky.webp', { flat: 1 }), get('land', `ground_${M}.webp`, { clamp: 1 }), P(bin(`land_${M}.bin`), 3).then(r => far = r), kit ? null : P(bin('kit.bin')).then(r => kit = r), P(bin(`trees_${M}.bin`)).then(r => tre = r), REAL.solid ? null : P(fetch(REAL.base + 'solid.json').then(r => r.ok ? r.json() : {}).catch(() => ({}))).then(r => REAL.solid = r), REAL.town ? null : P(again(async i => { const r = await fetch(REAL.base + 'town.json' + (i > 1 ? '?' + i : '')); if (!r.ok) throw new Error('missing town.json'); return r.json(); })).then(r => REAL.town = r)];
    if (night) jobs.push(get('snow', 't_snow.webp', { srgb: 1 }), get('snowN', 'n_snow.jpg'), get('lump', 'n_lump.jpg')); await Promise.all(jobs);
    const F = far.h, arr = (K, o, n) => new K(far.b, far.at + o, n); cube = cubeRT(); cubeB = cubeRT();
    vis = new Uint8Array(NX * NZ); visT = new THREE.DataTexture(vis, NX, NZ, THREE.RedFormat); visT.needsUpdate = true; index = new Set(F.tiles.map(([i, j]) => key(i, j)));
    ps = { rt: new THREE.WebGLRenderTarget(256, 256), cam: new THREE.OrthographicCamera(-1.5, 1.5, 1.5, -1.5, .1, 24), mat: new THREE.MeshBasicMaterial({ color: '#fff' }), scene: new THREE.Scene() }; ps.scene.overrideMaterial = ps.mat;
    const sun = new THREE.Vector3(...F.sun); REAL.lamps = [];
    uni = { uLS: { value: BLACK }, uLA: { value: BLACK }, uGS: { value: BLACK }, uGA: { value: BLACK }, uSky: { value: T.sky }, uA: { value: T.sheet }, uD2: { value: T.turf }, uPS: { value: ps.rt.texture }, uPM: { value: new THREE.Matrix4() }, uEnv: { value: cube.texture }, uG0: { value: new THREE.Vector4() }, uG1: { value: new THREE.Vector4(1, 0, 0, 1) }, uLO: { value: zero }, uTA: { value: 1 }, uSun: { value: sun }, uAM: { value: F.am }, uEnvK: { value: 0 }, uCut: { value: .05 }, uTime: U.uTime, uCam: { value: new THREE.Vector3() }, uMask: { value: BLACK }, uSnD: { value: T.snow }, uSnN: { value: T.snowN }, uLump: { value: T.lump }, uHL: { value: new THREE.Vector4(0, -99, 0, 0) }, uHD: { value: new THREE.Vector3(0, 0, 1) }, uHS: { value: new THREE.Vector3() }, uTL: { value: new THREE.Vector4(0, -99, 0, 0) }, uNear: { value: [0, 1, 2, 3].map(() => new THREE.Vector3(0, -99, 0)) }, uLampC: { value: new THREE.Vector3(...F.lampC) }, uLampI: { value: F.lampI }, uPSk: { value: 0 } };
    RS = new THREE.Scene(); RS.matrixAutoUpdate = false; { const m = REAL.shadowDir = sun.clone(); m.y = Math.max(m.y, .4); m.normalize(); }
    for (const n in LOD) { const [r0, f, r2] = LOD[n]; pools[n] = pool(n, f ? [-2, -1, r0 * .8, r0] : [-2, -1, r0 * .82, r0]); if (f) pools[n + '>'] = pool(f, [r0 * .8, r0, r2 * .86, r2]); }
    // the far town, the land under it and the hills behind
    { const [nx, nz, st, o] = F.land, y = arr(Uint16Array, o, nx * nz).slice(), [fx, fz, fw, fh] = F.rect; REAL.land = { nx, nz, st, y, fx, fz, at: k => y[k] / 300 - 60 }; secVis = new Uint8Array(24 * 24); secT = new THREE.DataTexture(secVis, 24, 24, THREE.RedFormat); secT.needsUpdate = true; secs.clear(); secAll = F.secs; secM = null; landG = null;
      const m = 3, ax = Math.floor((nx - 1) / m) + 1, az = Math.floor((nz - 1) / m) + 1, pos = new Float32Array(ax * az * 3), ix = []; for (let j = 0; j < az; j++) for (let i = 0; i < ax; i++) { const k = j * ax + i, I = Math.min(nx - 1, i * m), J = Math.min(nz - 1, j * m); pos.set([fx + I * st, REAL.land.at(J * nx + I) - .25, fz + J * st], k * 3); if (i < ax - 1 && j < az - 1) ix.push(k, k + ax, k + 1, k + 1, k + ax, k + ax + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(ix);
      addTo(RS, free(g), mk(`varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, `precision highp float; varying vec3 vP; uniform sampler2D uSec,uD; uniform vec4 uR; uniform float uFS; ${NOISE}${LIGHT} void main(){ vec2 q=(vP.xz-vec2(${X0}.,${Z0}.))/${SEC}.+8.; if(all(greaterThanEqual(q,vec2(0.)))&&all(lessThan(q,vec2(24.)))){ float v=texelFetch(uSec,ivec2(q),0).r; if(v>0.&&ign(gl_FragCoord.xy)<v) discard; } vec2 u=(vP.xz-uR.xy)/uR.zw; vec3 c=texture2D(uD,vec2(u.x,1.-u.y)).rgb; c=c*c*uFS; gl_FragColor=vec4(hazed(c,vP-uCam),1.); }`, { uSec: { value: secT }, uD: { value: T.land }, uR: { value: new THREE.Vector4(...F.rect) }, uFS: { value: F.sc } }), -2); }
    hills(F); pylons(); impostors(); if (night) sky2();
    { const g = new THREE.InstancedBufferGeometry(), p = [], u = [], ix = []; for (let i = 0; i < 2; i++) { const a = i * 1.57, c = Math.cos(a) * .75, s = Math.sin(a) * .75, o = i * 4; p.push(-c, 0, -s, c, 0, s, c, 1, s, -c, 1, -s); u.push(.01, .01, .99, .01, .99, .99, .01, .99); ix.push(o, o + 1, o + 2, o, o + 2, o + 3); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(ix); const cap = Q.tier === 'high' ? 3000 : 1200; g.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4).setUsage(THREE.DynamicDrawUsage)); g.instanceCount = 0;
      TU = { g, cap, mesh: addTo(RS, g, mk(`attribute vec4 aI; varying vec2 vU; varying vec3 vP; varying float vV,vE; ${NOISE}${LIGHT} void main(){ vE=floor(aI.w)/40.; float r=h21(aI.xz*9.)*6.283,d=length(aI.xyz-uCam),k=smoothstep(40.,24.,d); vec3 q=position; float c=cos(r),s=sin(r); q=vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c); float g=(vn(aI.xz*.4+uTime*.7)-.5)*.5; q.xz+=vec2(g,g*.6)*q.y*q.y; vec3 p=aI.xyz+q*fract(aI.w)*k;
      #ifdef NIGHT
      p.y-=.035;
      #endif
      vP=p; vV=h21(aI.zx*7.); vU=vec2((uv.x+(vV>.5?2.:3.))*.25,1./3.+uv.y/3.); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`, `precision highp float; varying vec2 vU; varying vec3 vP; varying float vV,vE; uniform sampler2D uD; ${NOISE}${LIGHT} void main(){ vec4 t=texture2D(uD,vU); float a=(t.a*1.15-.4)/max(fwidth(t.a),.001)+.5; if(a<uCut) discard; float up=clamp((vU.y-1./3.)*3.,0.,1.);
      #ifdef NIGHT
      vec3 al=mix(vec3(.30,.25,.13),vec3(.19,.19,.085),vV)*(.35+dot(t.rgb,vec3(1.6))); al=mix(al,vec3(.72,.75,.80),smoothstep(.72,1.,up+.3*vn(vP.xz*31.))*.55); vec3 e=vec3(.030,.040,.062)+vE*mix(vec3(1.,.86,.62),vec3(.7,.82,1.),smoothstep(.12,.03,vE)); gl_FragColor=vec4(hazed(al*e*(.45+.55*up),vP-uCam),clamp(a,0.,1.)); return;
      #endif
      vec3 alb=t.rgb*mix(vec3(1.10,1.18,.74),vec3(1.48,1.38,.92),vV*vV); vec3 V=normalize(uCam-vP); float tr=pow(max(dot(-V,uSun),0.),3.); gl_FragColor=vec4(hazed(alb*(vec3(.6,.7,.9)*(.5+.5*up)+${SUNC}*(.45+.6*tr)*(.4+.6*up)),vP-uCam),clamp(a,0.,1.)); }`, { uD: { value: T.leaf } }, { side: THREE.DoubleSide, alphaToCoverage: true }), 3) }; }
    addTo(RS, new THREE.SphereGeometry(5200, 48, 24), mk(`varying vec3 vD; void main(){ vD=position; vec4 q=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.); gl_Position=q.xyww; }`, `precision highp float; varying vec3 vD; ${LIGHT} void main(){ vec3 d=normalize(vD); vec3 c=d.y>0.?skyAt(d):vec3(.62,.72,.86);
      #ifdef NIGHT
      c=mix(vec3(.052,.064,.094),d.y>0.?c:c*0.,smoothstep(-.02,.16,d.y)); float md=dot(d,uSun); c+=vec3(1.,.97,.9)*smoothstep(.99962,.99978,md)*2.6; c+=vec3(.45,.52,.66)*.10*exp(-(1.-md)*260.);
      #else
      c=mix(vec3(.66,.76,.9),c,smoothstep(-.02,.13,d.y));
      #endif
      gl_FragColor=vec4(c,1.); }`, {}, { side: THREE.BackSide, depthWrite: false, depthFunc: THREE.LessEqualDepth }), -10).name = 'sky';
    RS.add(new THREE.HemisphereLight('#c9dcff', '#8d8674', 2.1)); const L = new THREE.DirectionalLight('#fff0d8', 3.1); L.position.copy(sun).multiplyScalar(50); RS.add(L); REAL.lamp = L; REAL.hemi = RS.children[RS.children.length - 2];
    finR ??= fmat({ t: { value: null }, b: { value: null }, uTime: U.uTime, uN: { value: 0 } }, `varying vec2 v; uniform sampler2D t,b; uniform float uTime,uN; float h(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
      vec3 aces(vec3 x){ mat3 a=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),c=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); x=a*x; x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081); return clamp(c*x,0.,1.); }
      void main(){ vec3 c=texture2D(t,v).rgb+texture2D(b,v).rgb*mix(.045,.17,uN); vec2 q=v-.5; c*=1.-dot(q,q)*mix(.35,.55,uN); c=aces(c*mix(1.12,1.32,uN)); float g=dot(c,vec3(.3,.59,.11)); c=mix(vec3(g),c,mix(1.04,.98,uN)); c=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)); c+=(h(gl_FragCoord.xy+fract(uTime))-.5)/110.; gl_FragColor=vec4(c,1.); }`);
    REAL.play = REAL.town.play; REAL.town.pts.betty = SHOPS.real.betty; REAL.town.pts.gordon = SHOPS.real.gordon; REAL.roads = Object.entries(F.roads).map(([n, l]) => [n, l]);
    const near = [...index].map(k => [k, keyI(k), keyJ(k)]).map(([k, i, j]) => [Math.hypot(Math.max(X0 + i * TS - at[0], 0, at[0] - X0 - i * TS - TS), Math.max(Z0 + j * TS - at[1], 0, at[1] - Z0 - j * TS - TS)), i, j]).filter(q => q[0] < 62).sort((a, b) => a[0] - b[0]); const nearS = secAll.filter(([a, b]) => Math.hypot(Math.max(X0 + a * SEC - at[0], 0, at[0] - X0 - a * SEC - SEC), Math.max(Z0 + b * SEC - at[1], 0, at[1] - Z0 - b * SEC - SEC)) < 300); await Promise.all([...near.map(([, i, j]) => P(fetchTile(i, j), 2)), ...nearS.map(([a, b]) => P(fetchSec(a, b)))]);
  }
  const cubeRT = () => new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
  function hills(F) {                                                  // the Kilpatrick Hills behind, and the lights across the Clyde in front
    const [fx, fz, fw, fh] = F.rect, L = REAL.land, edge = (x, z) => { const i = clamp((x - fx) / L.st, 0, L.nx - 1.01), j = clamp((z - fz) / L.st, 0, L.nz - 1.01), a = i | 0, b = j | 0; return L.at(Math.round(b) * L.nx + Math.round(a)); }, n = 120, R = [0, 40, 110, 220, 380, 600, 900, 1300, 1900, 2700, 3700], pos = [], ix = [], per = []; const w = fw, h = fh; for (let i = 0; i < n; i++) { let d = i / n * 2 * (w + h); per.push(d < w ? [fx + d, fz, 0, -1] : (d -= w) < h ? [fx + w, fz + d, 1, 0] : (d -= h) < w ? [fx + w - d, fz + h, 0, 1] : [fx, fz + h - (d - w), -1, 0]); }
    const nz = (x, z) => noise(x * .0021 + 5, z * .0021) * .6 + noise(x * .0053, z * .0053 + 3) * .28 + noise(x * .014 + 9, z * .014) * .12;
    for (let k = 0; k < R.length; k++) for (let i = 0; i < n; i++) { const p = per[i], a = Math.atan2(p[0] - (fx + w / 2), p[1] - (fz + h / 2)), cx = fx + w / 2, cz = fz + h / 2, dx = p[0] - cx, dz = p[1] - cz, l = Math.hypot(dx, dz), x = p[0] + dx / l * R[k], z = p[1] + dz / l * R[k], e = edge(p[0], p[1]), north = clamp((fz + 60 - z) / 900, 0, 1), up = 40 + 215 * (nz(x, z) * .9 + .25) * Math.min(1, (R[k] + 60) / 1500), dn = -18 - 24 * Math.min(1, R[k] / 900) + 10 * nz(x, z), t = Math.min(1, R[k] / 420), s = t * t * (3 - 2 * t); pos.push(x, k ? lerp(e, north > 0 ? lerp(dn, Math.max(e, up), north ** .8) : dn, s) - .6 : e - .6, z); if (k < R.length - 1) { const o = k * n + i, q = k * n + (i + 1) % n; ix.push(o, q, o + n, q, q + n, o + n); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(ix); g.computeVertexNormals(); REAL.hill = g; addTo(RS, g, mk(`varying vec3 vP,vN; void main(){ vP=position; vN=normal; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, `precision highp float; varying vec3 vP,vN; ${NOISE}${LIGHT} void main(){ vec3 N=normalize(vN); if(N.y<0.) N=-N; float a=vn(vP.xz*.011)*.55+vn(vP.xz*.031)*.3+vn(vP.xz*.09)*.15,w=smoothstep(.56,.62,vn(vP.xz*.0065+3.)*.7+vn(vP.xz*.021)*.3)*step(vP.y,120.),f=step(.93,max(fract(vP.x*.0125+.2*vn(vP.xz*.01)),fract(vP.z*.0105+.2*vn(vP.zx*.01))))*step(vP.y,95.); vec3 c=mix(vec3(.115,.165,.055),vec3(.17,.15,.085),smoothstep(60.,150.,vP.y+a*50.-25.)); c*=.72+.55*a; c=mix(c,vec3(.035,.055,.026),max(w,f*.7));
      #ifdef NIGHT
      c=mix(vec3(.115,.135,.185),vec3(.030,.038,.056),max(w*.9,f*.6))*(.70+.6*a)*(.55+.45*max(0.,dot(N,uSun))); vec2 hc=floor(vP.xz*.045); float wl=step(.80,h21(hc))*step(vP.y,1.),fl=step(.975,h21(hc+77.))*step(vP.y,95.); vec2 hf=fract(vP.xz*.045)-.5+vec2(h21(hc+5.),h21(hc+9.))*.6-.3; vec3 hv=vP-uCam; float fw=length(fwidth(vP.xz*.045)); c+=vec3(1.,.68,.34)*(wl+fl)*smoothstep(max(.05,fw*1.5),0.,length(hf))*min(2.2,.05/max(fw,.02)); gl_FragColor=vec4(mix(c,vec3(.050,.062,.092),1.-exp(-length(hv)/1500.)),1.); return;
      #endif
      gl_FragColor=vec4(hazed(c*(vec3(.55,.66,.86)+${SUNC}*max(0.,dot(N,uSun))),(vP-uCam)*.62),1.); }`, {}, { side: THREE.DoubleSide }), -5);
  }
  function pylons() {                                                  // the power line along the foot of the hills
    const q = new THREE.Mesh(REAL.hill, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide })), rc = new THREE.Raycaster(), L = REAL.land, top = (x, z) => { const i = (x - L.fx) / L.st, j = (z - L.fz) / L.st; if (i > 0 && j > 0 && i < L.nx - 1 && j < L.nz - 1) return L.at(Math.round(j) * L.nx + Math.round(i)); rc.set(new THREE.Vector3(x, 900, z), new THREE.Vector3(0, -1, 0)); return rc.intersectObject(q)[0]?.point.y ?? 0; }; q.updateMatrixWorld();
    const pos = [], ix = [], wire = [], at = []; for (let i = 0; i < 13; i++) { const x = -900 + i * 262, z = -1010 + 34 * Math.sin(i * 1.3) + 26 * i; at.push([x, top(x, z) - .5, z]); }
    const bar = (a, b, w) => { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...d); for (const n of [[1, 0, 0], [0, 0, 1], [0, 1, 0]]) { const c = [d[1] * n[2] - d[2] * n[1], d[2] * n[0] - d[0] * n[2], d[0] * n[1] - d[1] * n[0]], m = Math.hypot(...c) / l; if (m < .45) continue; const s = c.map(v => v / m / l * w / 2), o = pos.length / 3; for (const [p, k] of [[a, -1], [a, 1], [b, 1], [b, -1]]) pos.push(p[0] + s[0] * k, p[1] + s[1] * k, p[2] + s[2] * k); ix.push(o, o + 1, o + 2, o, o + 2, o + 3); } };
    const arms = [[19.2, 5.2], [23.4, 6.6], [27.6, 4.6]]; at.forEach(([x, y, z], i) => { const nb = at[Math.min(i + 1, at.length - 1)], pv = at[Math.max(i - 1, 0)], u = [nb[0] - pv[0], nb[2] - pv[2]], ul = Math.hypot(...u), n = [-u[1] / ul, u[0] / ul], t = [u[0] / ul, u[1] / ul], P = (a, h, b) => [x + n[0] * a + t[0] * b, y + h, z + n[1] * a + t[1] * b], w = h => h < 17 ? 2.9 - 2.1 * h / 17 : .8 - .5 * (h - 17) / 13;
      const H = [0, 5.4, 10, 13.8, 17, 20, 23.4, 26.6, 30]; for (let k = 0; k < H.length - 1; k++) for (const [sa, sb] of [[1, 1], [1, -1], [-1, -1], [-1, 1]]) { const a = w(H[k]), b = w(H[k + 1]); bar(P(sa * a, H[k], sb * a), P(sa * b, H[k + 1], sb * b), .17); const s2 = sa === sb ? [sa, -sb] : [-sa, sb]; bar(P(sa * a, H[k], sb * a), P(s2[0] * b, H[k + 1], s2[1] * b), .10); }
      for (const [h, r] of arms) for (const s of [-1, 1]) { bar(P(0, h, 0), P(s * r, h, 0), .15); bar(P(0, h + 1.7, 0), P(s * r, h, 0), .11); bar(P(s * r, h, 0), P(s * r, h - 1.5, 0), .09); if (i < at.length - 1) { const [x2, y2, z2] = nb, q2 = at[Math.min(i + 2, at.length - 1)], v = [q2[0] - x, q2[2] - z], vl = Math.hypot(...v), A = P(s * r, h - 1.5, 0), B = [x2 - v[1] / vl * s * r, y2 + h - 1.5, z2 + v[0] / vl * s * r]; let o = A; for (let k = 1; k <= 14; k++) { const f = k / 14, e = [lerp(A[0], B[0], f), lerp(A[1], B[1], f) - 9 * 4 * f * (1 - f) * .55, lerp(A[2], B[2], f)]; wire.push(...o, ...e); o = e; } } } });
    const vs = `varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, fs = (c, a) => `precision highp float; varying vec3 vP; ${LIGHT} void main(){ gl_FragColor=vec4(hazed(${night ? 'vec3(.020,.024,.034)' : c},(vP-uCam)*.6),${a}); }`, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(ix); addTo(RS, g, mk(vs, fs('vec3(.20,.22,.24)', '1.'), {}, { side: THREE.DoubleSide }), -4);
    const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(wire, 3)); const m = new THREE.LineSegments(g2, mk(vs, fs('vec3(.10,.11,.12)', '.30'), {}, { transparent: true, depthWrite: false })); m.frustumCulled = false; m.matrixAutoUpdate = false; m.renderOrder = -3; RS.add(m); q.material.dispose();
  }
  // ---------------------------------------------------------------- the far town, a district block at a time
  let secVis, secT, secAll = [], secM = null, landG = null, lampG = null; const secs = new Map();
  function secMats() {
    const F = far.h; return secM ??= { h: mk(BV, BF, { uVis: { value: visT }, uFS: { value: F.sc } }, { side: THREE.DoubleSide }), t: mk(`attribute vec4 aI,aUp,aDn; attribute float aK,aD; uniform sampler2D uVis; varying vec2 vU; varying vec3 vP,vA,vB,vT; varying float vF,vS; ${NOISE}${LIGHT} void main(){ int id=int(aD+.5); float v=texelFetch(uVis,ivec2(id/256-64+${-VX},id%256),0).r,d=length(aI.xyz-uCam); vF=1.-v*(1.-smoothstep(82.,98.,d)); if(vF<=0.){ gl_Position=vec4(2.,2.,2.,1.); return; } vec2 q=normalize(uCam.xz-aI.xz+1e-4); vec3 r=vec3(q.y,0.,-q.x); vP=aI.xyz+(r*position.x+vec3(0.,position.y,0.))*aI.w; float h=h21(floor(aI.xz*7.)); vT=mix(vec3(1.16,1.04,.72),vec3(.74,.86,.84),h)*(.84+.32*fract(h*7.3)); float vw=floor(h*4.); vU=vec2((aK+(position.x/.6*.5+.5)*.98+.01)/9.,(vw+((position.y+.03)/1.11)*.98+.01)/4.); vA=aUp.rgb*aUp.rgb*1.6; vB=aDn.rgb*aDn.rgb*1.6; vS=aUp.a; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`,
      `precision highp float; varying vec2 vU; varying vec3 vP,vA,vB,vT; varying float vF,vS; uniform sampler2D uD; ${NOISE}${LIGHT} void main(){ if(vF<1.&&ign(gl_FragCoord.xy)>=vF) discard; vec4 t=texture2D(uD,vU); vec2 dx=dFdx(vU*vec2(2304.,1024.)),dy=dFdy(vU*vec2(2304.,1024.)); float mip=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy)))); float a=t.a*(1.+mip*.30); if(a<max(uCut,.10)) discard; vec3 c=t.rgb/max(t.a,.05); c=c*c; float y=fract(vU.y*4.); vec3 e=mix(vB,vA,y);
      #ifndef NIGHT
      e=e*1.1+${SUNC}*vS*(.25+.35*y);c*=vec3(.72,.70,.64)*vT;
      #endif
      gl_FragColor=vec4(hazed(c*e,vP-uCam),clamp(a,0.,1.)); }`, { uVis: { value: visT }, uD: { value: T.impo.texture } }, { alphaToCoverage: true, side: THREE.DoubleSide }),
      g: mk(`varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, `precision highp float; varying vec3 vP; uniform sampler2D uVis,uD; uniform vec4 uR; uniform float uFS,uK; ${NOISE}${LIGHT} void main(){ vec2 q=(vP.xz-vec2(${X0}.,${Z0}.))/${TS}.-vec2(${VX}.,0.); if(all(greaterThanEqual(q,vec2(0.)))&&q.x<${NX}.&&q.y<${NZ}.){ float v=texelFetch(uVis,ivec2(q),0).r; if(v>0.&&ign(gl_FragCoord.xy)<v) discard; } if(uK<1.&&ign(gl_FragCoord.xy)>=uK) discard; vec2 u=(vP.xz-uR.xy)/uR.zw; vec3 c=texture2D(uD,vec2(u.x,u.y)).rgb; c=c*c*uFS; gl_FragColor=vec4(hazed(c,vP-uCam),1.); }`, { uVis: { value: visT }, uD: { value: null }, uR: { value: new THREE.Vector4() }, uFS: { value: F.sc }, uK: { value: 1 } }) };
  }
  async function fetchSec(a, b) {
    const k = a * 100 + b, s = { a, b, k: 0, state: 'load' }; secs.set(k, s); secBusy++;
    try {
      const f = await bin(`f_${a}_${b}_${night ? 'n' : 'd'}.bin`), H = f.h; if (secs.get(k) !== s) return; const arr = (K, o, n) => new K(f.b, f.at + o, n), M = secMats(), x0 = X0 + a * SEC, z0 = Z0 + b * SEC, L = REAL.land, G = s.grp = new THREE.Group(); G.matrixAutoUpdate = false; const im = await bmp(f, H.img); if (secs.get(k) !== s) return; s.tex = tex(im, { mip: 1 }); if (REAL.on) { renderer.initTexture(s.tex); await tick(); if (secs.get(k) !== s) return; }
      { const n = SEC / L.st + 1, i0 = (x0 - L.fx) / L.st, j0 = (z0 - L.fz) / L.st, pos = new Float32Array(n * n * 3); let lo = 1e9, hi = -1e9; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const y = L.at(clamp(j0 + j, 0, L.nz - 1) * L.nx + clamp(i0 + i, 0, L.nx - 1)); lo = Math.min(lo, y); hi = Math.max(hi, y); pos.set([x0 + i * L.st, y, z0 + j * L.st], (j * n + i) * 3); }
        if (!landG) { const q = new Uint16Array((n - 1) * (n - 1) * 6); let o = 0; for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const v = j * n + i; q.set([v, v + n, v + 1, v + 1, v + n, v + n + 1], o); o += 6; } landG = q; }
        const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(new THREE.BufferAttribute(landG, 1)); s.ball = new THREE.Sphere(new THREE.Vector3(x0 + SEC / 2, (lo + hi) / 2 + 8, z0 + SEC / 2), 290 + (hi - lo) / 2); const q = addTo(G, g, M.g, -2, s.ball), R = new THREE.Vector4(x0 - 1, z0 - 1, 386, 386); q.onBeforeRender = () => { const u = M.g.uniforms; u.uD.value = s.tex; u.uR.value = R; u.uK.value = s.k; M.g.uniformsNeedUpdate = true; }; }
      if (H.h) { const [p, c, n, ix, ni] = H.h, g = new THREE.BufferGeometry(), v = arr(Uint16Array, p, n * 4), id = new Uint16Array(n); for (let i = 0; i < n; i++) id[i] = v[i * 4 + 3]; g.setAttribute('position', new THREE.BufferAttribute(v.slice(), 4, true)); g.setAttribute('aC', new THREE.BufferAttribute(arr(Uint8Array, c, n * 4).slice(), 4, true)); g.setAttribute('aId', new THREE.BufferAttribute(id, 1, true)); g.setIndex(new THREE.BufferAttribute(n > 65535 ? arr(Uint32Array, ix, ni).slice() : Uint16Array.from(arr(Uint32Array, ix, ni)), 1)); const q = addTo(G, free(g), M.h, -1, s.ball); q.position.set(...H.lo); q.scale.setScalar(480); q.updateMatrix(); q.updateMatrixWorld(true); q.frustumCulled = true; g.boundingSphere = new THREE.Sphere(s.ball.center.clone().sub(q.position).divideScalar(480), s.ball.radius / 480); }
      if (H.tree) { const [a, b, n] = H.tree, g = new THREE.InstancedBufferGeometry(), B = arr(Uint8Array, b, n * 12), k = new Float32Array(n), id = new Float32Array(n), u = new Uint8Array(n * 4), d = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { k[i] = IK.indexOf(B[i * 12]); id[i] = B[i * 12 + 8] * 256 + B[i * 12 + 9]; for (let j = 0; j < 3; j++) { u[i * 4 + j] = B[i * 12 + 1 + j]; d[i * 4 + j] = B[i * 12 + 4 + j]; } u[i * 4 + 3] = B[i * 12 + 7]; }
        g.setAttribute('position', new THREE.Float32BufferAttribute([-.6, -.03, 0, .6, -.03, 0, .6, 1.08, 0, -.6, 1.08, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('aI', new THREE.InstancedBufferAttribute(arr(Float32Array, a, n * 4).slice(), 4)); g.setAttribute('aK', new THREE.InstancedBufferAttribute(k, 1)); g.setAttribute('aD', new THREE.InstancedBufferAttribute(id, 1)); g.setAttribute('aUp', new THREE.InstancedBufferAttribute(u, 4, true)); g.setAttribute('aDn', new THREE.InstancedBufferAttribute(d, 4, true)); g.instanceCount = n; addTo(G, g, M.t, 3, s.ball); }
      s.lamp = (H.lamp || []).map(v => new THREE.Vector3(...v)); RS.add(G); s.state = 'ready'; s.k = REAL.on ? .02 : 1; setSec(s); lampList();
    } catch (e) { secs.delete(k); console.warn('block', a, b, e.message); const q = secAll.findIndex(v => v[0] === a && v[1] === b), v = secAll.splice(q, 1)[0]; setTimeout(() => secAll.push(v), 8000); } finally { secBusy--; }
  }
  let secBusy = 0; const SR = touch ? 760 : 1250;
  function setSec(s) { const o = (s.b + 8) * 24 + s.a + 8, n = Math.round(s.k * 255); if (secVis[o] !== n) { secVis[o] = n; secT.needsUpdate = true; } }
  function loseSec(k) { const s = secs.get(k); if (!s) return; secs.delete(k); if (s.grp) { s.grp.removeFromParent(); s.grp.traverse(o => { if (o.geometry) { if (o.geometry.index?.array === landG) o.geometry.setIndex(null); o.geometry.dispose(); } }); } s.tex?.dispose(); s.k = 0; setSec(s); }
  function secStream(x, z, dt) {
    const want = []; for (const [a, b] of secAll) { const ax = X0 + a * SEC, az = Z0 + b * SEC, k = a * 100 + b, d = Math.hypot(Math.max(ax - x, 0, x - ax - SEC), Math.max(az - z, 0, z - az - SEC)); if (d < SR) { if (!secs.has(k)) want.push([d, a, b]); } else if (d > SR + 260 && secs.has(k)) { loseSec(k); lampList(); } }
    want.sort((p, q) => p[0] - q[0]); while (secBusy < 2 && want.length && (busyN < 2 || want[0][0] < 200)) { const [, a, b] = want.shift(); fetchSec(a, b); } for (const s of secs.values()) if (s.state === 'ready' && s.k < 1) { s.k = Math.min(1, s.k + dt / .9); setSec(s); }
  }
  function lampList() {
    const L = REAL.lamps = []; for (const s of secs.values()) if (s.lamp) L.push(...s.lamp); if (!lampG || !night) return; const v = new Float32Array(Math.max(4, L.length * 4)); L.forEach((p, i) => v.set([p.x, p.y, p.z, 1], i * 4)); lampG.dispose(); lampG.setAttribute('aI', new THREE.InstancedBufferAttribute(v, 4)); lampG.instanceCount = L.length;
  }
  function sky2() {                                                    // lamp glow, and the snow still falling
    const g = new THREE.InstancedBufferGeometry(), _ = lampG = g; g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array(4), 4)); g.instanceCount = 0; lampList();
    addTo(RS, g, mk(`attribute vec4 aI; varying vec2 vQ; varying float vF,vN; void main(){ vQ=position.xy; vec4 v=viewMatrix*vec4(aI.xyz,1.); float d=-v.z; vF=smoothstep(130.,30.,d); vN=exp(-d/520.); float s=max(3.4,d*.020); v.xy+=position.xy*s; v.z+=.25; gl_Position=projectionMatrix*v; }`, `precision highp float; varying vec2 vQ; varying float vF,vN; void main(){ float r=length(vQ); if(r>1.) discard; float a=exp(-r*5.2)*.34+exp(-r*17.)*1.1; a*=smoothstep(1.,.55,r); gl_FragColor=vec4(vec3(1.,.76,.46)*a*(.42+.58*vF)*vN,1.); }`, {}, { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }), 7);
    const n = Q.tier === 'high' ? 4200 : 2200, p = new Float32Array(n * 3), k = new Float32Array(n * 2); for (let i = 0; i < n; i++) { p.set([Math.random(), Math.random(), Math.random()], i * 3); k.set([Math.random(), Math.random()], i * 2); } const f = new THREE.BufferGeometry(); f.setAttribute('position', new THREE.BufferAttribute(p, 3)); f.setAttribute('aK', new THREE.BufferAttribute(k, 2));
    const m = mk(`attribute vec2 aK; varying vec3 vC; varying float vA; uniform float uPx; ${NOISE}${LIGHT} void main(){ vec3 B=vec3(26.,13.,26.),o=uCam-B*.5; float sp=.62+aK.x*.5; vec3 q=position*B+vec3(uTime*.42*(1.+aK.y*.4)+sin(uTime*(.7+aK.x)+aK.y*40.)*.22,-uTime*sp*1.25,-uTime*.40+cos(uTime*(.6+aK.y)+aK.x*30.)*.22); vec3 w=o+mod(q-o,B); vec4 v=viewMatrix*vec4(w,1.); gl_Position=projectionMatrix*v; float d=-v.z; float s=uPx*(.016+.018*aK.y)/max(d,.4); gl_PointSize=clamp(s,1.6,22.); vA=min(1.,s/1.6)*smoothstep(13.,9.,length(w-uCam))*smoothstep(.45,1.1,d); vC=vec3(.075,.092,.13); for(int i=0;i<4;i++){ vec3 l=uNear[i]-w; float d2=dot(l,l); vC+=uLampC*(uLampI*(lampPat(l.y*inversesqrt(d2))+.25)/(d2+1.5))*.42; } vC=min(vC,vec3(1.6)); }`,
      `precision highp float; varying vec3 vC; varying float vA; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; gl_FragColor=vec4(vC,smoothstep(1.,.25,r)*vA*.85); }`, { uPx }, { transparent: true, depthWrite: false });
    const pts = new THREE.Points(f, m); pts.frustumCulled = false; pts.matrixAutoUpdate = false; pts.renderOrder = 8; RS.add(pts); REAL.flakes = pts;
  }
  // ---------------------------------------------------------------- walking about
  REAL.has = (x, z) => !!tileAt(x, z);
  const tileAt = (x, z) => tiles.get(key(Math.floor((x - X0) / TS), Math.floor((z - Z0) / TS)));
  const ground = (x, z) => {
    const t = tileAt(x, z); if (t?.hm) { const g = t.H.g, n = t.hn, a = clamp((x - g[0]) * g[2] * n - .5, 0, n - 1.01), b = clamp((z - g[1]) * g[2] * n - .5, 0, n - 1.01), i = a | 0, j = b | 0, f = a - i, k = b - j, m = t.hm, o = j * n + i; return lerp(lerp(m[o], m[o + 1], f), lerp(m[o + n], m[o + n + 1], f), k) / 500 + t.hb; }
    const L = REAL.land, a = clamp((x - L.fx) / L.st, 0, L.nx - 1.01), b = clamp((z - L.fz) / L.st, 0, L.nz - 1.01), i = a | 0, j = b | 0, f = a - i, k = b - j, o = j * L.nx + i; return lerp(lerp(L.at(o), L.at(o + 1), f), lerp(L.at(o + L.nx), L.at(o + L.nx + 1), f), k) + .08;
  };
  // bridges: you can be on one or under it. Which depends on how high your feet are
  let DK = null; const deckMap = () => { DK = new Map(); let nk = 0; for (const d of REAL.town?.decks || []) { nk++; const n = d.p.length, E = [[0, 1], [n - 1, n - 2]].map(([i, j]) => { const [x, , z] = d.p[i], [X, , Z] = d.p[j], l = Math.hypot(x - X, z - Z) || 1; return [x, z, (x - X) / l, (z - Z) / l]; }); for (let i = 1; i < d.p.length; i++) { const [ax, ay, az] = d.p[i - 1], [bx, by, bz] = d.p[i], s = { ax, ay, az, ex: bx - ax, ey: by - ay, ez: bz - az, q: (bx - ax) ** 2 + (bz - az) ** 2 || 1e-6, w: d.w, a: i === 1, b: i === d.p.length - 1, k: nk, E }; for (let u = Math.floor((Math.min(ax, bx) - 5) / 12); u <= Math.floor((Math.max(ax, bx) + 5) / 12); u++) for (let v = Math.floor((Math.min(az, bz) - 5) / 12); v <= Math.floor((Math.max(az, bz) + 5) / 12); v++) { const k = u * 4096 + v; (DK.get(k) || DK.set(k, []).get(k)).push(s); } } } return DK; };
  const deckAt = (x, z, y) => { const L = (DK || deckMap()).get(Math.floor(x / 12) * 4096 + Math.floor(z / 12)); if (!L) return null; let b = null; const all = []; for (const s of L) { const t = ((x - s.ax) * s.ex + (z - s.az) * s.ez) / s.q; if (t < 0 && s.a && t * t * s.q > .01 || t > 1 && s.b && (t - 1) ** 2 * s.q > .01) continue; const c = clamp(t), px = s.ax + s.ex * c, pz = s.az + s.ez * c, d = Math.hypot(x - px, z - pz); if (d > s.w + .12) continue; let off = 0; for (const e of s.E) { const X = x - e[0], Z = z - e[1], A = X * e[2] + Z * e[3]; if (A > .1 && A < s.w + 1.5 && Math.abs(X * e[3] - Z * e[2]) < s.w + 1) { off = 1; break; } } if (off) continue; const h = s.ay + s.ey * c; if (h > y + (s.ey * s.ey > s.q * .3 ? 1.6 : .95)) continue; all.push(s.k, h); const near = Math.abs(h - b?.h) < (b?.k === s.k ? 1.75 : .6); if (!b || (near ? d < b.d - (b.k === s.k ? .002 : .02) : h > b.h)) b = { h, d, px, pz, w: s.w, k: s.k, end: (s.a && t < .02) || (s.b && t > .98) }; } if (b) for (let i = 0; i < all.length; i += 2) if (all[i] !== b.k && Math.abs(all[i + 1] - b.h) < .6) b.open = 1; return b; };      // open: another deck runs into this one here, so there's no parapet to stay inside
  // the first few steps on to a bridge: no railing or fence gets to close them off
  let GT = null; const gate = (x, z, y) => { if (y === undefined || !REAL.town?.decks?.length) return false; if (!GT || GT.of !== REAL.town) { GT = []; GT.of = REAL.town; for (const d of REAL.town.decks) for (const [i, j] of [[0, 1], [d.p.length - 1, d.p.length - 2]]) { const [x0, y0, z0] = d.p[i], [x1, , z1] = d.p[j], l = Math.hypot(x0 - x1, z0 - z1) || 1; GT.push([x0, z0, (x0 - x1) / l, (z0 - z1) / l, d.w, y0]); } } for (const [ax, az, ux, uz, w, h] of GT) { const X = x - ax, Z = z - az; if (X * X + Z * Z > 60) continue; const a = X * ux + Z * uz, b = Math.abs(X * uz - Z * ux); if (a > -1.2 && a < 4.2 && b < w - .1 && Math.abs(y - h) < 1.6) return true; } return false; };
  const gnd = (x, z, y) => { const g = ground(x, z); if (y === undefined || !REAL.town?.decks?.length) return g; const d = deckAt(x, z, y); return d && d.h > g ? d.h : g; };
  const lightAt = (x, z) => { const t = tileAt(x, z); if (!t?.pE || (night && !t.pD)) return night ? null : 1; const g = t.H.g, a = clamp(Math.floor((x - g[0]) * g[2] * 128), 0, 127), b = clamp(Math.floor((z - g[1]) * g[2] * 128), 0, 127), o = (b * 128 + a) * 4; if (!night) return t.pE[o] / 255; const e = [0, 1, 2].map(k => (t.pE[o + k] / 255) ** 2 * uni.uAM.value), d = [0, 1, 2].map(k => t.pD[o + k] / 127.5 - 1); return { e, d, w: Math.min(1, Math.hypot(...d)) }; };
  function push(o, r) { carBlock(o, r); TR.block(o, r); if (o.y !== undefined && REAL.town?.decks?.length) { const d = deckAt(o.x, o.z, o.y); if (d) { const g = ground(o.x, o.z); if (d.h > g + .42) { const m = Math.max(.1, d.w - r * .8 - .06); if (d.d > m && !d.end && !d.open) { o.x = d.px + (o.x - d.px) * m / d.d; o.z = d.pz + (o.z - d.pz) * m / d.d; } } if (d.h > g + 1. || o.y > d.h - .5 && o.y < d.h + 1.) return; } }      // up on a bridge, nothing down below can stop you
    const thin = gate(o.x, o.z, o.y); const over = o === pl && !pl.ground && pl.y > ground(o.x, o.z) + .38, L = over ? boxes(o.x, o.z).filter(c => c.h > 2) : boxes(o.x, o.z);      // a jump clears a fence or a garden wall
 for (let k = 0; k < 2; k++) for (const c of L) { const dx = o.x - c.x, dz = o.z - c.z, a = dx * c.ux + dz * c.uz, b = -dx * c.uz + dz * c.ux, ox = c.hw + r - Math.abs(a), oz = c.hd + r - Math.abs(b); if (ox <= 0 || oz <= 0 || thin && Math.min(c.hw, c.hd) < .1) continue; let na = a, nb = b; const ia = Math.abs(a) < c.hw, ib = Math.abs(b) < c.hd; if (!ia && !ib) { const ea = Math.abs(a) - c.hw, eb = Math.abs(b) - c.hd, d = Math.hypot(ea, eb); if (d >= r) continue; na = Math.sign(a) * (c.hw + ea * r / (d || 1e-4)); nb = Math.sign(b) * (c.hd + eb * r / (d || 1e-4)); } else if (ox < oz) na = (Math.sign(a) || 1) * (c.hw + r); else nb = (Math.sign(b) || 1) * (c.hd + r); o.x = c.x + na * c.ux - nb * c.uz; o.z = c.z + na * c.uz + nb * c.ux; } }
  const inPlay = (x, z) => { const p = REAL.play; let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > z) !== (p[j][1] > z) && x < (p[j][0] - p[i][0]) * (z - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]) c = !c; return c; };
  const edgeOf = (x, z) => { const p = REAL.play; let b = [1e18, x, z]; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const ax = p[j][0], az = p[j][1], ex = p[i][0] - ax, ez = p[i][1] - az, t = clamp(((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez)), qx = ax + ex * t, qz = az + ez * t, d = (qx - x) ** 2 + (qz - z) ** 2; if (d < b[0]) b = [d, qx, qz]; } return b; };
  const street = (x, z) => { let b = [11, null]; for (const [n, L] of REAL.roads) for (const l of L) for (let i = 1; i < l.length; i++) { const ax = l[i - 1][0], az = l[i - 1][1], ex = l[i][0] - ax, ez = l[i][1] - az; if (Math.min(ax, l[i][0]) - 12 > x || Math.max(ax, l[i][0]) + 12 < x) continue; const t = clamp(((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez || 1)), d = Math.hypot(ax + ex * t - x, az + ez * t - z); if (d < b[0]) b = [d, n]; } return b[1]; };
  const TOWNS = [['Duntocher', -130, 3], ['Hardgate', 640, 30], ['Parkhall', 60, 430], ['Radnor Park', 330, 790], ['Radnor Park', 590, 700], ['Braidfield', 650, 330], ['Kilbowie', 620, 1150], ['Kilbowie', 250, 1150], ['Dalmuir', -497, 930], ['Dalmuir', -420, 1250], ['Mountblow', -787, 298], ['Old Kilpatrick', -1994, -180], ['Drumry', 1186, 1230], ['Linnvale', 1423, 1641], ['Whitecrook', 1200, 1995], ['Clydebank', 520, 1660], ['Clydebank', 470, 1840], ['Clydebank', 780, 1560], ['Clydebank', 640, 1900], ['Clydebank', 320, 1400], ['Queens Quay', 400, 2080], ['Queens Quay', 520, 2240], ['Dalmuir', -650, 900], ['Dalmuir', -620, 1300], ['Mountblow', -930, 560], ['Mountblow', -1000, 820], ['Yoker', 1600, 2450]];
  const areaName = (x, z) => z > 60 || x < -760 ? TOWNS.reduce((b, t) => { const d = Math.hypot(t[1] - x, t[2] - z); return d < b[0] ? [d, t[0]] : b; }, [1e9, ''])[1] : x > 540 && z < -112 - Math.max(0, x - 700) * .02 ? 'Faifley' : x > 470 && z > -190 ? 'Hardgate' : 'Duntocher';
  REAL.head = { p: new THREE.Vector3(0, -99, 0), d: new THREE.Vector3(0, 0, 1), side: new THREE.Vector3(), back: new THREE.Vector3(), pow: 1, tail: 0 };                   // the headlight of whatever you're on
  let spot = null, lookT = 0, end = 0, envAt = [1e9, 0], envI = -1, grassT = 0;
  REAL.fence = () => { if (inPlay(pl.x, pl.z)) return false; const e = edgeOf(pl.x, pl.z); if (e[0] > 1e-6) { pl.x = e[1]; pl.z = e[2]; } if (end <= 0) { end = 8; toast('That’s as far as the photo-real town goes this way.', 3); } return true; };
  REAL.ahead = (x, z, hx, hz) => { for (let d = 1; d < 26; d += 5) { const k = key(Math.floor((x + hx * d - X0) / TS), Math.floor((z + hz * d - Z0) / TS)); if (index.has(k) && tiles.get(k)?.state !== 'ready') return Math.max(0, d - 2) * 1.1; } return 99; };      // the fastest it's safe to ride while the next streets come in
  REAL.step = dt => {
    let ix = stick.x, iy = stick.y; const kx = keyX(); ix += kx; if (keys.has('KeyS') || keys.has('ArrowDown')) iy += 1; if (keys.has('KeyW') || keys.has('ArrowUp')) iy -= 1; let m = Math.hypot(ix, iy); const ry = clamp(iy, -1, 1); if (m > 1) { ix /= m; iy /= m; m = 1; } if (show) { showStep(dt); stream(pl.x, pl.z, dt); folkStep(dt); LIFE.light(dt); ballStep(dt); refill(false); return; } if (sheet || busy || talk) ix = iy = m = 0; if (pl.sled) { sledge(dt, ix); me.grp.position.y += .05; } else if (CAR.on) drive(dt, ry, kx); else if (RIDE.on) scooter(dt, ry, kx); else {
    const run = S.run || keys.has('ShiftLeft') || keys.has('ShiftRight'), sp = m < .12 ? 0 : (run ? (pl.warm > 0 ? 8.6 : 7.4) : 3.1) * Math.max(.4, m) * astride(iy, m), a = cam.yaw; let vx = 0, vz = 0; if (sp) { vx = (-Math.sin(a) * -iy + Math.cos(a) * ix) / (m || 1) * sp; vz = (-Math.cos(a) * -iy - Math.sin(a) * ix) / (m || 1) * sp; } if (!facing) pl.yaw = a + Math.PI;
    const k = 1 - Math.exp(-(pl.ground ? 11 : 3) * dt); pl.vx = lerp(pl.vx, vx, k); pl.vz = lerp(pl.vz, vz, k); const wasX = pl.x, wasZ = pl.z; pl.x += pl.vx * dt; pl.z += pl.vz * dt; const nk = key(Math.floor((pl.x - X0) / TS), Math.floor((pl.z - Z0) / TS)); if (index.has(nk) && tiles.get(nk)?.state !== 'ready') { pl.x = wasX; pl.z = wasZ; pl.vx = pl.vz = 0; } push(pl, .28); LIFE.bump(pl); }
    end -= dt; REAL.fence(); TR.step(dt); TRN.step(dt);
    const gy = gnd(pl.x, pl.z, pl.y); if (pl.sled) pl.ground = true; else if (!onWheels()) { if (wantJump > 0 && pl.ground && !talk) { pl.vy = 5.2; pl.ground = false; wantJump = 0; thud(600, .08, .12); } wantJump -= dt; if (pl.ground) pl.y = lerp(pl.y, gy, 1 - Math.exp(-20 * dt)); else { pl.vy -= 16 * dt; pl.y += pl.vy * dt; if (pl.y <= gy && pl.vy < 0) { pl.y = gy; pl.ground = true; pl.vy = 0; thud(900, .1, .22); } }
    const v = Math.hypot(pl.vx, pl.vz); if (pl.ground && v > .6) { stepT += v * dt; if (stepT > (v > 5 ? 1.35 : .82)) { stepT = 0; if (night) { thud(2100, .055, .13); setTimeout(() => thud(1500, .05, .09), 45); pl.foot = -(pl.foot || 1); print(pl.foot); } else thud(520, .035, .10, 2); } }
    pl.throwT = Math.max(0, pl.throwT - dt); pose(me, dt, v * 1.35, { air: !pl.ground && pl.vy !== 0, throwing: pl.throwT > 0 ? 1 - pl.throwT / .45 : 0, nod: talk ? .05 : 0, ...gait(v) }); me.grp.position.set(pl.x, pl.y + .015, pl.z); me.grp.rotation.set(0, pl.yaw, 0); }
    if (night) {                                                    // lit by whichever lamp or window is strongest where they stand
      const l = lightAt(pl.x, pl.z) || { e: [.16, .18, .22], d: [0, .4, 0], w: .4 }, k = 1 - Math.exp(-7 * dt), m = REAL.me ??= { e: [...l.e], d: [...l.d], w: l.w }; for (let i = 0; i < 3; i++) { m.e[i] = lerp(m.e[i], l.e[i], k); m.d[i] = lerp(m.d[i], l.d[i], k); } m.w = lerp(m.w, l.w, k);
      REAL.lamp.color.setRGB(...m.e); REAL.lamp.intensity = 3.0 * m.w; REAL.lamp.position.set(...m.d).normalize().multiplyScalar(50); REAL.hemi.color.setRGB(...m.e.map((v, i) => v * (1 - m.w * .55) + [.030, .042, .07][i])); REAL.hemi.groundColor.copy(REAL.hemi.color).multiplyScalar(.75); REAL.hemi.intensity = 2.6;
      REAL.shadowDir.set(m.d[0], Math.max(m.d[1], .34 * m.w), m.d[2]).normalize(); uni.uPSk.value = .8;
    } else { const lit = lightAt(pl.x + uni.uSun.value.x * .5, pl.z + uni.uSun.value.z * .5); REAL.lit = lerp(REAL.lit ?? 1, lit, 1 - Math.exp(-9 * dt)); REAL.lamp.intensity = 3.3 * REAL.lit; REAL.hemi.intensity = 1.5 + .7 * REAL.lit; }
    REAL.hush = Math.max(0, (REAL.hush || 0) - dt); lookT -= dt; if (lookT < 0 && !talk && !REAL.hush) { lookT = .5; const n = street(pl.x, pl.z); if (n && n !== spot) { spot = n; banner(n, areaName(pl.x, pl.z), 2.4); } }
    if (!sheet) { folkStep(dt); LIFE.light(dt); dogStep(dt); ballStep(dt); interactStep(); questStep(dt); if (night) flyStep(dt); talkCam(dt); }   // the story goes on: people, presents, and Santa over once a minute
    stream(pl.x + pl.vx * (onWheels() ? 1.5 : 0), pl.z + pl.vz * (onWheels() ? 1.5 : 0), dt);                     // on the scooter, look further up the road
    // the camera: same angles as the rest of the game, a little closer
    const want = lerp(clamp(cam.dist * .72, 2.2, 7.5) + rideBack() * .8, 3.3, cam.t || 0), hy = pl.y + (CAR.on ? CAR.body.meta.top * .5 + .62 : RIDE.on ? 1.24 : 1.12), cp = Math.cos(cam.pitch), sy = Math.sin(cam.pitch), dx = Math.sin(cam.yaw) * cp, dz = Math.cos(cam.yaw) * cp; let d = want;
    for (let q = .5; q < want; q += .2) { const x = pl.x + dx * q, z = pl.z + dz * q, y = hy + sy * q; if (y < gnd(x, z, pl.y) + .16) { d = q - .2; break; } let hit = false; for (const c of boxes(x, z)) { if (c.h < 2) continue; const ex = x - c.x, ez = z - c.z; if (Math.abs(ex * c.ux + ez * c.uz) < c.hw + .16 && Math.abs(-ex * c.uz + ez * c.ux) < c.hd + .16) { hit = true; break; } } if (hit) { d = q - .25; break; } }
    d = Math.max(CAR.on ? 2.5 : .7, d); if (cam.shake > 0) cam.shake -= dt; cam.d = d < cam.d ? lerp(cam.d, d, 1 - Math.exp(-18 * dt)) : lerp(cam.d, d, 1 - Math.exp(-3.5 * dt)); camera.position.set(pl.x + dx * cam.d, Math.max(hy + sy * cam.d + .06, gnd(pl.x + dx * cam.d, pl.z + dz * cam.d, pl.y) + .14), pl.z + dz * cam.d); if (cam.shake > 0) camera.position.y += Math.sin(U.uTime.value * 60) * cam.shake * .16; me.grp.visible = cam.d > .95; { const k = cam.t || 0, ox = facing ? (facing.x - pl.x) * .5 * k : 0, oz = facing ? (facing.z - pl.z) * .5 * k : 0; camera.position.x += ox; camera.position.z += oz; camera.lookAt(pl.x - dx * 2 + ox, hy - sy * 2 + .1 - k * .85, pl.z - dz * 2 + oz); }
    refill(false); grassT -= dt; if (grassT < 0) { grassT = .3; grass(); }
  };
  // what shines back from glass, paint and wet tar: a small all-round picture, retaken one side at a time as you move
  const CF = [[1, 0, 0, 0, -1, 0], [-1, 0, 0, 0, -1, 0], [0, 1, 0, 0, 0, 1], [0, -1, 0, 0, 0, -1], [0, 0, 1, 0, -1, 0], [0, 0, -1, 0, -1, 0]], ccam = new THREE.PerspectiveCamera(90, 1, .2, 6000);
  function shootFace(i, p) {
    const f = CF[i], fl = REAL.flakes?.visible, mv = me.grp.visible, ea = uni.uCam.value.clone(); ccam.up.set(f[3], f[4], f[5]); ccam.position.set(...p); ccam.lookAt(p[0] + f[0], p[1] + f[1], p[2] + f[2]); ccam.projectionMatrix.makePerspective(-.2, .2, .2, -.2, .2, 6000, ccam.coordinateSystem); ccam.projectionMatrix.elements[0] *= -1; ccam.projectionMatrixInverse.copy(ccam.projectionMatrix).invert(); ccam.updateMatrixWorld(true);
    if (REAL.flakes) REAL.flakes.visible = false; me.grp.visible = false; const vv = REAL.veil.map(o => o.visible); REAL.veil.forEach(o => o.visible = false); uni.uCam.value.set(...p); cubeB.texture.generateMipmaps = i === 5; const sh = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.setRenderTarget(cubeB, i); renderer.clear(); const gl = renderer.getContext(); gl.frontFace(gl.CW); renderer.render(RS, ccam); renderer.setRenderTarget(null); renderer.shadowMap.enabled = sh; uni.uCam.value.copy(ea); if (REAL.flakes) REAL.flakes.visible = fl; me.grp.visible = mv; REAL.veil.forEach((o, i) => o.visible = vv[i]);
  }
  function envStep() {
    const e = [camera.position.x, camera.position.y + .6, camera.position.z]; if (envI < 0) { if (Math.hypot(e[0] - envAt[0], e[2] - envAt[1]) < 46 + Math.hypot(pl.vx, pl.vz) * 3) return; envI = 0; REAL.envP = e; } shootFace(envI, REAL.envP); if (++envI === 6) { envI = -1; envAt = [REAL.envP[0], REAL.envP[2]]; [cube, cubeB] = [cubeB, cube]; uni.uEnv.value = cube.texture; uni.uEnvK.value = 1; }
  }
  const finish = (S1, n) => {                                             // draw a scene, let the bright parts glow, then develop it like a photograph
    renderer.setRenderTarget(rtS); renderer.clear(); renderer.render(S1, camera); let src = rtS; renderer.autoClear = false; finR.uniforms.uN.value = n;
    rtB.forEach((r, i) => { mDown.uniforms.t.value = src.texture; mDown.uniforms.p.value.set(.5 / r.width, .5 / r.height); mDown.uniforms.k.value = i === 0 ? 1 : 0; pass(mDown, r); src = r; }); for (let i = rtB.length - 1; i > 0; i--) { mUp.uniforms.t.value = rtB[i].texture; mUp.uniforms.p.value.set(1 / rtB[i].width, 1 / rtB[i].height); pass(mUp, rtB[i - 1]); }
    finR.uniforms.t.value = rtS.texture; finR.uniforms.b.value = rtB[0].texture; pass(finR, null); renderer.autoClear = true;
  };
  REAL.draw = () => {
    if (pl.room?.real) { renderer.info.reset(); const old = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.setClearColor('#050403', 1); finish(ROOM.scene(), .8); renderer.shadowMap.enabled = old; return; }
    renderer.info.reset(); if (camera.far < 6000) { REAL.cf = camera.far; camera.far = 6000; camera.updateProjectionMatrix(); } uni.uCut.value = rtS.samples ? .05 : .5; uni.uCam.value.copy(camera.position); const old = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false;
    if (night) { const u = uni.uHL.value, h = REAL.head, on = onWheels(); if (!CAR.on) { h.side.set(0, 0, 0); h.pow = 1; h.tail = 0; } u.w = lerp(u.w, on ? h.pow : 0, on ? .12 : 1); u.set(h.p.x, h.p.y, h.p.z, u.w); uni.uHD.value.copy(h.d); uni.uHS.value.copy(h.side); uni.uTL.value.set(h.back.x, h.back.y, h.back.z, h.tail); }
    if (!REAL.still) envStep();
    { const c = ps.cam, w = CAR.on ? 2.35 : 1.5; if (c.right !== w) { c.left = c.bottom = -w; c.right = c.top = w; c.updateProjectionMatrix(); } const s = night ? REAL.shadowDir : uni.uSun.value; c.position.set(pl.x + s.x * 8, pl.y + .6 + s.y * 8, pl.z + s.z * 8); c.lookAt(pl.x, pl.y + .6, pl.z); c.updateMatrixWorld(); uni.uPM.value.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse); const vis = me.grp.visible; me.grp.visible = true; const un = RIDE.under.visible; RIDE.under.visible = false; ps.scene.add(me.grp); const cg = CAR.on && CAR.body?.G, us = under2(), uv = us.visible; if (cg) { us.visible = false; ps.scene.add(cg); } renderer.setRenderTarget(ps.rt); renderer.setClearColor('#000', 0); renderer.clear(); renderer.render(ps.scene, c); RS.add(me.grp); if (cg) { RS.add(cg); us.visible = uv; } me.grp.visible = vis; RIDE.under.visible = un; renderer.setClearColor(night ? '#0b1120' : '#9fb6d6', 1); }
    if (night) { const e = camera.position, dx = -Math.sin(cam.yaw), dz = -Math.cos(cam.yaw), B = [[1e9, null], [1e9, null], [1e9, null], [1e9, null]]; for (const l of REAL.lamps) { const x = l.x - e.x, z = l.z - e.z; if (x > 70 || x < -70 || z > 70 || z < -70) continue; const q = Math.hypot(x, l.y - e.y, z) - (x * dx + z * dz) * .35; if (q >= B[3][0]) continue; let i = 3; while (i > 0 && B[i - 1][0] > q) { B[i] = B[i - 1]; i--; } B[i] = [q, l]; } for (let i = 0; i < 4; i++) if (B[i][1]) uni.uNear.value[i].copy(B[i][1]); else uni.uNear.value[i].set(0, -99, 0); } finish(RS, +night); renderer.shadowMap.enabled = old;
  };
  const NOLAMP = BLACK;
  function look(on, part) {                                              // the player borrows the village's paint, so swap dusk for day
    if (on) { RS.add(me.grp); LIFE.enter(RS); land(); if (night) { REAL.sp ??= sleigh.parent; RS.add(sleigh); lap = 25; } paint(true); }
    else { LIFE.leave(); paint(false); scene.add(me.grp); land(); REAL.sp?.add(sleigh); outside(); }
    document.body.classList.toggle('real', on);
  }
  function paint(on) {
    if (on) { saved = { mid: U.uMid.value.clone(), low: U.uLow.value.clone(), lm: U.uLM.value, fog: U.uFogK.value, ins: U.uInside.value }; U.uMid.value.set(night ? '#1c2536' : '#7f93ad'); U.uLow.value.set(night ? '#2a3346' : '#8d99a8'); U.uLM.value = NOLAMP; U.uFogK.value = 0; U.uInside.value = 1; me.grp.scale.setScalar(.8); renderer.setClearColor(night ? '#0b1120' : '#9fb6d6', 1); }
    else { U.uMid.value.copy(saved.mid); U.uLow.value.copy(saved.low); me.grp.scale.setScalar(1); renderer.setClearColor('#1a0f1c', 1); if (REAL.cf) { camera.far = REAL.cf; camera.updateProjectionMatrix(); } }
  }
  // going through a door: the village's own rooms keep their own paint
  REAL.indoors = (on, rl) => { if (on) { paint(false); $('#act').hidden = true; if (rl) { paint(true); me.grp.scale.setScalar(1); } else { scene.add(me.grp); LIFE.scene(scene); } } else { if (rl) { ROOM.leave(); U.uLM.value = NOLAMP; U.uFogK.value = 0; U.uInside.value = 1; me.grp.scale.setScalar(.8); renderer.setClearColor(night ? '#0b1120' : '#9fb6d6', 1); } else paint(true); RS.add(me.grp); LIFE.scene(RS); REAL.me = null; spot = null; lookT = 3; } };
  REAL.keep = dt => { const b = pl.room?.back; if (b) stream(b[0], b[1], dt); };                     // the street outside stays ready while you're in
  const ready2 = async (mode, say, at) => { if (have === mode) return; drop(); night = mode === 2; await load(say, at); for (const t of tiles.values()) setVis(t.i, t.j, 1); dirty = false; camera.position.set(at[0], ground(...at) + 1.6, at[1]); uni.uCam.value.copy(camera.position); refill(true); bulbs(); grass(); renderer.setClearColor(night ? '#0b1120' : '#9fb6d6', 1); envAt = [1e9, 0]; envI = -1; for (let i = 0; i < 6; i++) envStep(); have = mode; };
  const START = () => REAL.town?.pts.start || [636.5, -48.6, 1.45];
  const LAST = () => { const a = S.at; return a && a.r && [a.x, a.z, a.c].every(isFinite) && (!REAL.town || inPlay(a.x, a.z)) ? a : null; };      // where you were when you last put it down
  REAL.set = async (want, say = () => { }) => {
    if (REAL.busy || want === REAL.mode) return; REAL.busy = true; const was = REAL.mode;
    try {
      if (want) {
        const at = was ? [pl.x, pl.z] : LAST() ? [S.at.x, S.at.z] : [636.5, -48.6]; if (was) { me.grp.removeFromParent(); REAL.on = false; scene.add(me.grp); }
        try { await ready2(want, say, at); } catch (e) { have = 0; if (was) { look(false, true); REAL.mode = 0; restore(); } throw e; }
        await new Promise(ok => fadeTo(() => { quiet(); dismount(); if (pl.room) outside(); if (!was) { REAL.back = [pl.x, pl.z, pl.yaw, cam.yaw]; opening(); } Object.assign(pl, { vx: 0, vz: 0, vy: 0, ground: true }); pl.y = ground(pl.x, pl.z); if (was) look(false, true); look(true); $('#toast').classList.remove('on'); REAL.on = true; REAL.mode = want; REAL.me = null; spot = null; S.real = want + 1; save(); if (playing) banner(LAST() ? 'Back in the photo-real town' : 'Hardgate Cross', want === 2 ? 'Christmas Eve, about ten to nine.' : 'The same town by daylight.', 4); lookT = 6; ok(); }));
      } else await new Promise(ok => fadeTo(() => { look(false); REAL.on = false; REAL.mode = 0; if (REAL.cf) { camera.far = REAL.cf; camera.updateProjectionMatrix(); } restore(); S.real = 0; save(); ok(); })); if (!want && touch) drop();      // a phone needs the memory back
    } finally { REAL.busy = false; }
  };
  const opening = () => { const l = LAST(), [x, z] = l ? [l.x, l.z] : START(); Object.assign(pl, { x, z, yaw: l ? l.y : 1.45 + Math.PI }); cam.yaw = l ? l.c : 1.45; cam.pitch = .1; cam.d = 3; };
  REAL.afresh = async () => { S.at = null; const [x, z, a] = START(); if (Math.hypot(pl.x - x, pl.z - z) > 40) await REAL.go(x, z, a); };
  // behind the title: a slow look round Hardgate Cross
  let titleT = 0; REAL.title = dt => { titleT += dt; const l = LAST(); if (l) { const a = l.c + Math.sin(titleT * .05) * .22, y = ground(l.x, l.z) + 1.75; camera.position.set(l.x, y, l.z); camera.lookAt(l.x - Math.sin(a) * 10, y + .9, l.z - Math.cos(a) * 10); me.grp.visible = false; folkStep(dt); LIFE.light(dt); if (night) flyStep(dt); stream(l.x, l.z, dt); refill(false); return; } const a = 1.05 + Math.sin(titleT * .05) * .32, [x, z] = START(), tall = innerHeight > innerWidth, cx = x + (tall ? 3 : 5), cz = z + 2.6; camera.position.set(cx, ground(cx, cz) + 2.1, cz); camera.lookAt(cx - Math.sin(a) * 10, ground(cx, cz) + (tall ? 3.6 : 3.1), cz - Math.cos(a) * 10); me.grp.visible = false; folkStep(dt); LIFE.light(dt); if (night) flyStep(dt); stream(x, z, dt); refill(false); };
  REAL.begin = () => { opening(); pl.y = gnd(pl.x, pl.z, S.at?.h ?? 99); me.grp.visible = true; me.grp.position.set(pl.x, pl.y, pl.z); camera.position.set(pl.x, pl.y + 1.6, pl.z); refill(true); lookT = 9; };
  const restore = () => { const b = REAL.back; Object.assign(pl, { x: b[0], z: b[1], yaw: b[2], vx: 0, vz: 0, vy: 0, ground: true }); cam.yaw = b[3]; pl.y = groundAt(pl.x, pl.z, 99); lod(pl.x, pl.z); };
  REAL.go = async (x, z, yaw) => { Object.assign(pl, { x, z, vx: 0, vz: 0, vy: 0, ground: true }); if (yaw != null) cam.yaw = yaw; await REAL.settle(x, z); pl.y = gnd(pl.x, pl.z, 99); outOf(pl); push(pl, .28); pl.y = gnd(pl.x, pl.z, 99); spot = null; lookT = .1; };
  function outOf(o) { for (const t of tiles.values()) for (const p of t.solid || []) { let c = false, b = [1e9, 0, 0]; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [ax, az] = p[j], [bx, bz] = p[i]; if (Math.max(ax, bx) < o.x - 60 || Math.min(ax, bx) > o.x + 60) { c = false; b[0] = 1e9; break; } if ((bz > o.z) !== (az > o.z) && o.x < (ax - bx) * (o.z - bz) / (az - bz) + bx) c = !c; const ex = bx - ax, ez = bz - az, k = clamp(((o.x - ax) * ex + (o.z - az) * ez) / (ex * ex + ez * ez || 1)), qx = ax + ex * k - o.x, qz = az + ez * k - o.z, d = Math.hypot(qx, qz); if (d < b[0]) b = [d, qx, qz]; } if (c && b[0] < 1e8) { const k = (b[0] + .75) / (b[0] || 1e-3); o.x += b[1] * k; o.z += b[2] * k; } } }      // dropped into somebody's living room? out to the nearest wall
  REAL.settle = async (x, z) => { for (let n = 0; n < 900; n++) { stream(x, z, 1); const need = [...index].filter(k => { const i = keyI(k), j = keyJ(k), ax = X0 + i * TS, az = Z0 + j * TS; return Math.hypot(Math.max(ax - x, 0, x - ax - TS), Math.max(az - z, 0, z - az - TS)) < NEAR; }); if (need.every(k => tiles.get(k)?.state === 'ready') && secAll.every(([a, b]) => Math.hypot(Math.max(X0 + a * SEC - x, 0, x - X0 - a * SEC - SEC), Math.max(Z0 + b * SEC - z, 0, z - Z0 - b * SEC - SEC)) > (REAL.still === 0 ? SR : 380) || secs.get(a * 100 + b)?.state === 'ready')) break; await new Promise(r => setTimeout(r, 30)); } for (const t of tiles.values()) if (t.state === 'ready') { t.fade = 1; setVis(t.i, t.j, 1); } for (const q of secs.values()) if (q.state === 'ready') { q.k = 1; setSec(q); } dirty = true; stream(x, z, 1); };
  // where the signpost can take you while the photo-real town is on
  const SPOTS = { tree: [627.5, -46.6, 1.05], cross: [648, -47.5, 1.3], fields: [-152, -603, -2.3], trinity: [231.5, -95.5, 3.05], bridge: [216, -92.5, 2.6], west: [-106, 38, 3.1], joseph: [1352, -446, .76], kirk: [757, -412, 3.35] }, SAY = { tree: 'At Hardgate Cross. Pip’s here, with hot chocolate and tablet at the stalls.', fields: 'Open fields above the village, a long view, and the best sledging in Duntocher.', skate: 'Below Abbeylands Road.', dunti: 'Known to everyone as the Dunti.', tavern: 'The sandstone pub on the corner of Morrison Street.', goldenhill: 'Cream walls and a long black sign.', stone: 'Up in Auchnacraig Park, among the trees.' };
  const SAYD = { fields: 'Open fields above the village, Highland cows and a long view.', dunti: 'Known to everyone as the Dunti. Quiz night’s on.', tavern: 'The sandstone pub on the corner of Morrison Street. Live music.', golf: 'Mind your head.', skate: 'Two ramps, below Abbeylands Road.' };
  REAL.places = () => PLACES.map(p => { const s = SPOTS[p.id] || [p.tp[0], p.tp[1], p.tp[2] + Math.PI]; return { ...p, n: p.id === 'tree' ? 'The Big Tree' : p.n, f: (!fest && SAYD[p.id]) || SAY[p.id] || p.f, real: s }; }).filter(p => p.id !== 'family' && (fest || p.id !== 'tree') && inPlay(p.real[0], p.real[1])).concat([...REAL.more, ...(REAL.town?.tp || [])].map(m => ({ r: 6, x: m.real[0], z: m.real[1], ...m })));
  REAL.more = [
    { id: 'glenheadt', n: 'The Glenhead Tavern', f: 'Low and white, with the bar on the left and the lounge on the right.', real: [82, -40.5, .5] },
    { id: 'chapel', n: 'Chapel Road', f: 'St Mary’s on one side, the primary school on the other.', real: [-31, -92, 2.8] },
    { id: 'garage', n: 'The Peugeot garage', f: 'The car dealer. Scooters from £1,000, cars from £4,000. Ask for Gordon.', real: SHOPS.real.lotTp },
    { id: 'shops', n: 'Hardgate shops', f: 'Cafe, chemist, baker and chippy, all in a row.', real: SHOPS.real.shopTp },
    { id: 'round', n: 'Hardgate Roundabout', f: 'The big tree is lit until the bells.', real: [628, -101, 1.9] },
    { id: 'terminus', n: 'Faifley Terminus', f: 'The top of the bus route, under the hills.', real: [1404, -183, 1.9] },
    { id: 'bryson', n: 'Bryson Street', f: 'Four-storey flats on both sides.', real: [1388.3, -303.6, 1.96] },
    { id: 'edin', n: 'Edinbarnet Primary', f: 'The new school campus, above Faifley Road.', real: [936, -505, .1] },
    { id: 'carleith', n: 'Carleith Primary', f: 'The west end, by Stark Avenue.', real: [-521, -98, 1.7] },
    { id: 'craigielea', n: 'Craigielea Road', f: 'Flats, terraces and a long slide home.', real: [-150, -245, -1.6] }
  ];
  const spotArea = p => p.real[1] > 60 || p.real[0] < -760 ? areaName(p.real[0], p.real[1]) : p.real[0] > 700 && p.real[1] < -200 ? 'Faifley' : p.real[0] > 470 ? 'Hardgate' : 'Duntocher';
  REAL.areaOf = spotArea;
  REAL.hop = async p => { if (pl.room) { outside(); REAL.indoors(false); } const q = p.real || REAL.places().find(k => k.id === p.id)?.real; if (!q) { toast('That one’s outside the photo-real town.', 3); return; } if (REAL.busy) return; REAL.busy = true; $('#fade').classList.add('on'); quiet(); try { await new Promise(r => setTimeout(r, TEST ? 0 : 380)); await REAL.go(...q); pl.yaw = q[2] + Math.PI; cam.pitch = .1; refill(true); grass(); lookT = 0; } finally { $('#fade').classList.remove('on'); REAL.busy = false; } };
  REAL.inside = (x, z) => { const o = { x, z }; outOf(o); return o.x !== x || o.z !== z; };
  REAL.free = o => { outOf(o); push(o, .28); }; REAL.ground = gnd; REAL.deckAt = deckAt; REAL.push = push; REAL.lightAt = lightAt; REAL.inPlay = inPlay;
  REAL.hits = (x, y, z) => { const g = ground(x, z); for (const c of boxes(x, z)) if (y < g + (c.h > 2 ? 5 : .75) && Math.abs((x - c.x) * c.ux + (z - c.z) * c.uz) < c.hw + .05 && Math.abs(-(x - c.x) * c.uz + (z - c.z) * c.ux) < c.hd + .05) return true; return false; };
  const inPoly = (p, x, z) => { let c = false; for (let i = 0, j = p.length - 2; i < p.length; j = i, i += 2) { const az = p[i + 1], bz = p[j + 1]; if ((az > z) !== (bz > z) && x < (p[j] - p[i]) * (z - az) / (bz - az) + p[i]) c = !c; } return c; }, inWet = (x, z) => (REAL.town?.wet || []).find(p => inPoly(p, x, z));
  REAL.reach = (x, z) => {                                        // the nearest spot to that one where a person could stand: inside the edge of the town, and not in the canal or the dock
    const ok = (a, b) => inPlay(a, b) && !inWet(a, b), ring = (a, b, r) => { for (let i = 0; i < 24; i++) { const t = i * .2618, X = a + Math.cos(t) * r, Z = b + Math.sin(t) * r; if (ok(X, Z) && ok(a + Math.cos(t) * r * 2, b + Math.sin(t) * r * 2)) return [X, Z]; } };
    if (!inPlay(x, z)) { const e = edgeOf(x, z); [x, z] = ring(e[1], e[2], 1.5) || [e[1], e[2]]; } if (!inWet(x, z)) return [x, z];
    for (let r = 2; r < 160; r += 2) { const q = ring(x, z, r); if (q) return q; } return [x, z]; }; REAL.wet = inWet; REAL.near = (x, z) => { const n = street(x, z); return n && `${n}, ${areaName(x, z)}`; };
  REAL.veil = []; REAL.debug = () => ({ push, RS, uni, ground, tiles, pools, refill, grass, envStep, reenv: () => { envAt = [1e9, 0]; envI = -1; for (let i = 0; i < 6; i++) envStep(); }, inPlay, lightAt, T, boxes });
}
