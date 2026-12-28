// Symbols return {s: svg markup, b: [x,y,w,h]}. ink/acc are any CSS colour; cut is '' (primary), 'small' or 'heritage'.
const DOTS=[[0,0],[100,0],[200,0],[0,100],[0,200],[100,200],[0,300]];
const hole=(x,y,r)=>`M${x-r} ${y}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0Z`;
const SYM={
 kolam(ink,acc,cut){
  if(cut==='small')return{s:`<path d="M200 0H0V300M0 200H100" fill="none" stroke="${ink}" stroke-width="52"/>`+DOTS.map(d=>`<circle cx="${d[0]}" cy="${d[1]}" r="44" fill="${ink}"/>`).join(''),b:[-44,-44,288,388]};
  const w=cut==='heritage'?9:23,e=35.4+w/2;
  return{s:`<path class="line" pathLength="100" d="${DATA.kolam}" fill="none" stroke="${ink}" stroke-width="${w}" stroke-linejoin="round"/>`+(cut==='heritage'?DOTS.map(d=>`<circle cx="${d[0]}" cy="${d[1]}" r="10" fill="${acc}"/>`).join(''):''),b:[-e,-e,200+2*e,300+2*e]}},
 olai(ink,acc,cut){const r=cut==='small'?0:10,h=(x,y)=>r?hole(x,y,r):'';
  return{s:`<path fill="${ink}" fill-rule="evenodd" d="M0 0H188Q214 0 240 26Q214 52 188 52H0Z${h(26,26)}M0 66H128Q154 66 180 92Q154 118 128 118H0Z${h(26,92)}M0 132H52V264Q52 286 26 300Q0 286 0 264Z${h(26,158)}"/>`,b:[0,0,240,300]}},
 annam(ink,acc){const L='M0 0A92 92 0 0 1 0 -124A92 92 0 0 1 0 0Z';
  return{s:`<g fill="${ink}"><path d="M40 152H252A106 106 0 0 1 40 152Z"/>${[-64,-26,12].map((a,i)=>`<path transform="translate(${92+i*13} 143) rotate(${a})" d="${L}"/>`).join('')}<path d="M206 143V66A46 46 0 0 1 252 20Q292 20 312 62Q280 54 252 68V143Z"/></g><circle cx="292" cy="106" r="15" fill="${acc}"/>`,b:[-20,14,334,244]}}
};
const put=(o,x,y,h)=>{const k=h/o.b[3];return`<g transform="translate(${(x-o.b[0]*k).toFixed(2)} ${(y-o.b[1]*k).toFixed(2)}) scale(${k.toFixed(4)})">${o.s}</g>`};
const wide=(o,h)=>o.b[2]*h/o.b[3];
const wrap=(w,h,s,t)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w.toFixed(1)} ${h.toFixed(1)}" role="img" aria-label="${t}"><title>${t}</title>${s}</svg>`;
function symbol(k,ink,acc,cut){const o=SYM[k](ink,acc,cut);return wrap(o.b[2],o.b[3],put(o,0,0,o.b[3]),NAME+' symbol')}
const NAME='The Fortune Fable Company',LEAD=176;
// The name on two lines. (x,y) is the first baseline; mid centres the lines on x.
function name(t,ink,x,y,mid){const f=DATA.type[t];return[f.l1,f.l2].map((l,i)=>`<path fill="${ink}" transform="translate(${(mid?x-l[1]/2:x).toFixed(1)} ${(y+i*LEAD).toFixed(1)})" d="${l[0]}"/>`).join('')}
const nameW=t=>Math.max(DATA.type[t].l1[1],DATA.type[t].l2[1]);
function word(t,ink){const c=DATA.type[t].cap;return wrap(nameW(t)+8,c+LEAD+76,name(t,ink,4,c+18),NAME)}
function line(t,key,ink,label){const l=DATA.type[t][key];return wrap(l[1]+8,270,`<path fill="${ink}" transform="translate(4 190)" d="${l[0]}"/>`,label)}
function lockup(k,t,ink,acc){const c=DATA.type[t].cap,H=c+LEAD+56,o=SYM[k](ink,acc),x=wide(o,H)+64;return wrap(x+nameW(t)+4,H+28,put(o,0,0,H)+name(t,ink,x,28+c),NAME)}
function stacked(k,t,ink,acc){const H=400,o=SYM[k](ink,acc),W=nameW(t)+8,y=H+84+DATA.type[t].cap;return wrap(W,y+LEAD+56,put(o,(W-wide(o,H))/2,0,H)+name(t,ink,W/2,y,1),NAME)}
function icon(k,bg,ink,acc,cut,rx=112){const o=SYM[k](ink,acc,cut);let h=cut==='small'?390:320,w=wide(o,h);const M=cut==='small'?420:340;if(w>M){h*=M/w;w=M}return wrap(512,512,`<rect width="512" height="512" rx="${rx}" fill="${bg}"/>`+put(o,(512-w)/2,(512-h)/2,h),NAME+' app icon')}
