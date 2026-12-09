{
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pal={};
const loadPal=()=>{for(const n of ['--ink','--mute','--sig','--alt']){const p=document.createElement('i');p.style.color=`var(${n})`;document.body.appendChild(p);pal[n]=getComputedStyle(p).color;p.remove();}};
loadPal();matchMedia('(prefers-color-scheme: dark)').addEventListener('change',loadPal);
const palMO=new MutationObserver(loadPal);palMO.observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
const cssv=n=>pal[n];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const anims=[];

/* ---------- gear train (ME 315: 17/49, 17/49) ---------- */
const gs=$('gearSvg');
if(gs){
  const gearPath=(N,m)=>{
    const rp=N*m/2,ra=rp+m,rf=rp-1.25*m,p=2*Math.PI/N,pts=[];
    for(let i=0;i<N;i++){const a=i*p;
      [[-0.5,rf],[-0.27,rf],[-0.17,ra],[0.17,ra],[0.27,rf]].forEach(([f,r])=>{const t=a+f*p;pts.push((r*Math.cos(t)).toFixed(2)+','+(r*Math.sin(t)).toFixed(2))});}
    return 'M'+pts.join('L')+'Z';
  };
  const holes=(N,m,k)=>{const rp=N*m/2,hub=Math.max(28,rp*0.32),rim=rp-2.6*m;if(rim-hub<18)return '';let s='';for(let i=0;i<k;i++){const a0=i*2*Math.PI/k+0.18,a1=(i+1)*2*Math.PI/k-0.18,P=(r,a)=>(r*Math.cos(a)).toFixed(1)+','+(r*Math.sin(a)).toFixed(1);s+=`M${P(hub+6,a0)}L${P(rim,a0+0.04)}A${rim},${rim} 0 0 1 ${P(rim,a1-0.04)}L${P(hub+6,a1)}A${hub+6},${hub+6} 0 0 0 ${P(hub+6,a0)}Z`;}return s;};
  const D=(a,d)=>[d*Math.cos(a*Math.PI/180),d*Math.sin(a*Math.PI/180)];
  const s2=[0,0],s1=D(155,165),s3=D(-18,198);
  const G=[{N:17,m:5,c:s1,shaft:0,bore:45},{N:49,m:5,c:s2,shaft:1,bore:55},{N:17,m:6,c:s2,shaft:1,bore:55},{N:49,m:6,c:s3,shaft:2,bore:55}];
  const minx=s1[0]-60,maxx=s3[0]+160,miny=s3[1]-160,maxy=s2[1]+135;
  const vbw=maxx-minx,vbh=maxy-miny;
  gs.setAttribute('viewBox',`${minx} ${miny} ${vbw} ${vbh}`);
  gs.setAttribute('preserveAspectRatio','xMidYMid meet');
  const gearG=g=>{const rp=g.N*g.m/2,hub=Math.max(28,rp*0.32),b=g.bore/2;
    return `<g class="gr"><path d="${gearPath(g.N,g.m)}" fill="var(--brass)" stroke="var(--gline)" stroke-width="2.2" stroke-linejoin="round"/>
    <circle r="${(rp-1.25*g.m-3).toFixed(1)}" fill="none" stroke="var(--gline)" stroke-width="1" opacity=".5"/>
    <path d="${holes(g.N,g.m,g.N>20?5:0)}" fill="var(--hbg)" stroke="var(--gline)" stroke-width="1.8"/>
    <circle r="${hub}" fill="var(--brassL)" stroke="var(--gline)" stroke-width="1.8"/>
    <circle r="${b}" fill="#38443e" stroke="#1d2420" stroke-width="2"/>
    <rect x="${b-3}" y="-7" width="10" height="14" fill="#38443e"/>
    <circle r="${b*0.62}" fill="#7d8984" stroke="#4b5651"/></g>`;};
  gs.innerHTML=`<defs><filter id="gsh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter></defs>
  <g id="gShadow" filter="url(#gsh)"></g>
  ${G.map((g,i)=>`<g id="g${i}" transform="translate(${g.c[0].toFixed(1)},${g.c[1].toFixed(1)})">${gearG(g)}</g>`).join('')}`;
  const sh=$('gShadow');sh.innerHTML=G.map(g=>`<circle cx="${g.c[0].toFixed(1)}" cy="${g.c[1].toFixed(1)}" r="${(g.N*g.m/2+g.m+2).toFixed(1)}" fill="#000" opacity=".12"/>`).join('');
  // meshing phase: tA + tB = 0.5 (in tooth pitches) along the line of centres
  const mesh=(A,thA,B)=>{const a=Math.atan2(B.c[1]-A.c[1],B.c[0]-A.c[0]);const tA=((a-thA)*A.N/(2*Math.PI));return a+Math.PI-(0.5-tA)*2*Math.PI/B.N;};
  let th1=0,lastY=scrollY,lastT=0;
  const els=G.map((g,i)=>$('g'+i));
  const pose=()=>{const th2=mesh(G[0],th1,G[1]);const th4=mesh(G[2],th2,G[3]);const ths=[th1,th2,th2,th4];
    els.forEach((e,i)=>e.setAttribute('transform',`translate(${G[i].c[0].toFixed(1)},${G[i].c[1].toFixed(1)}) rotate(${(ths[i]*180/Math.PI).toFixed(2)})`));};
  pose();
  anims.push(now=>{const dt=lastT?Math.min(0.05,(now-lastT)/1000):0;lastT=now;const dy=scrollY-lastY;lastY=scrollY;
    th1+=(reduce?0:dt*0.9)+dy*0.012;if(dt||dy)pose();});
}

/* ---------- bat bending modes (ME 363) ---------- */
const bs=$('batSvg');
if(bs){
  const BL=[1.8751,4.6941,7.8548],SG=[0.7341,1.0185,0.9992];
  const raw=(k,x)=>{const b=BL[k]*x;return Math.cosh(b)-Math.cos(b)-SG[k]*(Math.sinh(b)-Math.sin(b))};
  const phi=(k,x)=>raw(k,x)/Math.abs(raw(k,1));
  const freq={wood:[["16.0 Hz","14.96 Hz","6.6%"],["236.4 Hz","236.4 Hz","0.44%"],["Not measured","Shape only","n/a"]],al:[["20.5 Hz","23.63 Hz","15%"],["295.3 Hz","295.3 Hz","0.008%"],["Not measured","Shape only","n/a"]]};
  let mode=0,bat='wood';const t0=performance.now();
  const rad=x=>{if(x<0.38)return 0.30;if(x<0.68){const u=(x-0.38)/0.30;return 0.30+0.70*(u*u*(3-2*u));}if(x>0.985)return Math.sqrt(Math.max(0,1-((x-0.985)/0.015)**2))*0.9+0.1;return 1;};
  const nodes=k=>{const r=[];let p=phi(k,0.02);for(let i=3;i<=100;i++){const x=i/100,v=phi(k,x);if(p*v<0)r.push(x-0.01*v/(v-p));p=v;}return r;};
  const draw=now=>{
    const W=bs.clientWidth,H=bs.clientHeight;if(!W)return;
    const narrow=W<520,x0=W*(narrow?0.14:0.1),x1=W*0.96,L=x1-x0,cy=H*0.45,R=Math.min(H*0.11,L*0.045),A=H*0.25*(bat==='al'?0.8:1);
    const ph=reduce?Math.PI/2:(now-t0)/1000*(mode===0?2.2:1.6)*Math.PI;
    const amp=Math.sin(ph)*A,N=120,top=[],bot=[];
    for(let i=0;i<=N;i++){const x=i/N,X=x0+x*L,y=cy-amp*phi(mode,x),r=R*rad(x);top.push(`${X.toFixed(1)},${(y-r).toFixed(1)}`);bot.push(`${X.toFixed(1)},${(y+r).toFixed(1)}`);}
    const env=[],envB=[];for(let i=0;i<=60;i++){const x=i/60,X=(x0+x*L).toFixed(1),d=A*phi(mode,x);env.push(`${X},${(cy-d).toFixed(1)}`);envB.push(`${X},${(cy+d).toFixed(1)}`);}
    const fill=bat==='al'?'#9aa6b2':'var(--brass)',ink=bat==='al'?'#262d35':'var(--gline)';
    const nd=nodes(mode).map(x=>{const X=x0+x*L;return `<circle cx="${X}" cy="${cy}" r="5" fill="var(--alt)"/><text x="${X}" y="${cy-R*2.3}" text-anchor="middle" fill="var(--ink)">node</text>`;}).join('');
    const cw=Math.max(18,W*0.03);
    bs.innerHTML=`<defs><pattern id="hp" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="var(--ink)" stroke-width="1.2"/></pattern></defs>
    <style>#batSvg text{font:500 14px Archivo,sans-serif;paint-order:stroke;stroke:var(--bg);stroke-width:4px}</style>
    <line x1="${x0-cw}" y1="${cy}" x2="${x1+10}" y2="${cy}" stroke="#8a929b" stroke-dasharray="22 5 4 5"/>
    <polyline points="${env.join(' ')}" fill="none" stroke="var(--alt)" stroke-width="1.5" stroke-dasharray="4 4"/>
    <polyline points="${envB.join(' ')}" fill="none" stroke="var(--alt)" stroke-width="1.5" stroke-dasharray="4 4"/>
    <polygon points="${top.join(' ')} ${bot.reverse().join(' ')}" fill="${fill}" stroke="${ink}" stroke-width="2" stroke-linejoin="round"/>
    <rect x="${x0-cw}" y="${cy-R*2.6}" width="${cw}" height="${R*5.2}" fill="url(#hp)" stroke="var(--ink)" stroke-width="2"/>
    ${nd}
    <text x="${x0-cw}" y="${cy-R*2.6-10}" fill="var(--ink)">clamp (fixed)</text>
    <text x="${x1}" y="${H-12}" text-anchor="end" fill="var(--mute)">${narrow?'free end':'barrel tip (free)'}</text>`;
  };
  const setR=()=>{const f=freq[bat][mode];$('rMeas').textContent=f[0];$('rFem').textContent=f[1];$('rErr').textContent=f[2];};
  document.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>{mode=+b.dataset.mode;document.querySelectorAll('[data-mode]').forEach(o=>o.setAttribute('aria-pressed',o===b));setR();draw(performance.now());}));
  document.querySelectorAll('[data-bat]').forEach(b=>b.addEventListener('click',()=>{bat=b.dataset.bat;document.querySelectorAll('[data-bat]').forEach(o=>o.setAttribute('aria-pressed',o===b));setR();draw(performance.now());}));
  const batRO=new ResizeObserver(()=>draw(performance.now()));batRO.observe(bs);
  setR();if(!reduce)anims.push(draw);
}

/* ---------- Hyatt hanger diagrams ---------- */
const hyDraw=(id,split)=>{
  const g=$(id);if(!g)return;const bx=90,bw=100,b4=110,b2=230,rx=140;
  const beam=(y,lab)=>`<rect x="${bx}" y="${y}" width="${bw}" height="22" fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/><text x="${bx+bw+8}" y="${y+16}" fill="var(--mute)">${lab}</text>`;
  const nut=(x,y,c)=>`<rect x="${x-9}" y="${y}" width="18" height="8" fill="${c||'var(--ink)'}"/>`;
  const rods=!split?`<line x1="${rx}" y1="20" x2="${rx}" y2="${b2+30}" stroke="var(--ink)" stroke-width="5"/>${nut(rx,b4+22)}${nut(rx,b2+22)}`
   :`<line x1="${rx-12}" y1="20" x2="${rx-12}" y2="${b4+30}" stroke="var(--ink)" stroke-width="5"/><line x1="${rx+12}" y1="${b4-8}" x2="${rx+12}" y2="${b2+30}" stroke="var(--alt)" stroke-width="5"/>${nut(rx-12,b4+22,'var(--alt)')}${nut(rx+12,b4-8)}${nut(rx+12,b2+22)}`;
  const col=split?'var(--alt)':'var(--ink)';
  g.innerHTML=`<style>#${id} text{font:500 15px Archivo,sans-serif}</style>
  <defs><pattern id="hp${id}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#8a929b" stroke-width="1.5"/></pattern></defs>
  <rect x="20" y="6" width="240" height="14" fill="url(#hp${id})"/><line x1="20" y1="20" x2="260" y2="20" stroke="var(--ink)" stroke-width="2"/>
  ${beam(b4,'4th floor')}${beam(b2,'2nd floor')}${rods}
  <line x1="40" y1="${b4-8}" x2="40" y2="${b4+18}" stroke="${col}" stroke-width="2.5"/><polygon points="34,${b4+10} 46,${b4+10} 40,${b4+20}" fill="${col}"/>
  <text x="14" y="${b4+42}" fill="var(--ink)" font-weight="700">${split?'2P on nut':'P on nut'}</text>
  <text x="${rx}" y="292" text-anchor="middle" fill="var(--mute)">${split?'two offset rods':'one continuous rod'}</text>`;
};
hyDraw('hyA',false);hyDraw('hyB',true);

/* ---------- jack in a cup ---------- */
const cv=$('jackCv');
if(cv){
  const ctx=cv.getContext('2d');let jp={x:0,y:-0.15},jv={x:0.6,y:0},ja=0,jw=2.5,jt=0,paused=false,last=0;const H2=0.42;
  const cup=t=>({cy:0.12*Math.cos(2.1*t),vy:-0.252*Math.sin(2.1*t),th:0.55*Math.sin(0.9*t)+0.25*Math.sin(2.3*t),w:0.495*Math.cos(0.9*t)+0.575*Math.cos(2.3*t)});
  const step=dt=>{jt+=dt;const c=cup(jt);jv.y+=-1.6*dt;jp.x+=jv.x*dt;jp.y+=jv.y*dt;ja+=jw*dt;
    const co=Math.cos(c.th),si=Math.sin(c.th),rx=jp.x,ry=jp.y-c.cy;let lx=co*rx+si*ry,ly=-si*rx+co*ry;
    const wvx=-c.w*ry,wvy=c.w*rx+c.vy;let rvx=jv.x-wvx,rvy=jv.y-wvy;let lvx=co*rvx+si*rvy,lvy=-si*rvx+co*rvy;
    const lim=H2-0.07;let hit=false;
    if(lx>lim&&lvx>0){lvx=-lvx;lx=lim;hit=true}if(lx<-lim&&lvx<0){lvx=-lvx;lx=-lim;hit=true}
    if(ly>lim&&lvy>0){lvy=-lvy;ly=lim;hit=true}if(ly<-lim&&lvy<0){lvy=-lvy;ly=-lim;hit=true}
    if(hit){jw=-jw*0.9+(Math.random()-0.5)*3;jv.x=co*lvx-si*lvy+wvx;jv.y=si*lvx+co*lvy+wvy;jp.x=co*lx-si*ly;jp.y=c.cy+si*lx+co*ly;const sp=Math.hypot(jv.x,jv.y);if(sp>2.4){jv.x*=2.4/sp;jv.y*=2.4/sp}}};
  const draw=()=>{const W=cv.clientWidth,H=cv.clientHeight,dpr=devicePixelRatio||1;if(!W)return;
    if(cv.width!==Math.round(W*dpr)||cv.height!==Math.round(H*dpr)){cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr)}
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H);const S=Math.min(W,H)*0.85,ox=W/2,oy=H/2,c=cup(jt);
    const ink=cssv('--ink')||'#17201b',mute=cssv('--mute')||'#56635c';
    ctx.save();ctx.translate(ox,oy-c.cy*S);ctx.rotate(-c.th);
    ctx.fillStyle='rgba(168,122,18,.10)';ctx.fillRect(-H2*S,-H2*S,2*H2*S,2*H2*S);
    ctx.strokeStyle=ink;ctx.lineWidth=3;ctx.strokeRect(-H2*S,-H2*S,2*H2*S,2*H2*S);
    ctx.strokeStyle=mute;ctx.lineWidth=1;ctx.setLineDash([10,4,2,4]);ctx.beginPath();ctx.moveTo(-H2*S,0);ctx.lineTo(H2*S,0);ctx.moveTo(0,-H2*S);ctx.lineTo(0,H2*S);ctx.stroke();ctx.setLineDash([]);
    ctx.restore();ctx.save();ctx.translate(ox+jp.x*S,oy-jp.y*S);ctx.rotate(-ja);const l=0.06*S;
    ctx.strokeStyle=ink;ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(-l,0);ctx.lineTo(l,0);ctx.moveTo(0,-l);ctx.lineTo(0,l);ctx.stroke();
    ctx.fillStyle=cssv('--sig')||'#2747d9';[[l,0],[-l,0],[0,l],[0,-l]].forEach(p=>{ctx.beginPath();ctx.arc(p[0],p[1],5,0,7);ctx.fill()});ctx.restore();};
  for(let i=0;i<200;i++)step(0.01);
  anims.push(now=>{const dt=Math.min(0.05,(now-(last||now))/1000);last=now;if(!paused&&!reduce)for(let i=0;i<8;i++)step(dt/8);draw();});
  $('jackPause').addEventListener('click',e=>{paused=!paused;e.currentTarget.textContent=paused?'Resume':'Pause';e.currentTarget.setAttribute('aria-pressed',paused)});
  $('jackKick').addEventListener('click',()=>{jv.x+=(Math.random()-0.5)*2;jv.y+=1.2;jw+=4;if(reduce){for(let i=0;i<30;i++)step(0.01);draw();}});
  const jackRO=new ResizeObserver(draw);jackRO.observe(cv);
}

/* ---------- nuPython debugger ---------- */
if($('code')){
  const prog=['print("Computing x ** e")','x = input("Enter x> ")','x = int(x)','e = 3','result = x ** e','print(result)'];
  const fx=[m=>({out:'Computing x ** e'}),m=>{m.x={t:'str',v:'"2"'};return{out:'Enter x> 2'}},m=>{m.x={t:'int',v:'2'};return{}},m=>{m.e={t:'int',v:'3'};return{}},m=>{m.result={t:'int',v:'8'};return{}},m=>({out:'8'})];
  let pc=0,mem={},bps=new Set([5]),done=false;const out=$('out');
  const log=(t,c)=>{const d=document.createElement('div');if(c)d.className=c;d.textContent=t;out.appendChild(d);out.scrollTop=out.scrollHeight};
  const render=()=>{
    $('code').innerHTML=prog.map((l,i)=>`<button data-ln="${i+1}" class="${!done&&i===pc?'cur':''}" aria-label="Line ${i+1}, toggle breakpoint"><span class="ln">${i+1}</span><span class="bp">${bps.has(i+1)?'●':''}</span><span>${esc(l)}</span></button>`).join('');
    const ks=Object.keys(mem);
    $('mem').innerHTML=ks.length?ks.map((k,i)=>`<tr><td>${i}</td><td>${esc(k)}</td><td>${mem[k].t}</td><td>${esc(mem[k].v)}</td></tr>`).join(''):'<tr><td colspan="4" style="color:var(--mute)">memory empty</td></tr>';};
  const exec=()=>{const r=fx[pc](mem);if(r.out)log(r.out);pc++;if(pc>=prog.length){done=true;log('program has completed')}};
  const cmd=raw=>{const c=raw.trim();if(!c)return;
    const [op,arg]=c.split(/\s+/);
    if(op==='reset'){pc=0;mem={};done=false;out.textContent='';log('program loaded, 6 lines');render();return;}
    log('> '+c,'c');
    if(done&&(op==='s'||op==='r'))log('program has completed');
    else if(op==='s')exec();
    else if(op==='r'){do{exec()}while(!done&&!bps.has(pc+1));if(!done)log('hit breakpoint at line '+(pc+1));}
    else if(op==='w')log(done?'program has completed':'line '+(pc+1)+': '+prog[pc]);
    else if(op==='b'||op==='rb'){const n=+arg;if(!(n>=1&&n<=prog.length))log('no such line');else if(op==='b'){bps.add(n);log('breakpoint set')}else log(bps.delete(n)?'breakpoint removed':'no such breakpoint');}
    else if(op==='lb')log(bps.size?'breakpoints: '+[...bps].sort((a,b)=>a-b).join(', '):'no breakpoints');
    else if(op==='p'){const v=mem[arg];log(v?arg+' ('+v.t+'): '+v.v:'no such variable')}
    else if(op==='sm'){const ks=Object.keys(mem);log(ks.length?ks.map((k,i)=>i+': '+k+', '+mem[k].t+', '+mem[k].v).join('\n'):'memory empty')}
    else if(op==='ss')log('state: '+(done?'completed':pc===0?'loaded':'running')+'\nnext line: '+(done?'none':pc+1)+'\nbreakpoints: '+([...bps].join(', ')||'none'));
    else if(op==='h')log('s step, r run, w where, b n / rb n breakpoints, lb list, p var, sm memory, ss state, reset');
    else log('unknown command, type h for help');
    render();};
  $('code').addEventListener('click',e=>{const b=e.target.closest('[data-ln]');if(!b)return;const n=+b.dataset.ln;bps.has(n)?bps.delete(n):bps.add(n);render()});
  document.querySelectorAll('[data-cmd]').forEach(b=>b.addEventListener('click',()=>cmd(b.dataset.cmd)));
  $('dbgForm').addEventListener('submit',e=>{e.preventDefault();cmd($('dbgIn').value);$('dbgIn').value=''});
  log('program loaded, 6 lines');log('breakpoint set at line 5');cmd('s');cmd('s');render();
}

/* ---------- CTA bus tracker: terminal output replica ---------- */
if($('ctaOut')){
  const blds=[["Mudd Library",42.0583,-87.6741],["Tech Institute",42.0577,-87.6757],["Kellogg Global Hub",42.0569,-87.6716],["Norris Center",42.0534,-87.6727],["Deering Library",42.0522,-87.6744],["Henry Crown Sports Pavilion",42.0596,-87.6722]];
  const stops=[["Sheridan & Noyes","N",42.0588,-87.6774],["Sheridan & Noyes","S",42.0587,-87.6778],["Sheridan & Garrett","N",42.0556,-87.6768],["Sheridan & Garrett","S",42.0555,-87.6772],["Sheridan & University","N",42.0516,-87.6760],["Sheridan & University","S",42.0515,-87.6764]];
  const hav=(a,b,c,d)=>{const r=Math.PI/180,dl=(c-a)*r,dn=(d-b)*r,h=Math.sin(dl/2)**2+Math.cos(a*r)*Math.cos(c*r)*Math.sin(dn/2)**2;return 3958.8*2*Math.asin(Math.sqrt(h))};
  const near=(b,dir)=>stops.filter(s=>s[1]===dir).map(s=>({s,d:hav(b[1],b[2],s[2],s[3])})).sort((a,c)=>a.d-c.d)[0];
  const pick=$('ctaPick');
  pick.insertAdjacentHTML('beforeend',blds.map((b,i)=>`<button data-bi="${i}" aria-pressed="${i===0}">${esc(b[0].split(' ')[0])}</button>`).join(''));
  const run=sel=>{const b=blds[sel];$('ctaCmd').textContent='> b '+b[0].split(' ')[0];
    const L=[b[0],`Approximate location: (${b[1].toFixed(4)}, ${b[2].toFixed(4)})`];
    [['S','southbound'],['N','northbound']].forEach(([d,w],k)=>{const o=near(b,d);L.push(`Closest ${w} bus stop: ${o.s[0]}, ${o.d.toFixed(3)} miles`);const base=(sel*3+k*5)%9+2;L.push(`  vehicle #${1300+sel*17+k*41} on route 201 ${w} due in ${base} mins`);if(k===0)L.push(`  vehicle #${1320+sel*13} on route 201 ${w} due in ${base+11} mins`);});
    $('ctaOut').textContent=L.join('\n');
    pick.querySelectorAll('[data-bi]').forEach(x=>x.setAttribute('aria-pressed',+x.dataset.bi===sel));};
  pick.addEventListener('click',e=>{const x=e.target.closest('[data-bi]');if(x)run(+x.dataset.bi)});
  run(0);
}

/* ---------- project filters ---------- */
const fb=document.querySelectorAll('[data-f]');
fb.forEach(b=>b.addEventListener('click',()=>{const f=b.dataset.f;fb.forEach(o=>o.setAttribute('aria-pressed',o===b));
  document.querySelectorAll('.tile').forEach(t=>{t.hidden=!(f==='all'||t.dataset.cat.split(' ').includes(f))});}));

/* ---------- résumé download (artifact viewer capability, plain link elsewhere) ---------- */
const dls=document.querySelectorAll('[data-dl]');
if(dls.length&&window.claude&&typeof window.claude.use==='function'){
  window.claude.use('downloads').then(d=>{
    if(!d)return;let blob=null;
    fetch(dls[0].getAttribute('href')).then(r=>r.ok?r.blob():null).then(x=>{blob=x}).catch(()=>{});
    dls.forEach(a=>a.addEventListener('click',e=>{
      e.preventDefault();
      const go=bl=>d.save({filename:'Kamau_Waiganjo_Resume.pdf',data:bl}).catch(err=>{if(err&&err.code!=='declined'){location.href=a.getAttribute('href')}});
      if(blob)go(blob);else fetch(a.getAttribute('href')).then(r=>r.blob()).then(go).catch(()=>{location.href=a.getAttribute('href')});
    }));
  }).catch(()=>{});
}

/* ---------- Gray-Scott live simulation (explicit Euler, zero-flux) ---------- */
const gc=$('gsCv');
if(gc){
  const N=80,Du=0.16,Dv=0.08,F=0.035,K=0.060,dt=0.5;
  let u,v,t,spf=10,run=!reduce;
  const g=gc.getContext('2d'),img=g.createImageData(N,N);
  const seed=()=>{u=new Float32Array(N*N).fill(1);v=new Float32Array(N*N);t=0;let s=42;const r=()=>{s=s*16807%2147483647;return s/2147483647};
    for(let y=36;y<44;y++)for(let x=36;x<44;x++){u[y*N+x]=0.5+0.01*(r()*2-1);v[y*N+x]=0.25+0.01*(r()*2-1)}};
  const nu=new Float32Array(N*N),nv=new Float32Array(N*N);
  const step=()=>{for(let y=0;y<N;y++){const ym=y?y-1:0,yp=y<N-1?y+1:N-1;for(let x=0;x<N;x++){const xm=x?x-1:0,xp=x<N-1?x+1:N-1,i=y*N+x;
      const lu=u[ym*N+x]+u[yp*N+x]+u[y*N+xm]+u[y*N+xp]-4*u[i],lv=v[ym*N+x]+v[yp*N+x]+v[y*N+xm]+v[y*N+xp]-4*v[i],r=u[i]*v[i]*v[i];
      nu[i]=u[i]+dt*(Du*lu-r+F*(1-u[i]));nv[i]=v[i]+dt*(Dv*lv+r-(F+K)*v[i]);}}u.set(nu);v.set(nv);t+=dt;};
  const jet=c=>{c=Math.max(0,Math.min(1,c));const f=a=>Math.max(0,Math.min(1,1.5-Math.abs(4*c-a)));return [f(3)*255,f(2)*255,f(1)*255]};
  const draw=()=>{let m=0;for(let i=0;i<N*N;i++){const[r,gg,bb]=jet(v[i]/0.35);const o=i*4;img.data[o]=r;img.data[o+1]=gg;img.data[o+2]=bb;img.data[o+3]=255;if(v[i]>m)m=v[i]}
    const y0=N-1;const flip=new ImageData(N,N);for(let y=0;y<N;y++)flip.data.set(img.data.subarray((y0-y)*N*4,(y0-y+1)*N*4),y*N*4);
    g.putImageData(flip,0,0);$('gsT').textContent=Math.round(t);$('gsMax').textContent=m.toFixed(2);};
  seed();if(reduce){for(let i=0;i<5000;i++)step();}draw();
  anims.push(()=>{if(!run)return;for(let i=0;i<spf&&t<5000;i++)step();if(t>=5000){run=false;$('gsPlay').textContent='Play';$('gsPlay').setAttribute('aria-pressed','false')}draw();});
  $('gsPlay').addEventListener('click',e=>{if(t>=5000)seed();run=!run;e.currentTarget.textContent=run?'Pause':'Play';e.currentTarget.setAttribute('aria-pressed',run)});
  $('gsReset').addEventListener('click',()=>{seed();run=true;$('gsPlay').textContent='Pause';$('gsPlay').setAttribute('aria-pressed','true');draw()});
  document.querySelectorAll('[data-gs]').forEach(bt=>bt.addEventListener('click',()=>{spf=+bt.dataset.gs;document.querySelectorAll('[data-gs]').forEach(o=>o.setAttribute('aria-pressed',o===bt))}));
}

/* hoop animation: freeze on the swish for reduced motion */
if(reduce)document.querySelectorAll('svg.hoopanim').forEach(s=>{try{s.pauseAnimations();s.setCurrentTime(2.0)}catch(e){}});

if(anims.length){const loop=now=>{for(const a of anims)a(now);requestAnimationFrame(loop)};requestAnimationFrame(loop);}
}
