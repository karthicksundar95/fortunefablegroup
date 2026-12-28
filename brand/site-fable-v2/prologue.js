/* The prologue: the logo as a monument at first light. Every surface is traced
   analytically in one fragment shader (twelve edges, six blocks), so there is no
   model, texture or library to download. Scroll moves the story. */
(() => {
  const root = document.querySelector("[data-prologue]");
  const canvas = root?.querySelector("canvas");
  if (!root || !canvas) return;
  const params = new URLSearchParams(location.search);
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const gl = canvas.getContext("webgl", { antialias: false, alpha: false, powerPreference: "high-performance" });
  if (!gl || calm.matches) return;

  const FRAG = `
precision highp float;
uniform sampler2D uPeople; uniform vec2 uRes; uniform float uTime, uApart, uFov, uLeft, uRight, uFlood, uSeed, uDay, uStep;
uniform vec3 uCam, uLook, uSun, uWalk;
const float S = 0.02;
const float DEPTH = 0.62;
const vec3 INK = vec3(.0052,.0052,.0045);
const vec3 IVORY = vec3(.905,.888,.838);

float hash(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*noise(p); p=p*2.03+17.1; a*=.5; } return s; }

/* x0,y0,x1,y1 in logo units -> block */
void block(vec3 ro, vec3 inv, vec4 r, float dx, float id, inout float t, inout vec3 n, inout float who){
  vec3 lo = vec3((r.x-125.)*S+dx, (199.-r.w)*S, -DEPTH);
  vec3 hi = vec3((r.z-125.)*S+dx, (199.-r.y)*S,  DEPTH);
  vec3 a=(lo-ro)*inv, b=(hi-ro)*inv, mn=min(a,b), mx=max(a,b);
  float tn=max(max(mn.x,mn.y),mn.z), tf=min(min(mx.x,mx.y),mx.z);
  if(tn<tf && tn>.0005 && tn<t){ t=tn; who=id; n=-sign(1./inv)*step(mn.yzx,mn.xyz)*step(mn.zxy,mn.xyz);
    if(abs(n.z)>.5) n=vec3(0.,0.,n.z); }
}
float trace(vec3 ro, vec3 rd, out vec3 n, out float who){
  vec3 inv=1./(rd+vec3(1e-6)); float t=1e5; n=vec3(0.); who=0.;
  float d=uApart;
  block(ro,inv,vec4(0.,0.,50.,199.),-d,1.,t,n,who);
  block(ro,inv,vec4(49.9,0.,191.,43.),-d,1.,t,n,who);
  block(ro,inv,vec4(49.9,104.,191.,147.),-d,1.,t,n,who);
  block(ro,inv,vec4(200.,0.,250.,199.),d,2.,t,n,who);
  block(ro,inv,vec4(59.,156.,200.1,199.),d,2.,t,n,who);
  block(ro,inv,vec4(59.,52.,200.1,95.),d,2.,t,n,who);
  return t;
}
float hitB(vec3 ro, vec3 inv, vec4 r, float dx){
  vec3 a=(vec3((r.x-125.)*S+dx,(199.-r.w)*S,-DEPTH)-ro)*inv, b=(vec3((r.z-125.)*S+dx,(199.-r.y)*S,DEPTH)-ro)*inv;
  vec3 mn=min(a,b), mx=max(a,b);
  float tn=max(max(mn.x,mn.y),mn.z), tf=min(min(mx.x,mx.y),mx.z);
  return step(max(tn,.001),tf)*step(tn,1.);
}
/* 1 when the sun can be seen from p */
float lit(vec3 p){
  vec3 rd=uSun-p, inv=1./(rd+vec3(1e-6)); float d=uApart, o=0.;
  o+=hitB(p,inv,vec4(0.,0.,50.,199.),-d);
  o+=hitB(p,inv,vec4(50.,0.,191.,43.),-d);
  o+=hitB(p,inv,vec4(50.,104.,191.,147.),-d);
  o+=hitB(p,inv,vec4(200.,0.,250.,199.),d);
  o+=hitB(p,inv,vec4(59.,156.,200.,199.),d);
  o+=hitB(p,inv,vec4(59.,52.,200.,95.),d);
  return 1.-min(o,1.);
}

/* The elder and the child: a drawn silhouette, one unit tall. Negative inside. */
float people(vec2 p){
  p.x-=sin(uTime*1.1)*.004*p.y; p.y-=.006*abs(sin(uStep*6.2832));
  vec2 t=(p-vec2(-.7,-.05))/1.2;
  if(t.x<0.||t.y<0.||t.x>1.||t.y>1.) return .05;
  float f=fract(uStep)*8., a=floor(f), b=mod(a+1.,8.);
  vec2 ta=(t+vec2(mod(a,4.),1.-floor(a/4.)))*vec2(.25,.5), tb=(t+vec2(mod(b,4.),1.-floor(b/4.)))*vec2(.25,.5);
  return (.5-mix(texture2D(uPeople,ta).r,texture2D(uPeople,tb).r,smoothstep(.3,.7,f-a)))*.012;
}
float shade(vec3 a, vec3 b, float soft){ /* do the people stand between a and b */
  float dz=b.z-a.z; if(abs(dz)<1e-4) return 0.;
  float t=(uWalk.y-a.z)/dz; if(t<=0.||t>=1.) return 0.;
  vec3 p=mix(a,b,t); vec2 q=vec2(p.x-uWalk.x,p.y)/uWalk.z;
  if(abs(q.x)>.8||q.y>1.3||q.y<-.2) return 0.;
  return 1.-smoothstep(-soft,soft,people(q));
}

vec3 sky(vec3 ro, vec3 rd){
  vec3 L=normalize(uSun-ro); float m=max(dot(rd,L),0.);
  float up=max(rd.y,0.);
  float base=.030*exp(-up*5.)+.0035;
  float cl=fbm(vec2(rd.x/(up+.16)*1.1+uTime*.006,1./(up+.16)*.8));
  base*=.62+.9*cl;
  float g=.20*pow(m,14.)+.75*pow(m,90.)+7.*pow(m,1100.);
  g*=.7+.6*cl;
  vec3 morning=IVORY*(.62+.30*cl-.22*up);
  return mix(IVORY*(base+g),morning,uDay);
}
float relief(vec2 uv, float who){
  float board=abs(fract(uv.y*3.2)-.5)*2.;                       /* casting boards */
  float row=floor(uv.y*3.2);
  float grain=noise(vec2(uv.x*3.+row*7.3,uv.y*46.))*.35+noise(uv*vec2(30.,34.)+row)*.30;
  float pits=smoothstep(.80,.93,noise(uv*24.+who*5.))*.45;
  return grain-pits-smoothstep(.93,1.,board)*1.5+noise(vec2(row*3.7,who))*.5;
}
vec3 stone(vec3 ro, vec3 rd, float t, vec3 n, float who, float fine){
  vec3 p=ro+rd*t; float dx=who<1.5?-uApart:uApart; vec3 q=p; q.x-=dx;
  vec2 uv=abs(n.z)>.5?q.xy:(abs(n.y)>.5?q.xz:q.zy);
  float h=relief(uv,who), e=.006+t*.0011;
  vec2 dh=vec2(relief(uv+vec2(e,0.),who)-h,relief(uv+vec2(0.,e),who)-h)/e*.0062*fine;
  vec3 m=n;
  if(abs(n.z)>.5) m.xy-=dh; else if(abs(n.y)>.5) m.xz-=dh; else m.zy-=dh;
  m=normalize(m);
  float stain=fbm(vec2(uv.x*2.6+who*4.,uv.y*.42))*.7+fbm(uv*1.3+who*9.)*.6;   /* rain marks */
  float damp=smoothstep(.0,.55,p.y+.12*noise(uv*6.));
  float key=who<1.5?uLeft:uRight;
  vec3 L=uSun-p; float ld=length(L); L/=ld;
  float back=max(dot(m,L),0.)*lit(p+n*.003)*2.4;
  vec3 K=normalize(vec3(who<1.5?-1.25:1.25,1.35,.85));
  float front=max(dot(m,K),0.)*(.012+.115*key)*(.14+1.05*smoothstep(.1,4.2,p.y));
  float day=uDay*(.30+.42*max(dot(m,normalize(vec3(-.5,.75,.7))),0.));
  float graze=pow(1.-abs(dot(n,rd)),5.)*.05;
  float tone=(.38+.80*stain)*(.80+.34*h)*mix(.45,1.,damp);
  return IVORY*((front+back+day*.55)*tone+graze*.35+.0025);
}
vec3 world(vec3 ro, vec3 rd, float t, vec3 n, float who, float fine){ return t<1e4?stone(ro,rd,t,n,who,fine):sky(ro,rd); }

void main(){
  vec2 uv=(gl_FragCoord.xy*2.-uRes)/uRes.y;
  vec3 f=normalize(uLook-uCam), r=normalize(cross(f,vec3(0,1,0))), u=cross(r,f);
  vec3 rd=normalize(f*uFov+uv.x*r+uv.y*u), ro=uCam;
  float jit=hash(gl_FragCoord.xy+uSeed);
  vec3 n; float who; float t=trace(ro,rd,n,who);
  float tg=rd.y<-1e-4?-ro.y/rd.y:1e5;
  vec3 col; float end=min(t,tg);
  if(tg<t){
    vec3 p=ro+rd*tg; float far=1./(1.+tg*.05);
    vec2 w=p.xz*vec2(1.6,.9);
    float wet=smoothstep(.36,.62,fbm(w*.55+3.));
    vec2 b=(vec2(noise(p.xz*vec2(9.,3.4)+uTime*.05),noise(p.xz*vec2(8.,3.)+40.))-.5)*mix(.10,.022,wet)*far;
    vec3 gn=normalize(vec3(b.x,1.,b.y)), o=p+vec3(0.,.002,0.), ref=vec3(0.);
    for(int i=0;i<3;i++){
      float k=float(i), j1=hash(gl_FragCoord.xy+uSeed+k*3.1), j2=hash(gl_FragCoord.yx+uSeed+k*5.7);
      vec2 rough=vec2(j1-.5,(j2+k)/3.-.5)*vec2(.010,.075)*mix(1.5,.75,wet);
      vec3 rr=reflect(rd,normalize(gn+vec3(rough.x,0.,rough.y))); rr.y=abs(rr.y);
      vec3 n2; float w2; float t2=trace(o,rr,n2,w2);
      ref+=min(world(o,rr,t2,n2,w2,0.),vec3(1.6))*(1.-.96*shade(o,o+rr*30.,.006));
    }
    ref/=3.;
    float fr=.05+.95*pow(1.-max(dot(-rd,gn),0.),4.);
    vec3 L=uSun-p; float ld=length(L);
    float s=lit(o)*(1.-.92*shade(o,uSun,.006));
    float dif=max(L.y/ld+.05,0.)*s*7./(1.+ld*ld*.02);
    float grit=.45+.8*fbm(p.xz*7.);
    col=ref*fr*mix(.45,1.,wet)+IVORY*dif*.17*grit*mix(1.,.45,wet)+INK*.6;
    col=mix(col,IVORY*(.34+.3*fbm(p.xz*1.4))+ref*fr*.5,uDay*.8);
    col=mix(col,sky(ro,normalize(vec3(rd.x,.015,rd.z))),1.-exp(-tg*tg*.00095));
  } else col=world(ro,rd,t,n,who,1.);

  /* air: the light you can see between the stones */
  float span=min(end,26.), stepL=span/22., air=0.; vec3 L0=normalize(uSun-ro);
  for(int i=0;i<22;i++){
    vec3 p=ro+rd*(float(i)+jit)*stepL; vec3 L=uSun-p; float ld=length(L);
    float drift=noise(vec2(p.x*.55-uTime*.10,p.z*.5+uTime*.035))*.65+noise(vec2(p.x*1.5-uTime*.17,p.z*1.2+p.y*2.))*.35;
    float mist=exp(-max(p.y,0.)*.34)*(.5+.75*drift)+2.6*exp(-max(p.y,0.)*5.5)*smoothstep(.36,.85,drift);
    float ph=.05+1.25*pow(max(dot(rd,L/ld),0.),10.);
    air+=lit(p)*mist*ph/(1.+ld*ld*.028);
  }
  col+=IVORY*air*stepL*.185*(1.-uDay*.8);

  /* halation: the lens blooms only as far as the sun is uncovered */
  float open=0.; for(int i=0;i<6;i++){ float a=float(i)*1.0472; open+=lit(uCam+(r*cos(a)+u*sin(a))*.10); } open/=6.;
  float sd=max(dot(rd,L0),0.);
  col+=(1.-uDay)*IVORY*open*(.16*pow(sd,40.)+.5*pow(sd,420.));

  /* people last: silhouettes against the light */
  float tp=(uWalk.y-ro.z)/rd.z;
  if(tp>0.&&tp<end){
    vec3 p=ro+rd*tp; vec2 q=vec2(p.x-uWalk.x,p.y)/uWalk.z;
    if(abs(q.x)<.8&&q.y<1.2){ float d=people(q);
      float m=1.-smoothstep(-.0045,.0045,d);
      col=mix(col,IVORY*.004,m); }
  }
  col*=1.25; col=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14); col=pow(clamp(col,0.,1.),vec3(.4545));
  col*=1.-.24*pow(length(uv*vec2(uRes.y/uRes.x,1.)),2.6)*(1.-uFlood);
  col=mix(col,vec3(.910,.894,.859),uFlood);
  gl_FragColor=vec4(col,1.);
}`;
  // Second pass: smooth the stone edges, then lay film grain over the result.
  const FINISH = `
precision highp float;
uniform sampler2D uTex; uniform vec2 uRes; uniform float uSeed,uFlood;
float hash(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
vec3 at(vec2 o){ return texture2D(uTex,(gl_FragCoord.xy+o)/uRes).rgb; }
void main(){
  vec3 m=at(vec2(0.)); float nw=at(vec2(-1.,1.)).g,ne=at(vec2(1.,1.)).g,sw=at(vec2(-1.,-1.)).g,se=at(vec2(1.,-1.)).g;
  float lo=min(m.g,min(min(nw,ne),min(sw,se))),hi=max(m.g,max(max(nw,ne),max(sw,se)));
  vec3 col=m;
  if(hi-lo>max(.035,hi*.09)){
    vec2 d=vec2((nw+ne)-(sw+se),(nw+sw)-(ne+se));
    float k=max((nw+ne+sw+se)*.03125,.0078); d=clamp(d/(min(abs(d.x),abs(d.y))+k),-8.,8.);
    vec3 a=.5*(at(d*(-.1667))+at(d*.1667)), b=a*.5+.25*(at(d*-.5)+at(d*.5));
    col=(b.g<lo||b.g>hi)?a:b;
  }
  col+=(hash(gl_FragCoord.xy*1.31+uSeed*7.)-.5)*.03*(1.-uFlood);
  gl_FragColor=vec4(col,1.);
}`;
  // An elder in a sari with a walking stick, holding a child's hand.
  function drawPeople() {
    const sheet = document.createElement("canvas"), n = innerWidth < 760 ? 256 : 512, k = n / 1.2;
    sheet.width = n * 4; sheet.height = n * 2;
    const g = sheet.getContext("2d");
    g.fillRect(0, 0, sheet.width, sheet.height);
    g.fillStyle = g.strokeStyle = "#fff";
    g.lineCap = g.lineJoin = "round";
    const line = (w, ...pts) => { g.lineWidth = w; g.beginPath(); g.moveTo(...pts[0]); g.quadraticCurveTo(...pts[1], ...pts[2]); g.stroke(); };
    const oval = (x, y, rx, ry, r = 0) => { g.beginPath(); g.ellipse(x, y, rx, ry, r, 0, 7); g.fill(); };
    for (let step = 0; step < 8; step++) {
      g.setTransform(k, 0, 0, -k, (step % 4) * n + 0.7 * k, Math.floor(step / 4) * n + n - 0.05 * k);
      stride(g, line, oval, step / 8 * Math.PI * 2);
    }
    return sheet;
  }
  function stride(g, line, oval, turn) {
    const swing = Math.sin(turn), lift = (v) => Math.max(0, v) * 0.045, stick = Math.sin(turn + 0.6);
    g.beginPath();
    g.moveTo(-0.15 - swing * 0.014, 0.008 + lift(-swing) * 0.3);
    g.bezierCurveTo(-0.135, 0.2, -0.128, 0.36, -0.108, 0.47);
    g.bezierCurveTo(-0.092, 0.55, -0.1, 0.63, -0.112, 0.7);
    g.bezierCurveTo(-0.113, 0.765, -0.06, 0.785, -0.024, 0.805);
    g.lineTo(-0.016, 0.85); g.lineTo(0.044, 0.85); g.lineTo(0.05, 0.8);
    g.bezierCurveTo(0.095, 0.782, 0.127, 0.755, 0.122, 0.69);
    g.bezierCurveTo(0.114, 0.62, 0.108, 0.55, 0.126, 0.46);
    g.bezierCurveTo(0.15, 0.32, 0.158, 0.17, 0.172 + swing * 0.016, 0.012 + lift(swing) * 0.3);
    g.quadraticCurveTo(0.01, -0.018, -0.15 - swing * 0.014, 0.008 + lift(-swing) * 0.3);
    g.fill();
    oval(0.02, 0.905, 0.05, 0.064, -0.12); oval(-0.036, 0.888, 0.031, 0.029);
    line(0.05, [0.098, 0.715], [0.165, 0.62], [0.168, 0.585]); line(0.036, [0.168, 0.585], [0.19, 0.6], [0.212, 0.645]);
    line(0.013, [0.236 + stick * 0.03, lift(stick)], [0.224 + stick * 0.012, 0.4], [0.206, 0.79 + lift(stick) * 0.5]);
    line(0.048, [-0.09, 0.715], [-0.138, 0.64], [-0.15, 0.575]); line(0.034, [-0.15, 0.575], [-0.185, 0.5], [-0.218, 0.452]);
    const x = -0.37;
    g.beginPath();
    g.moveTo(x - 0.094, 0.185);
    g.bezierCurveTo(x - 0.07, 0.27, x - 0.05, 0.31, x - 0.06, 0.385);
    g.bezierCurveTo(x - 0.055, 0.425, x - 0.02, 0.428, x - 0.016, 0.45);
    g.lineTo(x + 0.018, 0.45);
    g.bezierCurveTo(x + 0.02, 0.428, x + 0.055, 0.425, x + 0.06, 0.385);
    g.bezierCurveTo(x + 0.05, 0.31, x + 0.07, 0.27, x + 0.098, 0.185);
    g.quadraticCurveTo(x, 0.165, x - 0.094, 0.185);
    g.fill();
    oval(x + 0.004, 0.508, 0.05, 0.057); line(0.024, [x - 0.044, 0.5], [x - 0.066, 0.46], [x - 0.06, 0.425]);
    line(0.036, [x - 0.036, 0.19], [x - 0.04 - swing * 0.008, 0.1], [x - 0.038 - swing * 0.012, 0.02 + lift(swing)]); line(0.036, [x + 0.034, 0.19], [x + 0.04 - swing * 0.008, 0.1], [x + 0.05 - swing * 0.012, 0.02 + lift(-swing)]);
    line(0.032, [x + 0.05, 0.385], [x + 0.1, 0.39], [x + 0.152, 0.45]); line(0.03, [x - 0.052, 0.385], [x - 0.088, 0.31], [x - 0.09 + swing * 0.016, 0.245]);
  }

  const VERT = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";

  function compile(type, source) {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader));
    return shader;
  }

  let U = {}, V = {}, scene, finish, target, texture;
  function link(source) {
    const program = gl.createProgram();
    gl.attachShader(program, compile(gl.VERTEX_SHADER, VERT));
    gl.attachShader(program, compile(gl.FRAGMENT_SHADER, source));
    gl.bindAttribLocation(program, 0, "a");
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error("link");
    return program;
  }
  const uniforms = (program) => new Proxy({}, { get: (c, k) => (c[k] ??= gl.getUniformLocation(program, k)) });
  function setup() {
    scene = link(FRAG); finish = link(FINISH); U = uniforms(scene); V = uniforms(finish);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.activeTexture(gl.TEXTURE1);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, drawPeople());
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.useProgram(scene);
    gl.uniform1i(U.uPeople, 1);
    gl.activeTexture(gl.TEXTURE0);
    texture = gl.createTexture(); target = gl.createFramebuffer();
    gl.bindTexture(gl.TEXTURE_2D, texture);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
    gl.bindFramebuffer(gl.FRAMEBUFFER, target);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, texture, 0);
  }

  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = (a, b, v) => { const x = clamp((v - a) / (b - a)); return x * x * (3 - 2 * x); };
  const mix = (a, b, x) => a + (b - a) * x;
  const lines = [...root.querySelectorAll("[data-from]")];
  let quality = 1, now = null, px = 0, py = 0, tx = 0, ty = 0, frame = 0, seen = true, last = 0, slow = 0, count = 0;

  function size() {
    const ratio = Math.min(devicePixelRatio || 1, innerWidth < 760 ? 1.5 : 1.25) * quality;
    const w = Math.round(canvas.clientWidth * ratio), h = Math.round(canvas.clientHeight * ratio);
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w; canvas.height = h;
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    }
  }
  function progress() {
    if (params.has("p")) return Number(params.get("p"));
    const box = root.getBoundingClientRect();
    return clamp(-box.top / (box.height - innerHeight));
  }

  function draw(p, time) {
    size();
    const aspect = canvas.width / canvas.height;
    const narrow = aspect < 1, day = Number(params.get("day") || 0), away = mix(3.3, 1.12, ease(0, 0.6, p));
    const back = Math.max(1, 0.76 / aspect);           // narrow screens stand further away
    const close = ease(0.16, 0.5, p), settle = ease(0, 0.56, p), rise = ease(0.54, 0.8, p), fly = ease(0.62, 0.98, p);
    const fov = 2.1;
    const z = mix(9.6, 9.0, settle) * back;
    const cam = [mix(narrow ? 0.8 : 1.7, 0, settle) + px * 0.3 * (1 - fly), mix(mix(0.42, 0.62, settle), 1.99, rise) - py * 0.1 * (1 - fly), mix(z, -0.3, fly * (0.6 + 0.4 * fly))];
    const look = [mix(narrow ? 0 : -1.75, 0, settle), mix(mix(narrow ? 1.0 : 1.75, narrow ? 1.6 : 1.8, settle), 1.99, rise)];
    if (day && !narrow) { look[0] = -2.75; cam[0] = 0.4; }          // the closing picture leaves room for its headline
    // The sun is placed so the visitor sees it through the open doorway, then through the seam.
    const sun = [mix(narrow ? -2.7 : -3.55, 0, ease(0.2, 0.62, p)), mix(mix(0.84, 1.25, ease(0.1, 0.5, p)), 1.99, rise)];
    gl.bindFramebuffer(gl.FRAMEBUFFER, target);
    gl.useProgram(scene);
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.uniform2f(U.uRes, canvas.width, canvas.height);
    gl.uniform1f(U.uTime, time);
    gl.uniform1f(U.uSeed, (time * 7.13) % 1);
    gl.uniform1f(U.uFov, fov);
    gl.uniform1f(U.uApart, mix(0.62, 0, close));
    gl.uniform3f(U.uCam, ...cam);
    gl.uniform3f(U.uLook, look[0], look[1], -1.5);
    gl.uniform3f(U.uSun, sun[0], sun[1], -7.5);
    gl.uniform1f(U.uLeft, mix(0.42, 1, ease(0.12, 0.24, p)) * (1 - 0.72 * ease(0.32, 0.6, p)));
    gl.uniform1f(U.uRight, mix(0.2, 1, ease(0.28, 0.4, p)) * (1 - 0.72 * ease(0.44, 0.62, p)));
    gl.uniform1f(U.uFlood, ease(0.88, 0.985, p));
    gl.uniform3f(U.uWalk, mix(-0.62, -1.27, settle), away, 0.54);
    gl.uniform1f(U.uStep, day ? 0.13 : (3.3 - away) * 1.55);
    gl.uniform1f(U.uDay, day);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.useProgram(finish);
    gl.uniform2f(V.uRes, canvas.width, canvas.height);
    gl.uniform1f(V.uSeed, (time * 7.13) % 1);
    gl.uniform1f(V.uFlood, ease(0.88, 0.985, p));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  function copy(p) {
    for (const line of lines) {
      const a = Number(line.dataset.from), b = Number(line.dataset.to);
      const on = (a <= 0 ? 1 : ease(a, a + 0.05, p)) * (1 - ease(b - 0.05, b, p));
      line.style.opacity = on.toFixed(3);
      line.style.transform = `translate3d(0,${((1 - on) * (p < (a + b) / 2 ? 26 : -26)).toFixed(1)}px,0)`;
      line.style.visibility = on < 0.01 ? "hidden" : "visible";
    }
  }

  function tick(ms) {
    frame = 0;
    const target = progress();
    if (now === null || params.has("p")) now = target;
    now += (target - now) * 0.09;
    if (Math.abs(target - now) < 0.0004) now = target;
    px += (tx - px) * 0.04; py += (ty - py) * 0.04;
    draw(now, ms / 1000);
    copy(now);
    hear(now);
    // Step the resolution down on slow graphics rather than dropping frames.
    const dt = ms - last; last = ms;
    if (dt < 200 && ++count > 20) { slow = slow * 0.9 + dt * 0.1; if (slow > 27 && quality > 0.45) { quality *= 0.82; slow = 16; count = 0; } }
    if (seen && !document.hidden) frame = requestAnimationFrame(tick);
  }
  const wake = () => { if (!frame && seen) { last = performance.now(); frame = requestAnimationFrame(tick); } };

  // Optional sound, made in the browser: wind and a low chord that opens with the seam.
  const soundButton = root.querySelector("[data-sound]");
  let audio = null;
  function listen() {
    const ctx = new AudioContext(), out = ctx.createGain(), wind = ctx.createBufferSource(), air = ctx.createBiquadFilter(), windGain = ctx.createGain(), chord = ctx.createGain();
    const noise = ctx.createBuffer(1, ctx.sampleRate * 6, ctx.sampleRate), data = noise.getChannelData(0);
    let brown = 0;
    for (let i = 0; i < data.length; i++) { brown = (brown + (Math.random() * 2 - 1) * 0.02) / 1.02; data[i] = brown * 3.2; }
    const fade = ctx.sampleRate;                         // hide the loop point
    for (let i = 0; i < fade; i++) data[i] = data[i] * (i / fade) + data[data.length - fade + i] * (1 - i / fade);
    wind.buffer = noise; wind.loop = true; wind.loopEnd = 5;
    air.type = "bandpass"; air.frequency.value = 320; air.Q.value = 0.6; windGain.gain.value = 0.5;
    const gust = ctx.createOscillator(), gustDepth = ctx.createGain();
    gust.frequency.value = 0.07; gustDepth.gain.value = 150; gust.connect(gustDepth).connect(air.frequency); gust.start();
    wind.connect(air).connect(windGain).connect(out); wind.start();
    chord.gain.value = 0;
    [[73.42, 0.5], [110, 0.3], [146.83, 0.18], [220.4, 0.07], [293.2, 0.04]].forEach(([hz, level]) => {
      const tone = ctx.createOscillator(), gain = ctx.createGain();
      tone.frequency.value = hz; gain.gain.value = level; tone.connect(gain).connect(chord); tone.start();
    });
    chord.connect(out); out.gain.value = 0; out.connect(ctx.destination);
    return { ctx, out, chord, air };
  }
  let sound = false;
  function hear(p) {
    if (!audio) return;
    const t = audio.ctx.currentTime;
    audio.out.gain.setTargetAtTime(sound && seen && !document.hidden ? 0.5 * (1 - ease(0.94, 1, p)) : 0, t, 0.5);
    audio.chord.gain.setTargetAtTime(0.08 + 0.42 * ease(0.25, 0.75, p), t, 0.4);
  }
  soundButton?.addEventListener("click", () => {
    sound = !sound;
    audio ??= listen();
    audio.ctx.resume();
    hear(now ?? 0);
    soundButton.setAttribute("aria-pressed", String(sound));
    soundButton.textContent = sound ? "Sound on" : "Sound off";
  });
  document.addEventListener("visibilitychange", () => hear(now ?? 0));

  // The still is already on screen, so the live scene waits until the page is ready.
  function start() {
  try { setup(); } catch (error) { console.warn("Prologue falls back to the still image:", error.message); root.classList.remove("is-live"); return; }
  canvas.style.opacity = "0";
  new IntersectionObserver(([entry]) => { seen = entry.isIntersecting; hear(now ?? 0); if (seen) wake(); }).observe(root);
  document.addEventListener("visibilitychange", wake);
  addEventListener("pointermove", (event) => { tx = event.clientX / innerWidth * 2 - 1; ty = event.clientY / innerHeight * 2 - 1; }, { passive: true });
  canvas.addEventListener("webglcontextlost", (event) => { event.preventDefault(); root.classList.remove("is-live"); seen = false; });
  calm.addEventListener("change", () => location.reload());
  wake();
  canvas.style.transition = "opacity 900ms ease";
  requestAnimationFrame(() => requestAnimationFrame(() => { canvas.style.opacity = "1"; }));
  }

  root.classList.add("is-live");                       // reserve the scroll length at once: nothing shifts later
  copy(progress());
  const later = window.requestIdleCallback ?? ((run) => setTimeout(run, 200));
  const begin = () => later(start, { timeout: 1500 });
  if (document.readyState === "complete") begin(); else addEventListener("load", begin, { once: true });
})();
