// ============================================================ the photo-real street (Settings, "Photo-real street")
// Dumbarton Road from the Village Tavern to the Glenhead Tavern, on a snowy Christmas Eve or by day. Made in advance by real/src (Python):
// footprints from OpenStreetMap, surfaces from scanned CC0 materials, sun and sky light worked out beforehand and stored in
// pictures, so a phone only has to draw it. Nothing here is fetched until the setting is switched on.
const REAL = { on: false, mode: 0, busy: false, base: 'real/' };        // mode: 0 off, 1 day, 2 snowy night
{
  const SUNC = 'vec3(3.35,3.08,2.62)', LO = [-260, -20, -190], SCL = 520; let RS, H, uni, finR, ps, saved, cube, lightAt = null, have = 0, night = false; const T = {}, own = [];
  const NOISE = `float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}`;
  const LIGHT = `
    #ifdef NIGHT
    #define SKYG .19
    #else
    #define SKYG 1.95
    #endif
    uniform sampler2D uLS,uLA,uGS,uGA,uPS,uSky; uniform samplerCube uEnv; uniform mat4 uPM; uniform vec4 uG0,uG1; uniform vec3 uSun; uniform float uAM,uEnvK,uTime,uCut; uniform vec3 uCam;
    vec2 gUV(vec2 p){ return vec2((dot(p,uG1.xy)-uG0.x)*uG0.z,(dot(p,uG1.zw)-uG0.y)*uG0.w); }
    vec3 skyAt(vec3 d){ float a=atan(d.x,d.z)-atan(uSun.x,uSun.z); vec3 c=texture2D(uSky,vec2(fract(.5-a/6.28318),clamp(asin(clamp(d.y,0.,1.))/1.5708,.004,.996))).rgb; return c*c*4.*SKYG; }
    vec3 envAt(vec3 d,float r){ return uEnvK>0.?textureLod(uEnv,d,r*7.).rgb:vec3(.5,.62,.8); }
    
    #ifdef NIGHT
    uniform sampler2D uMask,uSnD,uSnN,uLump; uniform vec3 uLampP[NL]; uniform vec3 uNear[4]; uniform vec3 uLampC; uniform float uLampI,uPSk;
    vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.050,.062,.092),1.-exp(-d/210.)); }
    float lampPat(float c){ return c>.1?(.4+1.9*(1.-c*c))*clamp((c-.1)/.14,0.,1.)*(.55+.45*c):0.; }
    #else
    vec3 hazed(vec3 c,vec3 v){ float d=length(v); return mix(c,vec3(.62,.72,.86),(1.-exp(-d/620.))*.8); }
    #endif
    `;
  const VERT = `attribute vec4 aL; attribute vec4 aC; varying vec3 vP,vN; varying vec2 vU; varying vec4 vC; varying vec4 vL;
    void main(){ vec3 p=position*${SCL.toFixed(1)}+vec3(${LO.map(v => v.toFixed(1)).join()}); vP=p; vN=normal; vU=uv; vC=vec4(aC.rgb*aC.rgb,aC.a*1.275); vL=vec4(aL.xy,floor(aL.z*65535.+.5),aL.w); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
  const FRAG = k => `precision highp float; varying vec3 vP,vN; varying vec2 vU; varying vec4 vC; varying vec4 vL; uniform sampler2D uD,uD2,uN,uA; uniform float uTile; ${NOISE}${LIGHT}
    float shadeMe(vec3 p){ vec4 q=uPM*vec4(p,1.); vec3 c=q.xyz/q.w*.5+.5; if(any(lessThan(c.xy,vec2(.02)))||any(greaterThan(c.xy,vec2(.98)))||c.z<.30||c.z>.62) return 1.; float s=0.; for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) s+=texture2D(uPS,c.xy+vec2(i,j)*.007).a; return 1.-s/9.; }
    void main(){ vec3 N=normalize(vN),V=normalize(uCam-vP); float dist=length(uCam-vP);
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
        ${k.ground ? `vec3 m=(mq.x<.002||mq.x>.998||mq.y<.004||mq.y>.996)?vec3(1.,0.,.2):texture2D(uMask,mq).rgb; float e=(texture2D(uMask,mq+uG1.xz*uG0.zw*.09).r-m.r),e2=(texture2D(uMask,mq+uG1.yw*uG0.zw*.09).r-m.r); cov=smoothstep(.10,.42,m.r+(z-.5)*.55*(1.-m.r*.55))*smoothstep(.35,.6,N.y); float trod=m.g; vec3 bn=normalize(N+vec3(-e,0.,-e2)*1.1*(1.-m.r*.5));` : k.snow ? `cov=1.; float trod=0.; vec3 m=vec3(1.,0.,0.),bn=N;` : `cov=${k.nosnow ? '0.' : 'smoothstep(.42,.72,N.y+(z-.5)*.6)+smoothstep(.80,.97,z+.24*(vn(vU*vec2(3.,1.2))-.5))*.0'}; float trod=0.; vec3 m=vec3(1.,0.,0.),bn=N;`}
        if(cov>.003){ vec2 su=vP.xz+vP.y*.3; vec3 sd=texture2D(uSnD,su/1.9).rgb/.22; vec3 sn=texture2D(uSnN,su/1.9).rgb*2.-1.,ln=texture2D(uLump,su/2.7).rgb*2.-1.; vec2 q=sn.xy*.9+ln.xy*mix(1.15,.5,trod); vec3 Ts=abs(bn.y)>.98?vec3(1,0,0):normalize(cross(vec3(0,1,0),bn)),Bs=cross(bn,Ts); vec3 ns=normalize(bn+(Ts*q.x+Bs*q.y)*.62);
          vec3 sa=vec3(.80,.82,.86)*mix(1.,dot(sd,vec3(.33)),.45); sa*=1.-trod*(.12+.20*z); sa=mix(sa,vec3(.30,.30,.31),(1.-smoothstep(.25,.95,cov))*.65*m.b); 
          ${k.ground ? `float wet=1.-cov; alb*=mix(1.,.42,wet*m.b+.15); rough=mix(rough,mix(.42,.21,smoothstep(.3,.7,z)),m.b*wet); n=normalize(mix(n,N,.55*m.b));` : ''}
          alb=mix(alb,sa,cov); n=normalize(mix(n,ns,cov)); rough=mix(rough,.62,cov); }
        ${k.ground ? `else { alb*=mix(1.,.42,m.b+.15); rough=mix(rough,mix(.40,.20,smoothstep(.3,.7,z)),m.b); n=normalize(mix(n,N,.55*m.b)); }` : ''}
      }
      #endif
      ${k.noDirt ? '' : `{ float hor=abs(N.y); vec2 q=mix(vec2(vU.x*1.7,vU.y*.22),vP.xz*.55,step(.6,hor)); float s=vn(q*1.6+7.)*.6+vn(q*4.7)*.4; float big=vn(vP.xz*.21+vP.y*.17+3.); alb*=1.-vC.a*(.34*smoothstep(.42,.85,s)+.16*smoothstep(.5,.9,big)); alb*=1.+(big-.5)*.16; }`}
      #ifdef NIGHT
      ${k.blend && k.ground ? 'alpha*=1.-cov;' : ''}
      E*=1.-(1.-shadeMe(vP))*uPSk*min(1.,dw*1.25); float kd=clamp(max(dot(n,Ld),0.)/max(dot(N,Ld),.22),0.,2.4); vec3 dif=alb*E*mix(1.+.35*(n.y-N.y),kd,dw*.92)*ao;
      if(cov>.5){ float g=h21(floor(vP.xz*95.)+floor(vP.y*40.)); vec3 gn=normalize(n+(vec3(h21(floor(vP.zx*95.)),h21(floor(vP.xz*95.)+3.),h21(floor(vP.xz*95.)+9.))-.5)*1.5); add+=E*step(.93,g)*pow(max(dot(reflect(-V,gn),Ld),0.),26.)*2.4*smoothstep(9.,2.,dist); }
      float nv=max(dot(n,V),.05); vec3 R=reflect(-V,n); float fr=spec+(max(1.-rough,spec)-spec)*pow(1.-nv,5.); vec3 sp=envAt(R,rough)*fr*(1.-rough*.7)*ao*1.1;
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
    road: { ground: 1, shine: 1, tex: 'road', tile: 2.1, bump: '1.1', mix: '.25', code: `{ float w=vn(vP.xz*.35)*.6+vn(vP.xz*1.3)*.4; alb*=.86+.30*w; }` },
    buff: { ground: 1, shine: 1, tex: 'road', tile: 1.7, bump: '1.2', mix: '.2', code: `{ float w=vn(vP.xz*.5)*.6+vn(vP.xz*2.3)*.4; alb*=.82+.34*w; alpha=smoothstep(.16,.42,w+.25-vC.a*.12); }`, blend: 1, noDirt: 1 },
    pave: { ground: 1, shine: 1, tex: 'pave', tile: 2.9, bump: '.9', mix: '.35', code: `{ float w=vn(vP.xz*.6)*.55+vn(vP.xz*2.1)*.45; alb*=.80+.42*w; vec2 q=vP.xz*.17; float pt=step(.68,h21(floor(vec2(dot(q,vec2(.94,-.34)),dot(q,vec2(.34,.94))*2.)))); alb*=1.-.13*pt; }` },
    grass: { ground: 1, tex: 'grass', tile: 1.5, bump: '1.3', mix: '.5', code: `{ vec3 t2=texture2D(uD2,vU/2.6).rgb/.22; float w=smoothstep(.38,.75,vn(vP.xz*.55)*.6+vn(vP.xz*1.9)*.4); alb=mix(alb,vec3(.105,.112,.036)*t2,w*.5); alb*=.8+.45*vn(vP.xz*.12); }`, noDirt: 1 },
    kerb: { ground: 1, tex: 'dash', tile: .9, bump: '.8' }, rubble: { tex: 'rubble', tile: 1.18, bump: '1.1', mix: '.3' }, rubble2: { tex: 'rubble2', tile: 1.55, bump: '1.4', mix: '.4', code: 'alb=mix(alb,vec3(.055,.06,.03),smoothstep(.62,.9,vn(vP.xz*1.1+vP.y*2.))*.5);' }, brick: { tex: 'brick', tile: 1.5, bump: '1.', mix: '.3' },
    harl: { tex: 'harl', tile: 1.25, bump: '1.5', mix: '.35' }, dash: { tex: 'dash', tile: 1.15, bump: '1.5', mix: '.35' }, plain: { tex: 'plain', tile: 1.6, bump: '.8', rk: '.8' }, slate: { tex: 'slate', tile: 3.0, bump: '1.4', rk: '.9', mix: '.45' }, tile: { tex: 'slate', tile: 4.3, bump: '1.8', mix: '.4' }, felt: { tex: 'road', tile: 2 }, shut: { tex: 'shut', tile: 1.3, bump: '1.2', rk: '.8', mix: '.1' },
    cloth: { rough: '.95' }, trim: { rough: '.5' }, metal: { shine: 1, rough: '.45' },
    clad: { rough: '.7', code: `{ float y=fract(vU.y*7.); n=normalize(N+B*(y-.5)*-.35); alb*=.72+.28*smoothstep(0.,.14,y); ao=smoothstep(0.,.1,y)*.4+.6; }` },
    tact: { ground: 1, rough: '.8', code: `{ vec2 q=fract(vU*21.)-.5; float r=length(q); n=normalize(N+(T*q.x+B*q.y)*2.2*smoothstep(.2,.3,r)*smoothstep(.42,.34,r)); vec2 e=abs(fract(vU*3.5)-.5); alb*=.9+.1*step(max(e.x,e.y),.485); alb*=.85+.3*h21(floor(vU*3.5)); }` },
    iron: { ground: 1, rough: '.5', code: `{ vec2 q=abs(fract(vU*9.)-.5); float r=max(q.x,q.y); n=normalize(N+(T*(q.x-.25)+B*(q.y-.25))*.7); alb*=.7+.6*smoothstep(.3,.42,r); vec2 e=abs(vU-.5); alb*=step(max(e.x,e.y),.47)*.7+.3; }` },
    paint: { ground: 1, rough: '.62', tex: 'road', tile: 2.1, bump: '.8', mix: '.0', blend: 1, noDirt: 1, code: `{ float w=vn(vP.xz*9.)*.45+vn(vP.xz*31.)*.35+vn(vP.xz*1.7)*.2; float lum=dot(t,vec3(.33)); alb=vC.rgb*(.72+.28*lum)*(.82+.3*vn(vP.xz*2.6)); alpha=smoothstep(vC.a*.62,vC.a*.62+.22,w+(lum-1.)*.10+.10)*.95; }` },
    sign: { nosnow: 1, rough: '.45', noDirt: 1, code: 'alb=texture2D(uA,vU).rgb*.92;', postN: 'col+=texture2D(uA,vU).rgb*vC.rgb*vec3(1.35,1.24,1.02);' },
    snow: { snow: 1, noDirt: 1 }, print: { ground: 1, noDirt: 1, blend: 1, only: 2, postN: `{ vec2 q=vU*2.-1.; float s=min(length((q-vec2(.42,0.))/vec2(.56,.92)),length((q-vec2(-.62,0.))/vec2(.34,.74))); float a=smoothstep(1.02,.82,s); float tread=.8+.2*step(.5,fract(vU.x*7.)); col=vec3(.50,.52,.57)*E*mix(.55,.85,smoothstep(.4,1.,s))*tread+vec3(.9)*E*smoothstep(.93,1.0,s)*.12; alpha=a*(.55+.35*vC.r); }` },
    glass: { nosnow: 1, rough: '.5', noDirt: 1, code: 'alb=texture2D(uA,vU).rgb*.72; sun*=.35;', postN: `{ vec3 tx=texture2D(uA,vU).rgb; vec2 w=vec2(vn(vP.xy*1.9+vP.z*1.7),vn(vP.zy*1.7+9.))-.5; vec3 g=normalize(N+T*w.x*.018+B*w.y*.018),Rg=reflect(-V,g); float f=.07+.93*pow(1.-max(dot(g,V),0.),4.); col=mix(tx*E*.5+(tx*1.9+.10)*vC.rgb*1.75,envAt(Rg,.02),clamp(f,0.,.95)); float fz=smoothstep(.55,1.,length(fract(vU*vec2(7.,5.))-.5)*1.1+vn(vP.xy*9.+vP.z*7.)*.5-.25); col+=vec3(.5,.55,.62)*E*fz*.0; }`, post: `{ vec2 w=vec2(vn(vP.xy*1.9+vP.z*1.7),vn(vP.zy*1.7+9.))-.5; vec3 g=normalize(N+T*w.x*.018+B*w.y*.018),Rg=reflect(-V,g); float f=.09+.91*pow(1.-max(dot(g,V),0.),4.); vec3 e=envAt(Rg,.02); col=mix(col,e,clamp(f,0.,.95)); col+=${SUNC}*sun*pow(max(dot(Rg,uSun),0.),900.)*18.; }` },
    clear: { nosnow: 1, rough: '.3', noDirt: 1, blend: 1, post: '{ vec3 Rg=reflect(-V,N); float f=.10+.9*pow(1.-abs(dot(N,V)),4.); col=envAt(Rg,.05)*.9+vec3(.05); alpha=f*.75+.07; }' },
    glow: { nosnow: 1, noDirt: 1, post: 'col=vC.rgb*2.6;', postN: 'col=vC.rgb*mix(3.2,9.,step(.9,vC.r));' }
  };
  const LV = `attribute vec2 aL; attribute vec4 aI; varying vec3 vP,vN,vE; varying vec2 vU,vL; varying float vV; ${NOISE}${LIGHT}
    void main(){ vec3 p=position*aI.w+aI.xyz; float s=vn(p.xz*.13+uTime*.35)-.5; float k=clamp(position.y,0.,1.); p.x+=s*.16*k*k*SWAY; p.z+=(vn(p.zx*.17-uTime*.3)-.5)*.12*k*k*SWAY; p.y+=sin(uTime*2.1+p.x*2.3+p.z*1.9)*.012*SWAY; vP=p; vN=normal; vU=uv; vL=aL; vV=h21(aI.xz); vE=vec3(0.);
      #ifdef NIGHT
      vE=vec3(.060,.078,.118)*(.45+.55*aL.y)+vec3(.05,.07,.115)*aL.y; for(int i=0;i<NL;i++){ vec3 l=uLampP[i]-p; float d2=dot(l,l); if(d2>900.) continue; l*=inversesqrt(d2); vE+=uLampC*(uLampI*(lampPat(l.y)+.10)/(d2+2.))*(.62+.38*dot(l,normalize(normal)))*(.35+.65*aL.y); }
      #endif
      gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
  const LF = `precision highp float; varying vec3 vP,vN,vE; varying vec2 vU,vL; varying float vV; uniform sampler2D uD; ${NOISE}${LIGHT}
    void main(){ vec4 t=texture2D(uD,vU); vec2 sz=vec2(2048.,1024.); vec2 dx=dFdx(vU*sz),dy=dFdy(vU*sz); float mip=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy)))); 
      #ifdef NIGHT
      float a=uCut>.3?t.a*(1.+mip*.55):t.a*1.3; if(a<max(uCut,.14)) discard;
      #else
      float a=t.a*(1.+mip*.28); a=(a-.42)/max(fwidth(a),.001)+.5; if(a<uCut) discard;
      #endif
     
      
      #ifdef NIGHT
      gl_FragColor=vec4(hazed(t.rgb*vE*.9,vP-uCam),clamp(a,0.,1.)); return;
      #endif
      vec3 V=normalize(uCam-vP),N=normalize(vN); vec3 alb=t.rgb*TINT*(.82+.36*vV); float nl=dot(N,uSun); float w=clamp(nl*.62+.38,0.,1.); float tr=pow(max(dot(-V,uSun),0.),3.);
      vec3 col=alb*(vec3(.60,.72,.95)*vL.y*1.15+${SUNC}*vL.x*w*.62)+alb*vec3(1.2,1.2,.3)*${SUNC}*vL.x*(.07+.55*tr); col+=vec3(.9,.95,1.)*.035*vL.x*pow(max(dot(reflect(-V,N),uSun),0.),6.);
      gl_FragColor=vec4(hazed(col,vP-uCam),clamp(a,0.,1.)); }`;
  const WF = `precision highp float; varying vec3 vP,vN,vE; varying vec2 vU,vL; varying float vV; uniform sampler2D uD,uN; ${NOISE}${LIGHT}
    void main(){ vec3 N=normalize(vN); vec3 T=normalize(cross(vec3(0,1,.01),N)),B=cross(N,T); vec2 u=vU*vec2(2.,3.); vec3 t=texture2D(uD,u).rgb/.22*vec3(.105,.092,.068); vec3 nm=texture2D(uN,u).rgb; vec2 q=nm.rg*2.-1.; vec3 n=normalize(N+T*q.x*1.3+B*q.y*1.3); t=mix(t,vec3(.05,.06,.025),smoothstep(.5,.8,vn(vP.xz*3.+vP.y))*.4);
      #ifdef NIGHT
      float sc=smoothstep(.42,.62,max(N.y*1.25,dot(N,vec3(-.62,.10,.70))*.86)+(vn(vP.xz*8.+vP.y*3.)-.5)*.55); t=mix(t*.8,vec3(.80,.82,.86),sc); gl_FragColor=vec4(hazed(t*vE*(.85+.3*n.y),vP-uCam),1.); return;
      #endif
      gl_FragColor=vec4(hazed(t*(vec3(.60,.72,.95)*vL.y*1.1+${SUNC}*vL.x*max(dot(n,uSun),0.)),vP-uCam),1.); }`;
  const GV = `attribute vec4 aI; varying vec2 vU; varying vec3 vP; varying vec4 vX; varying float vV; ${NOISE}${LIGHT}
    void main(){ float r=h21(aI.xz)*6.283,d=length(aI.xyz-uCam),k=smoothstep(46.,30.,d); vec3 q=position; float c=cos(r),s=sin(r); q=vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c); float g=(vn(aI.xz*.4+uTime*.7)-.5)*.5; q.xz+=vec2(g,g*.6)*q.y*q.y; vec3 p=aI.xyz+q*aI.w*k; vP=p; vV=h21(aI.zx+3.); vU=vec2((uv.x+(vV>.5?2.:3.))*.25,uv.y*.5); vec2 e=gUV(aI.xz); vec3 a=texture2D(uGA,e).rgb; vX=vec4(a*a*uAM,texture2D(uGS,e).r);
      #ifdef NIGHT
      vX.w=0.; vP.y-=.10; if(e.x<.002||e.x>.998||e.y<.004||e.y>.996) vX.xyz=vec3(.13,.15,.19); gl_Position=projectionMatrix*viewMatrix*vec4(p-vec3(0.,.07,0.),1.); return;
      #endif
 vX.xyz*=.6+.4*uv.y; vX.w*=.5+.5*uv.y; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
  const GF = `precision highp float; varying vec2 vU; varying vec3 vP; varying vec4 vX; varying float vV; uniform sampler2D uD; ${LIGHT}
    void main(){ vec4 t=texture2D(uD,vU); float a=(t.a*1.15-.4)/max(fwidth(t.a),.001)+.5; if(a<uCut) discard; 
      #ifdef NIGHT
      gl_FragColor=vec4(hazed(t.rgb*vX.xyz*1.15,vP-uCam),clamp(a,0.,1.)); return;
      #endif
      vec3 alb=t.rgb*mix(vec3(1.10,1.18,.74),vec3(1.48,1.38,.92),vV*vV); vec3 V=normalize(uCam-vP); float tr=pow(max(dot(-V,uSun),0.),3.); gl_FragColor=vec4(hazed(alb*(vX.xyz*1.1+${SUNC}*vX.w*(.62+.7*tr)),vP-uCam),clamp(a,0.,1.)); }`;
  const mk = (vs, fs, u, o = {}) => { const m = new THREE.ShaderMaterial({ uniforms: { ...uni, ...u }, vertexShader: vs, fragmentShader: fs, ...o, defines: { ...(night ? { NIGHT: 1, NL: H.lamp.length } : {}), ...o.defines } }); own.push(m); return m; };
  const again = async (f, n = 4) => { for (let i = 1; ; i++) try { return await f(i); } catch (e) { if (i >= n) throw e; await new Promise(r => setTimeout(r, 350 * i * i)); } };   // one dropped file shouldn't lose the street
  const pic = (f, o = {}) => again(i => new Promise((ok, no) => new THREE.TextureLoader().load(REAL.base + f + (i > 1 ? '?' + i : ''), t => { t.wrapS = t.wrapT = o.clamp ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; t.colorSpace = o.srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (o.red) t.format = THREE.RedFormat; t.anisotropy = o.an ?? (Q.tier === 'high' ? 8 : 2); if (o.flat) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; } if (o.keep) o.keep(t.image); t.onUpdate = () => { t.image?.close?.(); }; ok(t); }, undefined, () => no(new Error('missing ' + f)))));

  function drop() {                                                 // hand back everything that belongs to one look only
    for (const m of own) m.dispose(); own.length = 0; RS?.traverse(o => o.geometry?.dispose()); for (const k of ['ls', 'la', 'gs', 'ga', 'sky', 'leaf', 'mask']) { T[k]?.dispose(); delete T[k]; } cube?.dispose(); ps?.rt.dispose(); RS = null; have = 0;
  }
  async function load(say) {
    let done = 0; const all = [], P = (p, w = 1) => { all.push(w); return p.then(r => { done += w; say(done / all.reduce((a, b) => a + b, 0)); return r; }); };
    const names = [...new Set(Object.entries(KIND).filter(([n, k]) => k.tex && !(k.only === 2 && !night)).map(([, k]) => k.tex))], get = (k, f, o) => T[k] ? null : P(pic(f, o)).then(t => T[k] = t), N = night ? 'n' : '';
    const bin = P(again(async i => { const r = await fetch(REAL.base + (night ? 'night.bin' : 'street.bin') + (i > 1 ? '?' + i : '')); if (!r.ok) throw new Error('missing street'); let b = await r.arrayBuffer(); const u = new Uint8Array(b); if (u[0] === 31 && u[1] === 139) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return b; }), 4);
    const small = (w, h, set) => im => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data; set((u, v, k) => d[(clamp(Math.floor((1 - v) * h), 0, h - 1) * w + clamp(Math.floor(u * w), 0, w - 1)) * 4 + k] / 255); }; let pE, pD;
    const flat = { clamp: 1, flat: 1, an: 1 }, jobs = [...names.flatMap(n => [get('t_' + n, `t_${n}.webp`, { srgb: 1 }), get('n_' + n, `n_${n}.jpg`)]), get('turf', 't_turf.webp', { srgb: 1 }), get('bark', 't_bark.webp', { srgb: 1 }), get('barkN', 'n_bark.jpg'), get('sheet', 'sheet.webp', { srgb: 1, clamp: 1 }), get('leaf', N + 'leaf.webp', { srgb: 1, clamp: 1, an: 4 }), get('sky', N + 'sky.webp', { flat: 1 }), get('la', N + 'la.webp', flat)];
    if (night) jobs.push(get('snow', 't_snow.webp', { srgb: 1 }), get('snowN', 'n_snow.jpg'), get('lump', 'n_lump.jpg'), get('ls', 'nld.webp', flat), get('mask', 'nmask.webp', { ...flat, an: 4 }), get('ga', 'nga.webp', { ...flat, an: 4, keep: small(1024, 160, f => pE = f) }), get('gs', 'ngd.webp', { ...flat, keep: small(1024, 160, f => pD = f) }));
    else jobs.push(get('ls', 'ls.webp', { ...flat, red: 1 }), get('ga', 'ga.webp', flat), get('gs', 'gs.webp', { ...flat, red: 1, an: 4, keep: small(1024, 160, f => pE = f) }));
    const [B] = await Promise.all([bin, ...jobs]); lightAt = (u, v) => { const o = u < 0 || u > 1 || v < 0 || v > 1; if (!night) return o ? 1 : pE(u, v, 0); if (o) return null; const e = [0, 1, 2].map(k => pE(u, v, k) ** 2 * H.am), d = [0, 1, 2].map(k => pD(u, v, k) * 2 - 1); return { e, d, w: Math.min(1, Math.hypot(...d)) }; };
    const hl = new Uint32Array(B, 0, 1)[0]; H = JSON.parse(new TextDecoder().decode(new Uint8Array(B, 4, hl))); const at = 4 + hl, arr = (K, q) => new K(B, at + q[0], q[1]);
    cube = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
    ps = { rt: new THREE.WebGLRenderTarget(192, 192), cam: new THREE.OrthographicCamera(-1.5, 1.5, 1.5, -1.5, .1, 24), mat: new THREE.MeshBasicMaterial({ color: '#fff' }), scene: new THREE.Scene() }; ps.scene.overrideMaterial = ps.mat;
    const sun = new THREE.Vector3(...H.sun); uni = { uLS: { value: T.ls }, uLA: { value: T.la }, uGS: { value: T.gs }, uGA: { value: T.ga }, uSky: { value: T.sky }, uA: { value: T.sheet }, uD2: { value: T.turf }, uPS: { value: ps.rt.texture }, uPM: { value: new THREE.Matrix4() }, uEnv: { value: cube.texture }, uG0: { value: new THREE.Vector4(...H.g.slice(0, 4)) }, uG1: { value: new THREE.Vector4(...H.g.slice(4)) }, uSun: { value: sun }, uAM: { value: H.am }, uEnvK: { value: 0 }, uCut: { value: .05 }, uTime: U.uTime, uCam: { value: new THREE.Vector3() }, uMask: { value: T.mask }, uSnD: { value: T.snow }, uSnN: { value: T.snowN }, uLump: { value: T.lump }, uLampP: { value: (H.lamp || []).map(v => new THREE.Vector3(...v)) }, uNear: { value: [0, 1, 2, 3].map(() => new THREE.Vector3(0, -99, 0)) }, uLampC: { value: new THREE.Vector3(...(H.lampC || [1, 1, 1])) }, uLampI: { value: H.lampI || 0 }, uPSk: { value: 0 } };
    RS = new THREE.Scene(); RS.matrixAutoUpdate = false; const add = (g, m, o = 0) => { const q = new THREE.Mesh(g, m); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 9999); q.frustumCulled = false; q.matrixAutoUpdate = false; q.renderOrder = o; RS.add(q); return q; };
    { const m = REAL.shadowDir = sun.clone(); m.y = Math.max(m.y, .4); m.normalize(); }
    const free = g => { for (const a of [...Object.values(g.attributes), g.index]) a?.onUpload(function () { this.array = null; }); return g; };
    for (const [n, m] of Object.entries(H.mesh)) {
      const k = KIND[n]; if (!k) { console.warn('no look for', n); continue; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(arr(Uint16Array, m.p), 4, true)); g.setAttribute('normal', new THREE.BufferAttribute(arr(Int8Array, m.nr), 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(arr(Float32Array, m.uv), 2)); g.setAttribute('aC', new THREE.BufferAttribute(arr(Uint8Array, m.c), 4, true)); g.setAttribute('aL', new THREE.BufferAttribute(arr(Uint16Array, m.l), 4, true)); g.setIndex(new THREE.BufferAttribute(arr(m.w ? Uint32Array : Uint16Array, m.i), 1));
      add(free(g), mk(VERT, FRAG(k), { uD: { value: T['t_' + k.tex] || null }, uN: { value: T['n_' + k.tex] || null }, uTile: { value: k.tile || 1 } }, k.blend ? { transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, side: n === 'clear' ? THREE.DoubleSide : THREE.FrontSide } : {}), k.blend ? (n === 'clear' ? 6 : n === 'buff' ? 1 : n === 'print' ? 4 : 2) : 0);
    }
    const inst = (m, list) => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(arr(Float32Array, m.p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(arr(Int8Array, m.nr), 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(arr(Float32Array, m.uv), 2)); g.setAttribute('aL', new THREE.BufferAttribute(arr(Uint8Array, m.l), 2, true)); g.setIndex(new THREE.BufferAttribute(arr(Uint16Array, m.i), 1)); g.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array(list), 4)); g.instanceCount = list.length / 4; return g; };
    H.tree.forEach((t, i) => {                                      // trees well back from the road carry half the leaves
      const bush = i > 3, tint = ['vec3(.70,.66,.62)', 'vec3(.72,.70,.66)', 'vec3(.80,.72,.62)', 'vec3(.80,.72,.66)', 'vec3(.68,.68,.62)', 'vec3(.66,.64,.60)'][i], dfn = { defines: { SWAY: bush ? '.4' : '1.', TINT: tint } }, mL = mk(LV, LF, { uD: { value: T.leaf } }, { side: THREE.DoubleSide, alphaToCoverage: true, ...dfn }), mW = mk(LV, WF, { uD: { value: T.bark }, uN: { value: T.barkN } }, dfn);
      for (const far of bush ? [0] : [0, 1]) {
        const l = t.at.filter(q => bush || q[5] === far).flatMap(q => q.slice(0, 4)); if (i === 4) for (const b of H.ball) l.push(b[0], b[1] - b[3] * .25, b[2], b[3]); if (!l.length) continue;
        const g = inst(t, l); { const k = bush ? 1 : (far ? .45 : 1) * (night ? .5 : 1); if (k < 1) g.setDrawRange(0, Math.floor(t.i[1] * k / 6) * 6); } add(g, mL, 3); if (t.wood) { const w = inst(t.wood, l); if (far) w.setDrawRange(0, Math.floor(t.wood.i[1] * .4 / 3) * 3); add(w, mW); }
      }
    });
    { const g = new THREE.InstancedBufferGeometry(), p = [], u = [], ix = []; for (let i = 0; i < 2; i++) { const a = i * 1.57, c = Math.cos(a) * .75, s = Math.sin(a) * .75, o = i * 4; p.push(-c, 0, -s, c, 0, s, c, 1, s, -c, 1, -s); u.push(.01, .01, .99, .01, .99, .99, .01, .99); ix.push(o, o + 1, o + 2, o, o + 2, o + 3); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(ix); g.setAttribute('aI', new THREE.InstancedBufferAttribute(arr(Float32Array, H.grass), 4)); g.instanceCount = night ? Math.floor(H.grassN * .36) : H.grassN; REAL.grass = add(g, mk(GV, GF, { uD: { value: T.leaf } }, { side: THREE.DoubleSide, alphaToCoverage: true }), 3); }
    const dome = add(new THREE.SphereGeometry(900, 48, 24), mk(`varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.); }`, `precision highp float; varying vec3 vD; ${LIGHT} void main(){ vec3 d=normalize(vD); vec3 c=d.y>0.?skyAt(d):vec3(.62,.72,.86);
      #ifdef NIGHT
      c=mix(vec3(.052,.064,.094),d.y>0.?c:c*0.,smoothstep(-.02,.16,d.y)); float md=dot(d,uSun); c+=vec3(1.,.97,.9)*smoothstep(.99962,.99978,md)*2.6; c+=vec3(.45,.52,.66)*.10*exp(-(1.-md)*260.);
      #else
      c=mix(vec3(.66,.76,.9),c,smoothstep(-.02,.13,d.y));
      #endif
      gl_FragColor=vec4(c,1.); }`, {}, { side: THREE.BackSide, depthWrite: false }), -10); dome.name = 'sky';
    {                                                                 // the Kilpatrick Hills and the far side of the Clyde, in the haze
      const n = 160, p = [], c = [], ix = []; for (let i = 0; i <= n; i++) { const a = i / n * TAU, north = Math.max(0, -Math.cos(a)), h = 9 + 9 * noise(i * .31, 4) + 5 * noise(i * .9, 9) + (north ** 1.5) * (52 + 26 * noise(i * .17, 2)); for (const [r, y] of [[330, -12], [420, h * .55], [560, h * 1.05]]) p.push(Math.sin(a) * r, y, Math.cos(a) * r); if (i < n) { const o = i * 3; ix.push(o, o + 1, o + 3, o + 1, o + 4, o + 3, o + 1, o + 2, o + 4, o + 2, o + 5, o + 4); } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); add(g, mk(`varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, `precision highp float; varying vec3 vP; ${NOISE}${LIGHT} void main(){ float w=smoothstep(.45,.6,vn(vP.xz*.035)*.6+vn(vP.xz*.11)*.4); vec3 c=mix(vec3(.16,.22,.085),vec3(.05,.085,.035),w)*(.75+.5*vn(vP.xz*.4)); c=mix(c,vec3(.17,.15,.10),smoothstep(26.,60.,vP.y));
      #ifdef NIGHT
      c=mix(vec3(.105,.125,.17),vec3(.030,.038,.055),w*.85)*(.8+.4*vn(vP.xz*.3)); vec2 hc=floor(vP.xz*.16); float wl=step(.93,h21(hc))*step(vP.y,34.)*step(1.,vP.y); vec2 hf=fract(vP.xz*.16)-.5; c+=vec3(1.,.68,.34)*wl*smoothstep(.09,.02,length(hf))*1.6; vec3 hv=vP-uCam; gl_FragColor=vec4(mix(c,vec3(.050,.062,.092),.55*(1.-smoothstep(10.,70.,vP.y))),1.); return;
      #endif
      gl_FragColor=vec4(hazed(c*2.1,(vP-uCam)*1.5),1.); }`, {}, { side: THREE.DoubleSide }), -5);
    }
    if (night) {
      const g = new THREE.InstancedBufferGeometry(), L = H.lamp.flatMap(v => [...v, 1]), add2 = (q, m) => add(q, m, 7), sprite = (z, c) => `attribute vec4 aI; varying vec2 vQ; varying float vF; void main(){ vQ=position.xy; vec4 v=viewMatrix*vec4(aI.xyz,1.); vF=smoothstep(130.,30.,-v.z); v.xy+=position.xy*${z}; v.z+=.25; gl_Position=projectionMatrix*v; }`;
      g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array(L), 4)); g.instanceCount = H.lamp.length; const glow = { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending };
      add2(g, mk(sprite('3.4'), `precision highp float; varying vec2 vQ; varying float vF; void main(){ float r=length(vQ); if(r>1.) discard; float a=exp(-r*5.2)*.34+exp(-r*17.)*1.1; a*=smoothstep(1.,.55,r); gl_FragColor=vec4(vec3(1.,.76,.46)*a*(.35+.65*vF),1.); }`, {}, glow));
      const n = Q.tier === 'high' ? 4200 : 2200, p = new Float32Array(n * 3), k = new Float32Array(n * 2); for (let i = 0; i < n; i++) { p.set([Math.random(), Math.random(), Math.random()], i * 3); k.set([Math.random(), Math.random()], i * 2); } const f = new THREE.BufferGeometry(); f.setAttribute('position', new THREE.BufferAttribute(p, 3)); f.setAttribute('aK', new THREE.BufferAttribute(k, 2));
      const m = mk(`attribute vec2 aK; varying vec3 vC; varying float vA; uniform float uPx; ${NOISE}${LIGHT} void main(){ vec3 B=vec3(26.,13.,26.),o=uCam-B*.5; float sp=.62+aK.x*.5; vec3 q=position*B+vec3(uTime*.42*(1.+aK.y*.4)+sin(uTime*(.7+aK.x)+aK.y*40.)*.22,-uTime*sp*1.25,-uTime*.40+cos(uTime*(.6+aK.y)+aK.x*30.)*.22); vec3 w=o+mod(q-o,B); vec4 v=viewMatrix*vec4(w,1.); gl_Position=projectionMatrix*v; float d=-v.z; float s=uPx*(.016+.018*aK.y)/max(d,.4); gl_PointSize=clamp(s,1.6,22.); vA=min(1.,s/1.6)*smoothstep(13.,9.,length(w-uCam))*smoothstep(.45,1.1,d); vC=vec3(.075,.092,.13); for(int i=0;i<4;i++){ vec3 l=uNear[i]-w; float d2=dot(l,l); vC+=uLampC*(uLampI*(lampPat(l.y*inversesqrt(d2))+.25)/(d2+1.5))*.42; } vC=min(vC,vec3(1.6)); }`,
        `precision highp float; varying vec3 vC; varying float vA; void main(){ float r=length(gl_PointCoord-.5)*2.; if(r>1.) discard; gl_FragColor=vec4(vC,smoothstep(1.,.25,r)*vA*.85); }`, { uPx }, { transparent: true, depthWrite: false });
      const pts = new THREE.Points(f, m); pts.frustumCulled = false; pts.matrixAutoUpdate = false; pts.renderOrder = 8; RS.add(pts); REAL.flakes = pts;
    }
    RS.add(new THREE.HemisphereLight('#c9dcff', '#8d8674', 2.1)); const L = new THREE.DirectionalLight('#fff0d8', 3.1); L.position.copy(sun).multiplyScalar(50); RS.add(L); REAL.lamp = L; REAL.hemi = RS.children[RS.children.length - 2];
    finR ??= fmat({ t: { value: null }, b: { value: null }, uTime: U.uTime, uN: { value: 0 } }, `varying vec2 v; uniform sampler2D t,b; uniform float uTime,uN; float h(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}
      vec3 aces(vec3 x){ mat3 a=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),c=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602); x=a*x; x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.4329510)+.238081); return clamp(c*x,0.,1.); }
      void main(){ vec3 c=texture2D(t,v).rgb+texture2D(b,v).rgb*mix(.045,.17,uN); vec2 q=v-.5; c*=1.-dot(q,q)*mix(.35,.55,uN); c=aces(c*mix(1.12,1.32,uN)); float g=dot(c,vec3(.3,.59,.11)); c=mix(vec3(g),c,mix(1.04,.98,uN)); c=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)); c+=(h(gl_FragCoord.xy+fract(uTime))-.5)/110.; gl_FragColor=vec4(c,1.); }`);
    // the line of the road, for the limits, and the things you can't walk through
    let s = H.csx[0]; REAL.cl = H.cl.map((p, i) => { if (i) s += Math.hypot(p[0] - H.cl[i - 1][0], p[1] - H.cl[i - 1][1]); return [p[0], p[1], s]; });
    REAL.box = H.box.map(([p, h]) => { const [a, b] = p, c = p[2] || b, l = Math.hypot(b[0] - a[0], b[1] - a[1]) || .01, w = p[2] ? Math.hypot(c[0] - b[0], c[1] - b[1]) : .1, e = p[2] ? [(p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2] : [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return { x: e[0], z: e[1], ux: (b[0] - a[0]) / l, uz: (b[1] - a[1]) / l, hw: l / 2, hd: w / 2, h }; });
    const [hw, hh, q] = H.hm; REAL.hm = arr(Uint16Array, q).slice(); REAL.hw = hw; REAL.hh = hh; H.mesh = H.tree = H.grass = H.box = null;
  }
  const guv = (x, z) => { const g = H.g; return [(x * g[4] + z * g[5] - g[0]) * g[2], (x * g[6] + z * g[7] - g[1]) * g[3]]; };
  const ground = (x, z) => { const [u, v] = guv(x, z), a = clamp(u * REAL.hw - .5, 0, REAL.hw - 1.01), b = clamp(v * REAL.hh - .5, 0, REAL.hh - 1.01), i = a | 0, j = b | 0, f = a - i, k = b - j, m = REAL.hm, w = REAL.hw, o = j * w + i; return (lerp(lerp(m[o], m[o + 1], f), lerp(m[o + w], m[o + w + 1], f), k) - 2000) / 200; };
  const onRoad = (x, z) => { let b = [1e9]; const c = REAL.cl; for (let i = 1; i < c.length; i++) { const p = c[i - 1], q = c[i], dx = q[0] - p[0], dz = q[1] - p[1], n = dx * dx + dz * dz, t = clamp(((x - p[0]) * dx + (z - p[1]) * dz) / n), ex = p[0] + dx * t, ez = p[1] + dz * t, d = Math.hypot(x - ex, z - ez); if (d < b[0]) { const l = Math.sqrt(n); b = [d, p[2] + l * t, d * Math.sign(dz * (x - ex) - dx * (z - ez)), ex, ez, dx / l, dz / l]; } } return b; };
  const place = (s, t) => { const c = REAL.cl; let i = 1; while (i < c.length - 1 && c[i][2] < s) i++; const p = c[i - 1], q = c[i], l = q[2] - p[2], k = (s - p[2]) / l, dx = (q[0] - p[0]) / l, dz = (q[1] - p[1]) / l; return [p[0] + (q[0] - p[0]) * k + dz * t, p[1] + (q[1] - p[1]) * k - dx * t]; };
  const sFor = x => { const c = REAL.cl; for (let i = 1; i < c.length; i++) if (c[i][0] >= x) return lerp(c[i - 1][2], c[i][2], (x - c[i - 1][0]) / (c[i][0] - c[i - 1][0])); return c.at(-1)[2]; };
  function push(o, r) { for (let k = 0; k < 2; k++) for (const c of REAL.box) { const dx = o.x - c.x, dz = o.z - c.z; if (Math.abs(dx) + Math.abs(dz) > c.hw + c.hd + 2) continue; const a = dx * c.ux + dz * c.uz, b = -dx * c.uz + dz * c.ux, ox = c.hw + r - Math.abs(a), oz = c.hd + r - Math.abs(b); if (ox <= 0 || oz <= 0) continue; let na = a, nb = b; const ia = Math.abs(a) < c.hw, ib = Math.abs(b) < c.hd; if (!ia && !ib) { const ea = Math.abs(a) - c.hw, eb = Math.abs(b) - c.hd, d = Math.hypot(ea, eb); if (d >= r) continue; na = Math.sign(a) * (c.hw + ea * r / (d || 1e-4)); nb = Math.sign(b) * (c.hd + eb * r / (d || 1e-4)); } else if (ox < oz) na = (Math.sign(a) || 1) * (c.hw + r); else nb = (Math.sign(b) || 1) * (c.hd + r); o.x = c.x + na * c.ux - nb * c.uz; o.z = c.z + na * c.uz + nb * c.ux; } }
  const SPOTS = [[-78, 'The Village Tavern'], [-54, 'The tenement on Dumbarton Road'], [-26, 'The shops'], [-19, 'The Spar'], [-9, 'The Duntiglennan'], [9, 'Chapel Road corner'], [35, 'The grass bank'], [70, 'Duntocher Pharmacy'], [89, 'The Glenhead Tavern']]; let spot = null, wx = 0, end = 0;
  REAL.step = dt => {
    let ix = stick.x, iy = stick.y; if (keys.has('KeyD') || keys.has('ArrowRight')) ix += 1; if (keys.has('KeyA') || keys.has('ArrowLeft')) ix -= 1; if (keys.has('KeyS') || keys.has('ArrowDown')) iy += 1; if (keys.has('KeyW') || keys.has('ArrowUp')) iy -= 1; let m = Math.hypot(ix, iy); if (m > 1) { ix /= m; iy /= m; m = 1; } if (sheet || busy) ix = iy = m = 0;
    const run = S.run || keys.has('ShiftLeft') || keys.has('ShiftRight'), sp = m < .12 ? 0 : (run ? 7.4 : 3.1) * Math.max(.4, m), a = cam.yaw; let vx = 0, vz = 0; if (sp) { vx = (-Math.sin(a) * -iy + Math.cos(a) * ix) / (m || 1) * sp; vz = (-Math.cos(a) * -iy - Math.sin(a) * ix) / (m || 1) * sp; pl.yaw += angDiff(pl.yaw, Math.atan2(vx, vz)) * (1 - Math.exp(-13 * dt)); }
    const k = 1 - Math.exp(-(pl.ground ? 11 : 3) * dt); pl.vx = lerp(pl.vx, vx, k); pl.vz = lerp(pl.vz, vz, k); pl.x += pl.vx * dt; pl.z += pl.vz * dt; push(pl, .28);
    const o = onRoad(pl.x, pl.z), [s0, s1, t0, t1] = H.lim, s = clamp(o[1], s0, s1), t = clamp(o[2], t0, t1); end -= dt; if (s !== o[1] || t !== o[2]) { [pl.x, pl.z] = place(s, t); if (s !== o[1] && end <= 0) { end = 7; toast(o[1] > s1 ? 'That’s as far as the photo-real street goes, past the Glenhead Tavern.' : 'That’s as far as the photo-real street goes, past the Village Tavern.', 3.5); } }
    const gy = ground(pl.x, pl.z); if (wantJump > 0 && pl.ground) { pl.vy = 5.2; pl.ground = false; wantJump = 0; thud(600, .08, .12); } wantJump -= dt; if (pl.ground) pl.y = lerp(pl.y, gy, 1 - Math.exp(-20 * dt)); else { pl.vy -= 16 * dt; pl.y += pl.vy * dt; if (pl.y <= gy && pl.vy < 0) { pl.y = gy; pl.ground = true; pl.vy = 0; thud(900, .1, .22); } }
    const v = Math.hypot(pl.vx, pl.vz); if (pl.ground && v > .6) { stepT += v * dt; if (stepT > (v > 5 ? 1.35 : .82)) { stepT = 0; if (night) { thud(2100, .055, .13); setTimeout(() => thud(1500, .05, .09), 45); } else thud(520, .035, .10, 2); } }
    pose(me, dt, v * 1.35, { air: !pl.ground && pl.vy !== 0, throwing: 0, nod: 0 }); me.grp.position.set(pl.x, pl.y + .015, pl.z); me.grp.rotation.set(0, pl.yaw, 0);
    if (night) {                                                    // lit by whichever lamp or window is strongest where they stand
      const q = lightAt(...guv(pl.x, pl.z)), l = q || { e: [.16, .18, .22], d: [0, .4, 0], w: .4 }, k = 1 - Math.exp(-7 * dt), m = REAL.me ??= { e: [...l.e], d: [...l.d], w: l.w }; for (let i = 0; i < 3; i++) { m.e[i] = lerp(m.e[i], l.e[i], k); m.d[i] = lerp(m.d[i], l.d[i], k); } m.w = lerp(m.w, l.w, k);
      REAL.lamp.color.setRGB(...m.e); REAL.lamp.intensity = 3.0 * m.w; REAL.lamp.position.set(...m.d).normalize().multiplyScalar(50); REAL.hemi.color.setRGB(...m.e.map((v, i) => v * (1 - m.w * .55) + [.030, .042, .07][i])); REAL.hemi.groundColor.copy(REAL.hemi.color).multiplyScalar(.75); REAL.hemi.intensity = 2.6;
      REAL.shadowDir.set(m.d[0], Math.max(m.d[1], .34 * m.w), m.d[2]).normalize(); uni.uPSk.value = .8;
    } else { const lit = lightAt(...guv(pl.x + uni.uSun.value.x * .5, pl.z + uni.uSun.value.z * .5)); REAL.lit = lerp(REAL.lit ?? 1, lit, 1 - Math.exp(-9 * dt)); REAL.lamp.intensity = 3.3 * REAL.lit; REAL.hemi.intensity = 1.5 + .7 * REAL.lit; }
    if (Math.abs(o[1] - wx) > .5) { wx = o[1]; let b = 13, n = null; for (const q of SPOTS) { const d = Math.abs(sFor(q[0]) - o[1]); if (d < b) { b = d; n = q; } } if (n && n !== spot && b < 7) { spot = n; banner(n[1], 'Dumbarton Road, Duntocher', 2.6); } }
    // the camera: same angles as the rest of the game, a little closer
    const want = clamp(cam.dist * .72, 2.2, 7.5), hy = pl.y + 1.12, cp = Math.cos(cam.pitch), sy = Math.sin(cam.pitch), dx = Math.sin(cam.yaw) * cp, dz = Math.cos(cam.yaw) * cp; let d = want;
    for (let q = .5; q < want; q += .2) { const x = pl.x + dx * q, z = pl.z + dz * q, y = hy + sy * q; if (y < ground(x, z) + .16) { d = q - .2; break; } let hit = false; for (const c of REAL.box) { if (c.h < 2) continue; const ex = x - c.x, ez = z - c.z; if (Math.abs(ex * c.ux + ez * c.uz) < c.hw + .16 && Math.abs(-ex * c.uz + ez * c.ux) < c.hd + .16) { hit = true; break; } } if (hit) { d = q - .25; break; } }
    d = Math.max(.7, d); cam.d = d < cam.d ? lerp(cam.d, d, 1 - Math.exp(-18 * dt)) : lerp(cam.d, d, 1 - Math.exp(-3.5 * dt)); camera.position.set(pl.x + dx * cam.d, Math.max(hy + sy * cam.d + .06, ground(pl.x + dx * cam.d, pl.z + dz * cam.d) + .14), pl.z + dz * cam.d); me.grp.visible = cam.d > .95; camera.lookAt(pl.x - dx * 2, hy - sy * 2 + .1, pl.z - dz * 2);
  };
  REAL.draw = () => {
    renderer.info.reset(); uni.uCut.value = rtS.samples ? .05 : .5; uni.uCam.value.copy(camera.position); const old = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false;
    { const c = ps.cam, s = night ? REAL.shadowDir : uni.uSun.value; c.position.set(pl.x + s.x * 8, pl.y + .6 + s.y * 8, pl.z + s.z * 8); c.lookAt(pl.x, pl.y + .6, pl.z); c.updateMatrixWorld(); uni.uPM.value.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse); const vis = me.grp.visible; me.grp.visible = true; ps.scene.add(me.grp); renderer.setRenderTarget(ps.rt); renderer.setClearColor('#000', 0); renderer.clear(); renderer.render(ps.scene, c); RS.add(me.grp); me.grp.visible = vis; renderer.setClearColor(night ? '#0b1120' : '#9fb6d6', 1); }
    if (night) { const L = uni.uLampP.value, e = camera.position, d = v3.set(-Math.sin(cam.yaw), 0, -Math.cos(cam.yaw)), o = [...L].sort((a, b) => (a.distanceTo(e) - (a.x - e.x) * d.x * .35 - (a.z - e.z) * d.z * .35) - (b.distanceTo(e) - (b.x - e.x) * d.x * .35 - (b.z - e.z) * d.z * .35)); for (let i = 0; i < 4; i++) uni.uNear.value[i].copy(o[i]); } finR.uniforms.uN.value = +night;
    renderer.setRenderTarget(rtS); renderer.clear(); renderer.render(RS, camera); let src = rtS; renderer.autoClear = false;
    rtB.forEach((r, i) => { mDown.uniforms.t.value = src.texture; mDown.uniforms.p.value.set(.5 / r.width, .5 / r.height); mDown.uniforms.k.value = i === 0 ? 1 : 0; pass(mDown, r); src = r; }); for (let i = rtB.length - 1; i > 0; i--) { mUp.uniforms.t.value = rtB[i].texture; mUp.uniforms.p.value.set(1 / rtB[i].width, 1 / rtB[i].height); pass(mUp, rtB[i - 1]); }
    finR.uniforms.t.value = rtS.texture; finR.uniforms.b.value = rtB[0].texture; pass(finR, null); renderer.autoClear = true; renderer.shadowMap.enabled = old;
  };
  const NOLAMP = (() => { const t = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); t.needsUpdate = true; return t; })();
  function look(on, part) {                                              // the player borrows the village's paint, so swap dusk for day
    if (on) { saved = { mid: U.uMid.value.clone(), low: U.uLow.value.clone(), lm: U.uLM.value, fog: U.uFogK.value, ins: U.uInside.value }; U.uMid.value.set(night ? '#1c2536' : '#7f93ad'); U.uLow.value.set(night ? '#2a3346' : '#8d99a8'); U.uLM.value = NOLAMP; U.uFogK.value = 0; U.uInside.value = 1; me.grp.scale.setScalar(.8); RS.add(me.grp); }
    else { U.uMid.value.copy(saved.mid); U.uLow.value.copy(saved.low); me.grp.scale.setScalar(1); scene.add(me.grp); renderer.setClearColor('#1a0f1c', 1); outside(); }
    document.body.classList.toggle('real', on);
  }
  const ready2 = async (mode, say) => { if (have === mode) return; drop(); night = mode === 2; await load(say); const cc = new THREE.CubeCamera(.2, 900, cube), [x, z] = place(sFor(-24), 1); cc.position.set(x, 2.4, z); uni.uCam.value.copy(cc.position); RS.updateMatrixWorld(true); const a = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; if (REAL.flakes) REAL.flakes.visible = false; cc.update(renderer, RS); if (REAL.flakes) REAL.flakes.visible = true; renderer.shadowMap.enabled = a; renderer.setRenderTarget(null); uni.uEnvK.value = 1; have = mode; };
  REAL.set = async (want, say = () => { }) => {
    if (REAL.busy || want === REAL.mode) return; REAL.busy = true; const was = REAL.mode;
    try {
      if (want) {
        if (was) { me.grp.removeFromParent(); REAL.on = false; scene.add(me.grp); }
        try { await ready2(want, say); } catch (e) { have = 0; if (was) { look(false, true); REAL.mode = 0; restore(); } throw e; }
        await new Promise(ok => fadeTo(() => { quiet(); dismount(); if (pl.room) outside(); if (!was) { REAL.back = [pl.x, pl.z, pl.yaw, cam.yaw]; const [x, z] = place(sFor(-12), 4.6); Object.assign(pl, { x, z, yaw: -1.9 }); cam.yaw = 1.25; cam.pitch = .1; cam.d = 3; } Object.assign(pl, { vx: 0, vz: 0, vy: 0, ground: true }); pl.y = ground(pl.x, pl.z); if (was) look(false, true); look(true); REAL.on = true; REAL.mode = want; REAL.me = null; spot = null; S.real = want + 1; save(); banner('Dumbarton Road', want === 2 ? 'Christmas Eve, from the Village Tavern to the Glenhead Tavern.' : 'By day, from the Village Tavern to the Glenhead Tavern.', 5); ok(); }));
      } else await new Promise(ok => fadeTo(() => { look(false); REAL.on = false; REAL.mode = 0; restore(); S.real = 0; save(); ok(); }));
    } finally { REAL.busy = false; }
  };
  const restore = () => { const b = REAL.back; Object.assign(pl, { x: b[0], z: b[1], yaw: b[2], vx: 0, vz: 0, vy: 0, ground: true }); cam.yaw = b[3]; pl.y = groundAt(pl.x, pl.z, 99); lod(pl.x, pl.z); };
  REAL.debug = () => ({ push, RS, uni, H, place, sFor, ground, onRoad });
}
