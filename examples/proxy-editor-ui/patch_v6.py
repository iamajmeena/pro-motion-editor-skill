"""v6 patch: points 1-3 (face box only first ~2 s, rubber motion, varied entry sides). Run once on comp.html."""
s = open('comp.html', encoding='utf-8').read()
def rep(a, b):
    global s
    assert a in s, a[:90]
    s = s.replace(a, b, 1)

rep("const FBW=[[0.35,2.66,'AJAY · 4K'],[3.45,8.2,'TRACKING...'],[20.4,25.25,'AJAY · PROXY'],[33.05,35.85,'AJAY · 4K'],[37.1,44.25,'AJAY · EDIT'],[45.1,99,'AJAY · 4K']];",
    "const FBW=[[0.3,2.2,'AJAY · 4K']];")

rubber = r'''
// ───────── rubber motion: elements fly in from a side (L/R/T/B), from the camera (Z) or pop (P); spring overshoot,
//           stretch along the travel while fast, squash across it, jelly wobble after landing ─────────
function el(t,a,from='P',dist=300){if(t<a)return null;const u=t-a,z=.36,w=15,p=OM.spring(u,z,w),v=OM.springVel(u,z,w);
  const D={L:[-1,0],R:[1,0],T:[0,-1],B:[0,1]}[from];let dx=0,dy=0,sx=1,sy=1,blur=0;const st=Math.min(.42,Math.abs(v)*.028),j=Math.exp(-u*6.5)*Math.sin(u*26)*.07;
  if(D){dx=D[0]*(1-p)*dist;dy=D[1]*(1-p)*dist;if(D[0]){sx=1+st;sy=1-st*.55;}else{sy=1+st;sx=1-st*.55;}}
  else if(from==='Z'){const k=1+(1-p)*1.6;sx=sy=k;blur=Math.max(0,(1-Math.min(1,p))*16);}
  else{sx=sy=Math.max(.02,p);}
  sx*=1+j;sy*=1-j;return {dx,dy,sx,sy,blur,o:Math.min(1,u*12)};}
function withEl(t,a,from,cx,cy,fn,dist){const e=el(t,a,from,dist);if(!e)return;g.save();g.globalAlpha*=e.o;if(e.blur>.5)g.filter=`blur(${e.blur.toFixed(1)}px)`;g.translate(cx+e.dx,cy+e.dy);g.scale(e.sx,e.sy);g.translate(-cx,-cy);fn();g.restore();}
'''
rep("// ───────── type ─────────", rubber + "\n// ───────── type ─────────")

rep("""  const s=sp(t,a,.5,22);let dx=0,dy=0,sc=1,rot=0;if(from==='pop'){sc=.3+.7*s;}else if(from==='drop'){dy=-(1-s)*160;rot=(1-s)*.25;}else if(from==='slideL'){dx=-(1-s)*320;}else if(from==='slideR'){dx=(1-s)*320;}
  dig(t,a,.32,{x:x-w/2+dx,y:y-h/2+dy,w,h},()=>{g.save();g.globalAlpha*=o;g.translate(x+dx,y+dy);g.rotate(rot);g.scale(sc,sc);g.shadowColor='rgba(0,0,0,.25)';g.shadowBlur=16;g.shadowOffsetY=6;g.fillStyle=fill;g.beginPath();g.roundRect(-w/2,-h/2,w,h,h/2);g.fill();
    g.shadowColor='transparent';g.fillStyle=col;g.textAlign='center';g.fillText(label,0,size*.36);g.restore();});return w;}""",
"""  const dir={pop:'P',drop:'T',slideL:'L',slideR:'R',up:'B',zoom:'Z'}[from]||from;
  dig(t,a,.32,{x:x-w/2,y:y-h/2,w,h},()=>withEl(t,a,dir,x,y,()=>{g.save();g.globalAlpha*=o;g.translate(x,y);g.shadowColor='rgba(0,0,0,.25)';g.shadowBlur=16;g.shadowOffsetY=6;g.fillStyle=fill;g.beginPath();g.roundRect(-w/2,-h/2,w,h,h/2);g.fill();
    g.shadowColor='transparent';g.fillStyle=col;g.textAlign='center';F(600,size,'Mono');g.fillText(label,0,size*.36);g.restore();},360));return w;}""")

rep("""  if(mode==='flip'){const k=sp(t,a,.62,14),ang=(1-k)*1.35;g.translate(830,y+65);g.transform(Math.cos(ang),Math.sin(ang)*.18,0,1,0,0);g.translate(-830+(1-Math.min(1,k))*120,-(y+65));}
  else{const k=sp(t,a,.5,15);g.translate(150,y);g.rotate((1-k)*-.22);g.translate(-150-(1-k)*120,-y-(1-k)*260);}""",
"""  const e=el(t,a,mode==='flip'?'R':'T',mode==='flip'?820:520);if(e){g.translate(490+e.dx,y+65+e.dy);if(mode==='flip'){const ang=(1-Math.min(1,OM.spring(t-a,.5,12)))*1.1;g.transform(Math.cos(ang),Math.sin(ang)*.16,0,1,0,0);}else g.rotate((1-Math.min(1,OM.spring(t-a,.45,12)))*-.18);g.scale(e.sx,e.sy);g.translate(-490,-(y+65));}""")

rep("function toolbar(t,o){if(o<=0)return;const a=t<30?3.0:36.3,dx=(1-sp(t,a,.6,16))*-150;",
    "function toolbar(t,o){if(o<=0)return;const a=t<30?3.0:36.3,ee=el(t,a,'L',170)||{dx:-170},dx=ee.dx;")
rep("['prev',(t>3.78&&t<8.28)||(t>39.65&&t<41)?'pause':'play','next'].forEach((k,i)=>{const s=sp(t,a+.08*i,.45,22);g.save();g.translate(0,-(1-s)*70);g.globalAlpha*=Math.min(1,s*3);icon(k,446+i*44,y,GR);g.restore();});",
    "['prev',(t>3.78&&t<8.28)||(t>39.65&&t<41)?'pause':'play','next'].forEach((k,i)=>withEl(t,a+.08*i,['T','B','T'][i],446+i*44,y,()=>icon(k,446+i*44,y,GR),90));")
rep("if(ro>0){const gw=130*Math.min(1,sp(t,ra,.6,18)),hot=", "if(ro>0){const gw=130,hot=")
rep("dig(t,ra,.35,{x:700,y:y-22,w:130,h:44},()=>{g.save();g.globalAlpha*=ro;", "dig(t,ra,.35,{x:700,y:y-22,w:130,h:44},()=>withEl(t,ra,'P',765,y,()=>{g.save();g.globalAlpha*=ro;")
rep("if(gw>100){F(700,20,'Mono');g.textAlign='center';g.fillStyle=GR;g.fillText('RENDER',765,y+7);}g.restore();});}",
    "F(700,20,'Mono');g.textAlign='center';g.fillStyle=GR;g.fillText('RENDER',765,y+7);g.restore();}));}")

rep("      const dy=-(1-sp(t,a,.45,20))*260;g.save();g.translate(cx+60,y+BAR.h/2+dy);g.scale(fl<.02?.02:fl,1);",
    "      const ee=el(t,a,['T','B','T'][i],260)||{dx:0,dy:0,sx:1,sy:1};g.save();g.translate(cx+60+ee.dx,y+BAR.h/2+ee.dy);g.scale((fl<.02?.02:fl)*ee.sx,ee.sy);")

rep("const hot=i===0&&t>=K(27),hov=(t>9.45+i*.8&&t<10.25+i*.8)||(i===0&&t>17.9&&t<18.4),sep=(1-k)*0,jy=t<8.9?(1-sp(t,8.3+i*.06,.4,26))*(i-1)*18:0;",
    "const hot=i===0&&t>=K(27),hov=(t>9.45+i*.8&&t<10.25+i*.8)||(i===0&&t>17.9&&t<18.4),je=el(t,8.3+i*.06,['L','B','R'][i],40)||{dx:0,dy:0,sx:1,sy:1};")
rep("g.save();if(i>0)g.globalAlpha*=1-.62*dimK;g.translate(0,jy);",
    "g.save();if(i>0)g.globalAlpha*=1-.62*dimK;if(t<9.6){g.translate(x+w/2+je.dx,BAR.y+BAR.h/2+je.dy);g.scale(je.sx,je.sy);g.translate(-(x+w/2),-(BAR.y+BAR.h/2));}")

rep("const o=1-sm(t,b,b+.25),s=sp(t,a,.55,20);const w=190,h=150,px=x-w/2,py=1286;",
    "const o=1-sm(t,b,b+.25),ee=el(t,a,'B',140)||{dx:0,dy:0,sx:1,sy:1};const w=190,h=150,px=x-w/2,py=1286;")
rep("g.save();g.globalAlpha*=o;g.translate(x,py+h);g.scale(.4+.6*s,.4+.6*s);g.translate(-x,-(py+h));",
    "g.save();g.globalAlpha*=o;g.translate(x+ee.dx,py+h+ee.dy);g.scale(ee.sx,ee.sy);g.translate(-x,-(py+h));")

rep("const q=sp(t,K(162),.5,18);", "")
rep("dig(t,K(162),.35,{x:480-w/2,y:1349,w,h:92},()=>{g.save();g.translate(480,1395);g.scale(.6+.4*q,.6+.4*q);g.fillStyle=LIME;g.beginPath();g.roundRect(-w/2,-46,w,92,46);g.fill();g.restore();});",
    "dig(t,K(162),.35,{x:480-w/2,y:1349,w,h:92},()=>withEl(t,K(162),'Z',480,1395,()=>{g.save();g.translate(480,1395);g.fillStyle=LIME;g.beginPath();g.roundRect(-w/2,-46,w,92,46);g.fill();g.restore();}));")

rep("pill('LAG · 9 FPS',480,1300,t,4.15,{fill:'#fff',col:RED,size:22,b:8.0,from:'drop'});", "pill('LAG · 9 FPS',480,1300,t,4.15,{fill:'#fff',col:RED,size:22,b:8.0,from:'B'});")
rep("pill('4K · FULL QUALITY',r.x+r.w-140,r.y+40,t,K(83),{size:22,b:32.2,from:'drop'});", "pill('4K · FULL QUALITY',r.x+r.w-140,r.y+40,t,K(83),{size:22,b:32.2,from:'Z'});")
rep("if(t>31.32)pill('ON',x,y-48,t,31.32,{size:18,from:'drop',b:32.15});", "if(t>31.32)pill('ON',x,y-48,t,31.32,{size:18,from:'B',b:32.15});")

rep("function CR(t){for(const [a,b,A,B] of SEG)if(t<b)return mix(A,B,U(t,a,b,E.quintInOut));return FULL;}",
    "const ELA=new Set([2.72,25.3,35.95]);              // these morphs land like rubber (overshoot + settle)\n"
    "function CR(t){for(const [a,b,A,B] of SEG)if(t<b){if(ELA.has(a))return mix(A,B,OM.spring(t-a,.42,11));return mix(A,B,U(t,a,b,E.quintInOut));}return FULL;}")
rep("const SEG=[[0,2.72,FULL,FULL],[2.72,3.32,FULL,WIN],[3.32,21.5,WIN,WIN],[21.5,22.1,WIN,WSM],[22.1,25.3,WSM,WSM],[25.3,25.9,WSM,WIN],[25.9,32.3,WIN,WIN],",
    "const SEG=[[0,2.72,FULL,FULL],[2.72,3.75,FULL,WIN],[3.75,21.5,WIN,WIN],[21.5,22.1,WIN,WSM],[22.1,25.3,WSM,WSM],[25.3,26.2,WSM,WIN],[26.2,32.3,WIN,WIN],")
rep("[32.95,35.95,FULL,FULL],[35.95,36.55,FULL,WIN],[36.55,44.35,WIN,WIN],", "[32.95,35.95,FULL,FULL],[35.95,36.9,FULL,WIN],[36.9,44.35,WIN,WIN],")

rep("  if(h.drag&&t>=h.drag[0]&&t<=h.drag[1])s*=.9;handGlyph(x,y,s,rot);}}",
    "  if(h.drag&&t>=h.drag[0]&&t<=h.drag[1])s*=.9;const spd=Math.min(.22,Math.abs(vx)*.00009);g.save();g.translate(x,y);g.scale(1+spd,1-spd*.5);g.translate(-x,-y);handGlyph(x,y,s,rot);g.restore();}}")

rep("if(!o.noflash&&(fl>.3||!settled)){g.save();g.shadowColor=LIME;g.shadowBlur=16;g.fillText(ch,x0,y);g.restore();}else g.fillText(ch,x0,y);x0+=ws[i];last=x0;}",
    "const kk=settled&&!o.noflash?1+.22*Math.exp(-u*9)*Math.cos(u*26):1;g.save();if(kk!==1){g.translate(x0+ws[i]/2,y-size*.35);g.scale(kk,kk);g.translate(-(x0+ws[i]/2),-(y-size*.35));}if(!o.noflash&&(fl>.3||!settled)){g.shadowColor=LIME;g.shadowBlur=16;}g.fillText(ch,x0,y);g.restore();x0+=ws[i];last=x0;}")

s = s.replace('<title>Part 12 · Proxy · v6 (pro-motion-editor)</title>', '<title>Part 12 · Proxy · v6 rubber (pro-motion-editor)</title>')
open('comp.html', 'w', encoding='utf-8').write(s)
print('patched')
