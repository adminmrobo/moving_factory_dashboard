/* ============ 실험대 엔진: 작은 matplotlib 흉내(캔버스) + 카드별 실험 + 재생기 ============
   페이지가 먼저 정해 둘 것: window.LAB_CARDS(카드 목록), window.ASSET_BASE(그림 경로 앞부분), window.onLabDone(card, msg)(선택)
   필요한 요소 id: cv, play, step, rew, fslider, fnum, ctrls, readout, (mission, mistag, mistext, misimg 는 없어도 됨) */
(function(){
"use strict";
var $=function(id){ return document.getElementById(id); };
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); }
function el(tag,cls,html){ var e=document.createElement(tag); if(cls) e.className=cls; if(html!=null) e.innerHTML=html; return e; }
var TAU=Math.PI*2, BASE=window.ASSET_BASE||"";
var CV=$("cv"), G=CV.getContext("2d"), W=800, H=380;
function sizeCanvas(ratio){
  var w=Math.max(300,CV.parentNode.clientWidth-20), dpr=Math.min(2,window.devicePixelRatio||1);
  W=w; H=Math.round(w*ratio); if(W<560) H=Math.round(w*Math.min(ratio*1.4,1.1));
  CV.width=Math.round(W*dpr); CV.height=Math.round(H*dpr); CV.style.height=H+"px"; G.setTransform(dpr,0,0,dpr,0,0);
}
var FONT='"Gothic A1","Apple SD Gothic Neo","Malgun Gothic",sans-serif', MONO='"Nanum Gothic Coding",Consolas,monospace';
function niceStep(r,n){ var raw=r/(n||5),p=Math.pow(10,Math.floor(Math.log10(raw))),m=raw/p; return (m<=1?1:m<=2?2:m<=2.5?2.5:m<=5?5:10)*p; }
function fmtT(v,st){ var d=st>=1?0:Math.min(3,Math.ceil(-Math.log10(st))); return (Math.abs(v)<1e-12?0:v).toFixed(d).replace("-","−"); }
function autoTicks(a,b,n){ var st=niceStep(b-a,n||5),t=[],v=Math.ceil(a/st-1e-9)*st; for(;v<=b+1e-9;v+=st) t.push([+v.toFixed(10),fmtT(v,st)]); return t; }
var PI_TICKS=[[0,"0"],[Math.PI/2,"π/2"],[Math.PI,"π"],[1.5*Math.PI,"3π/2"],[TAU,"2π"]];
function Ax(x,y,w,h,o){ this.x=x; this.y=y; this.w=w; this.h=h; this.o=o||{}; this.xl=this.o.xlim||[0,1]; this.yl=this.o.ylim||[0,1]; }
Ax.prototype.sx=function(v){ return this.x+(v-this.xl[0])/(this.xl[1]-this.xl[0])*this.w; };
Ax.prototype.sy=function(v){ return this.y+this.h-(v-this.yl[0])/(this.yl[1]-this.yl[0])*this.h; };
Ax.prototype.frame=function(){
  var o=this.o,g=G,self=this;
  if(!o.nofill){ g.fillStyle=o.bg||"#fff"; g.fillRect(this.x,this.y,this.w,this.h); }
  g.font="11px "+FONT; g.fillStyle="#333"; g.strokeStyle="#333"; g.lineWidth=1;
  var xt=o.xticks||autoTicks(this.xl[0],this.xl[1],o.nx||5), yt=o.yticks||autoTicks(this.yl[0],this.yl[1],o.ny||4);
  if(!o.noticks){
    g.textAlign="center"; g.textBaseline="top";
    xt.forEach(function(t){ var X=self.sx(t[0]); if(X<self.x-1||X>self.x+self.w+1) return; g.beginPath(); g.moveTo(X,self.y+self.h); g.lineTo(X,self.y+self.h+4); g.stroke(); g.fillText(t[1],X,self.y+self.h+6); });
    if(!o.noy){ g.textAlign="right"; g.textBaseline="middle";
      yt.forEach(function(t){ var Y=self.sy(t[0]); if(Y<self.y-1||Y>self.y+self.h+1) return; g.beginPath(); g.moveTo(self.x,Y); g.lineTo(self.x-4,Y); g.stroke(); g.fillText(t[1],self.x-6,Y); }); }
  }
  if(o.zero){ g.save(); g.setLineDash([4,4]); g.strokeStyle="#9aa5b1"; var Z=this.sy(0); g.beginPath(); g.moveTo(this.x,Z); g.lineTo(this.x+this.w,Z); g.stroke(); g.restore(); }
  g.strokeStyle=o.edge||"#222"; g.lineWidth=o.edgew||1.1; g.strokeRect(this.x+.5,this.y+.5,this.w,this.h);
  if(o.title){ g.font="600 12.5px "+FONT; g.fillStyle="#1C2620"; g.textAlign="center"; g.textBaseline="bottom"; g.fillText(o.title,this.x+this.w/2,this.y-6); }
  if(o.xlabel){ g.font="12px "+FONT; g.fillStyle="#333"; g.textAlign="center"; g.textBaseline="top"; g.fillText(o.xlabel,this.x+this.w/2,this.y+this.h+21); }
  if(o.ylabel){ g.save(); g.translate(this.x-44,this.y+this.h/2); g.rotate(-Math.PI/2); g.font="12px "+FONT; g.fillStyle="#333"; g.textAlign="center"; g.textBaseline="middle"; g.fillText(o.ylabel,0,0); g.restore(); }
};
Ax.prototype.clip=function(fn){ G.save(); G.beginPath(); G.rect(this.x,this.y,this.w,this.h); G.clip(); fn.call(this); G.restore(); };
Ax.prototype.line=function(xs,ys,st){
  st=st||{}; var self=this;
  this.clip(function(){
    G.strokeStyle=st.c||"#0b7a86"; G.lineWidth=st.lw||2; G.globalAlpha=st.a==null?1:st.a; G.setLineDash(st.dash||[]); G.lineJoin="round";
    G.beginPath(); var pen=false;
    for(var i=0;i<xs.length;i++){ var v=ys[i]; if(v==null||isNaN(v)){ pen=false; continue; } var X=self.sx(xs[i]),Y=self.sy(v); if(pen) G.lineTo(X,Y); else { G.moveTo(X,Y); pen=true; } }
    G.stroke(); G.globalAlpha=1; G.setLineDash([]);
  });
};
Ax.prototype.dots=function(xs,ys,st){ st=st||{}; var self=this; this.clip(function(){ G.fillStyle=st.c||"#c93030"; for(var i=0;i<xs.length;i++){ if(ys[i]==null) continue; G.beginPath(); G.arc(self.sx(xs[i]),self.sy(ys[i]),st.r||5,0,TAU); G.fill(); } }); };
Ax.prototype.rect=function(x0,y0,x1,y1,c){ G.fillStyle=c; var X=this.sx(x0),Y=this.sy(y1); G.fillRect(X,Y,this.sx(x1)-X,this.sy(y0)-Y); };
Ax.prototype.text=function(fx,fy,s,st){ st=st||{}; G.font=(st.w||"")+" "+(st.size||13)+"px "+(st.mono?MONO:FONT); G.fillStyle=st.c||"#1C2620"; G.textAlign=st.align||"left"; G.textBaseline=st.base||"top"; var X=this.x+fx*this.w,Y=this.y+(1-fy)*this.h; String(s).split("\n").forEach(function(l,i){ G.fillText(l,X,Y+i*(st.lh||(st.size||13)*1.35)); }); };
Ax.prototype.hline=function(y,st){ st=st||{}; this.line([this.xl[0],this.xl[1]],[y,y],{c:st.c||"#c93030",lw:st.lw||1.2,dash:st.dash||[6,4]}); };
var CW=[[59,76,192],[98,130,234],[141,176,254],[184,208,249],[221,221,221],[245,196,173],[244,154,123],[222,96,77],[180,4,38]];
function coolwarm(t){ t=Math.max(0,Math.min(1,t)); var p=t*(CW.length-1),i=Math.min(CW.length-2,Math.floor(p)),f=p-i,a=CW[i],b=CW[i+1]; return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,a[2]+(b[2]-a[2])*f]; }
var OFF=document.createElement("canvas"), OG=OFF.getContext("2d");
Ax.prototype.image=function(n,fn,vmin,vmax){
  OFF.width=n; OFF.height=n; var im=OG.createImageData(n,n);
  for(var r=0;r<n;r++) for(var c=0;c<n;c++){ var v=fn(c/(n-1),r/(n-1)),col=coolwarm((v-vmin)/(vmax-vmin)),k=((n-1-r)*n+c)*4; im.data[k]=col[0]; im.data[k+1]=col[1]; im.data[k+2]=col[2]; im.data[k+3]=255; }
  OG.putImageData(im,0,0); G.imageSmoothingEnabled=true; G.drawImage(OFF,this.x,this.y,this.w,this.h);
};
function tag(x,y,s,c){ G.font="700 12px "+FONT; var w=G.measureText(s).width+14; G.fillStyle=c; G.beginPath(); if(G.roundRect) G.roundRect(x,y,w,22,6); else G.rect(x,y,w,22); G.fill(); G.fillStyle="#fff"; G.textAlign="left"; G.textBaseline="middle"; G.fillText(s,x+7,y+11); return w; }
function clear(){ G.fillStyle="#fff"; G.fillRect(0,0,W,H); }
function lin(a,b,n,end){ var r=[],d=end===false?n:n-1; for(var i=0;i<n;i++) r.push(a+(b-a)*i/d); return r; }
function f2(v,d){ return (+v).toFixed(d==null?2:d); }
function R(k,v,cls){ return '<span class="k">'+k+'</span> <span class="'+(cls||"v")+'">'+v+'</span>'; }
function sep(){ return " &nbsp;·&nbsp; "; }
var IMGS={}; function img(src){ if(!IMGS[src]){ var im=new Image(); im.onload=function(){ if(window.LabEngine) LabEngine.render(); }; im.src=BASE+src; IMGS[src]=im; } return IMGS[src]; }
function drawImg(src,x,y,h){ var im=img(src); if(!im.complete||!im.naturalWidth){ G.strokeStyle="#cfd6d2"; G.strokeRect(x,y,h*.8,h); return h*.8; } var w=im.naturalWidth*h/im.naturalHeight; G.drawImage(im,x,y,w,h); return w; }
var X200=lin(0,TAU,200), KX=lin(0,60,240);
function sinArr(xs,ph,amp){ amp=amp==null?1:amp; return xs.map(function(x){ return amp*Math.sin(x-ph); }); }
function kiln(peak,fuel){ fuel=fuel==null?1:fuel; return KX.map(function(x){ return 200+1250*fuel*Math.exp(-Math.pow((x-peak)/10,2)); }); }
function DATA(){ return (window.LAB_CARDS[STATE.idx]||{}).data||{}; }

var LABS={};
/* 1 · 진동 센서 + 헤어 플립북 */
LABS.repeat={ratio:.6,
  controls:[{k:"delta",t:"range",label:"Δ (한 장면에 밀기)",min:.05,max:.6,step:.01,v:+(TAU/40).toFixed(4),fmt:function(v){return f2(v,2)+" rad";}}],
  frames:function(s){ return Math.max(2,Math.ceil(TAU/s.delta-1e-9)); }, interval:function(){ return 50; },
  draw:function(s,f){
    clear(); var top=H*.56, ax=new Ax(56,26,W-84,top-50,{xlim:[0,TAU],ylim:[-1.2,1.2],xticks:PI_TICKS,yticks:[[-1,"−1"],[0,"0"],[1,"1"]],zero:true,title:"Conveyor vibration sensor   y = sin(x − k·Δ)   k = "+f});
    ax.frame(); ax.line(X200,sinArr(X200,f*s.delta),{c:"#0b7a86",lw:2.6});
    var y0=top+18, h=H-y0-10, n=20;
    G.font="600 12px "+FONT; G.fillStyle="#1C2620"; G.textAlign="left"; G.textBaseline="top"; G.fillText("플립북: 하루의 머리 모양 20장 (장면 = 그림 한 장)",56,y0-2);
    var x=56; for(var j=-2;j<=2;j++){ var k=((f+j)%n+n)%n, hh=h-30; G.globalAlpha=j===0?1:.35; var w=drawImg("assets/hair/H"+(k<10?"0":"")+k+".webp",x,y0+24,hh); G.globalAlpha=1;
      if(j===0){ G.strokeStyle="#0b7a86"; G.lineWidth=3; G.strokeRect(x-3,y0+21,w+6,hh+6); }
      G.font=(j===0?"700 ":"")+"11px "+MONO; G.fillStyle=j===0?"#0b7a86":"#9aa5b1"; G.textAlign="center"; G.fillText("Frame "+k,x+w/2,y0+24+hh+2); x+=w+18; }
  },
  readout:function(s,f){ return R("frame k",f)+sep()+R("y =","sin(x − "+f+"×"+f2(s.delta,2)+")")+sep()+R("한 바퀴 =",this.frames(s)+" 장면")+sep()+R("그래프 틀",1+" 개"); },
  check:function(s){ return s.delta>=.3; },
  doneMsg:function(s){ return "Δ = "+f2(s.delta,2)+" 이면 "+this.frames(s)+" 장면 만에 한 바퀴. 크게 밀면 빨라지지만 뚝뚝 끊겨 보여요."; }
};
/* 2 · 킬른 온도 무대 */
LABS.scene={ratio:.52,
  controls:[{k:"hl",t:"select",label:"가리키기",opts:[["none","없음"],["fig","Figure (극장)"],["ax","Axes (무대)"],["line","Line2D (배우)"]],v:"none"},
            {k:"fixed",t:"toggle",label:"범위 고정 (ylim 0~1600)",v:true},
            {k:"fuel",t:"range",label:"연료량",min:.3,max:1.2,step:.05,v:1,fmt:function(v){return f2(v,2);}}],
  frames:function(){ return 120; }, interval:function(){ return 40; },
  amp:function(s,f){ return s.fuel*(0.75+0.25*Math.sin(TAU*f/120)); },
  ylim:function(s,f){ if(s.fixed) return [0,1600]; var m=200+1250*this.amp(s,f); return [150,m*1.05]; },
  draw:function(s,f,rt){
    clear(); var yl=this.ylim(s,f), ax=new Ax(76,28,W-104,H-72,{xlim:[0,60],ylim:yl,ny:4,xlabel:"kiln position (m)",ylabel:"temperature (C)"});
    ax.frame(); var y=kiln(45,this.amp(s,f)); ax.line(KX,y,{c:"#c2410c",lw:2.8});
    if(!s.fixed) rt.sawUnfixed=rt.sawUnfixed||rt.playing;
    if(s.hl==="fig"){ G.strokeStyle="#D98E22"; G.lineWidth=4; G.strokeRect(4,4,W-8,H-8); tag(12,8,"Figure — 극장 전체(캔버스)","#D98E22"); }
    if(s.hl==="ax"){ G.strokeStyle="#0b7a86"; G.lineWidth=4; G.strokeRect(ax.x-2,ax.y-2,ax.w+4,ax.h+4); tag(ax.x+8,ax.y+8,"Axes — 눈금이 있는 무대","#0b7a86"); }
    if(s.hl==="line"){ var X=ax.sx(30),Y=ax.sy(y[120]); G.strokeStyle="#c93030"; G.lineWidth=2; G.beginPath(); G.moveTo(X,Y); G.lineTo(X-60,Y-40); G.stroke(); tag(Math.max(ax.x+4,X-250),Y-62,"Line2D — 움직일 배우 (line)","#c93030"); }
  },
  readout:function(s,f){ var yl=this.ylim(s,f), mx=200+1250*this.amp(s,f); return R("최고 온도",Math.round(mx)+" ℃")+sep()+R("ylim =","("+Math.round(yl[0])+", "+Math.round(yl[1])+")",s.fixed?"v":"r")+sep()+R("범위",s.fixed?"고정 — 눈금 그대로":"자동 — 장면마다 다시 맞춤",s.fixed?"v":"r"); },
  check:function(s,f,rt){ return rt.sawUnfixed&&s.fixed; },
  doneMsg:function(){ return "자동 범위에서는 눈금이 장면마다 바뀌었고, 고정하니 멈췄어요. 움직이는 그래프는 범위부터 정해요."; }
};
/* 3 · 뜨거운 자리 update */
LABS.update={ratio:.5,
  controls:[{k:"mode",t:"select",label:"update 안에서",opts:[["set","line.set_ydata (옳음)"],["plot","매번 ax.plot (잘못)"]],v:"set"}],
  frames:function(){ return 120; }, interval:function(){ return 33; },
  reset:function(s,rt){ rt.pile=[]; },
  onTick:function(s,f,rt){ if(s.mode==="plot"){ rt.pile=rt.pile||[]; rt.pile.push(45+6*Math.sin(TAU*f/120)); } },
  draw:function(s,f,rt){
    clear(); var ax=new Ax(76,24,W-104,H-66,{xlim:[0,60],ylim:[0,1600],ny:4,xlabel:"kiln position (m)",ylabel:"temperature (C)"}), pk=45+6*Math.sin(TAU*f/120);
    ax.frame(); ax.rect(39,0,51,1600,"rgba(194,65,12,.06)");
    if(s.mode==="plot") (rt.pile||[]).forEach(function(p){ ax.line(KX,kiln(p),{c:"#c93030",a:.14,lw:1.1}); });
    ax.line(KX,kiln(pk),{c:"#c2410c",lw:2.8}); ax.line([pk,pk],[0,1450],{c:"#c2410c",lw:1,dash:[3,3]});
    ax.text(.985,.97,"hot zone "+f2(pk,1)+" m",{align:"right",c:"#c2410c",w:"700",mono:true});
  },
  readout:function(s,f,rt){ var n=s.mode==="plot"?(rt.pile||[]).length+1:1; return R("frame",f)+sep()+R("뜨거운 자리 = 45 + 6·sin(2π·"+f+"/120) =",f2(45+6*Math.sin(TAU*f/120),1)+" m")+sep()+R("선 개수",n,n>1?"r":"v")+(n>1?' <span class="r">(계속 쌓여요)</span>':""); },
  check:function(s,f,rt){ return s.mode==="plot"&&(rt.pile||[]).length>=90; },
  doneMsg:function(s,f,rt){ return "3초 만에 선이 "+((rt.pile||[]).length+1)+"개. set_ydata 로 고치면 언제나 1개예요."; }
};
/* 4 · 포장 라인 FuncAnimation */
LABS.funcanim={ratio:.56,
  controls:[{k:"frames",t:"range",label:"frames",min:30,max:240,step:10,v:240,fmt:function(v){return v;}},
            {k:"interval",t:"range",label:"interval",min:10,max:200,step:1,v:33,fmt:function(v){return v+" ms";}},
            {k:"blit",t:"toggle",label:"blit=True",v:true},
            {k:"kill",t:"button",label:"ani 버리기",cls:"warn"},{k:"revive",t:"button",label:"ani = FuncAnimation(…) 다시 담기"}],
  frames:function(s){ return s.frames; }, interval:function(s){ return s.interval; },
  onButton:function(k,s,rt){ if(k==="kill"){ rt.killed=true; rt.everKilled=true; } if(k==="revive") rt.killed=false; },
  packed:function(f){ var n=0; for(var b=0;b<8;b++) n+=Math.floor((b*1.5+f*.05)/12); return n; },
  draw:function(s,f,rt){
    clear(); var top=H*.6, ax=new Ax(40,30,W-68,top-56,{xlim:[0,12],ylim:[-1,1.6],noy:true,xlabel:"line position (m)",title:"Packing line"});
    ax.frame(); ax.rect(0,-.12,12,.12,"#777");
    for(var b=0;b<8;b++){ var x=(b*1.5+f*.05)%12; ax.rect(x-.35,.12,x+.35,.82,"#d98e22"); G.strokeStyle="#8a5212"; G.lineWidth=1; var X=ax.sx(x-.35),Y=ax.sy(.82); G.strokeRect(X,Y,ax.sx(x+.35)-X,ax.sy(.12)-Y); }
    ax.text(.02,.95,"packed: "+this.packed(f),{size:14,w:"700",mono:true});
    if(rt.playing&&!rt.killed){ G.save(); G.setLineDash([5,4]); G.strokeStyle="#D98E22"; G.lineWidth=2; if(s.blit) G.strokeRect(ax.x+3,ax.y+3,ax.w-6,ax.h-6); else G.strokeRect(3,3,W-6,top-6); G.restore();
      tag(s.blit?ax.x+ax.w-200:W-240,s.blit?ax.y+8:8,s.blit?"blit: 바뀐 것만 다시 그림":"blit 끔: 전부 다시 그림","#D98E22"); }
    if(rt.killed){ G.fillStyle="rgba(255,255,255,.72)"; G.fillRect(ax.x,ax.y,ax.w,ax.h); tag(ax.x+ax.w/2-120,ax.y+ax.h/2-11,"멈춤 — ani 를 아무도 안 잡고 있어요","#c93030"); }
    var n=s.frames, y0=top+18, bw=(W-80)/n;
    G.font="600 12px "+FONT; G.fillStyle="#1C2620"; G.textAlign="left"; G.textBaseline="top"; G.fillText("장면 띠 (0 … "+(n-1)+")",52,y0);
    for(var i=0;i<n;i++){ G.fillStyle=i===f?"#c93030":(i<f?"#e7c08c":"#E6ECEA"); G.fillRect(52+i*bw,y0+22,Math.max(1,bw-(bw>3?1:0)),26); }
    G.font="11px "+MONO; G.fillStyle="#c93030"; G.textAlign="center"; G.fillText("frame "+f,Math.min(W-60,Math.max(80,52+f*bw)),y0+52);
  },
  readout:function(s,f,rt){ return R("요청 fps = 1000/"+s.interval+" =",f2(1000/s.interval,1))+sep()+R("실제 fps",rt.killed?"0":(rt.fps?f2(rt.fps,0):"—"),rt.killed?"r":"v")+sep()+R("한 바퀴",f2(s.frames*s.interval/1000,2)+" 초")+sep()+R("ani",rt.killed?"없음 (멈춤)":"붙잡혀 있음",rt.killed?"r":"v"); },
  check:function(s,f,rt){ return s.interval>=100&&rt.everKilled; },
  doneMsg:function(s){ return "interval "+s.interval+" ms → 1초에 "+f2(1000/s.interval,1)+" 장면 요청. 그리고 ani 를 버리니 멈췄어요. 변수에 꼭 담아요."; },
  stopped:function(s,f,rt){ return rt.killed; }
};
/* 5 · 로봇 팔 한 바퀴 */
LABS.loop={ratio:.56,
  controls:[{k:"fps",t:"range",label:"fps",min:10,max:60,step:1,v:30,fmt:function(v){return v;}},
            {k:"N",t:"range",label:"N (장면 수)",min:60,max:240,step:10,v:120,fmt:function(v){return v;}},
            {k:"end",t:"toggle",label:"끝점 포함 (linspace)",v:false,cls:"bad"}],
  frames:function(s){ return s.N; }, interval:function(s){ return 1000/s.fps; },
  phase:function(s,f){ return s.end?TAU*f/(s.N-1):TAU*f/s.N; },
  onTick:function(s,f,rt){ if(s.end&&f===s.N-1) rt.sawEnd=true; },
  draw:function(s,f){
    clear(); var top=H*.66, r=Math.min(top-74,180)/2, cx=60+r, cy=36+r, ph=this.phase(s,f);
    G.font="600 12.5px "+FONT; G.fillStyle="#1C2620"; G.textAlign="center"; G.textBaseline="bottom"; G.fillText("Robot arm motor",cx,30);
    G.strokeStyle="#0b4f57"; G.lineWidth=2; G.fillStyle="#E6F3F5"; G.beginPath(); G.arc(cx,cy,r,0,TAU); G.fill(); G.stroke();
    var dx=cx+r*Math.cos(-ph), dy=cy+r*Math.sin(-ph); G.strokeStyle="#1C2620"; G.lineWidth=6; G.lineCap="round"; G.beginPath(); G.moveTo(cx,cy); G.lineTo(dx,dy); G.stroke(); G.lineCap="butt";
    G.fillStyle="#555"; G.beginPath(); G.arc(cx,cy,8,0,TAU); G.fill(); G.fillStyle="#c93030"; G.beginPath(); G.arc(dx,dy,8,0,TAU); G.fill();
    G.font="12px "+FONT; G.fillStyle="#333"; G.textBaseline="middle"; G.textAlign="left"; G.fillText("0° ≡ 360°",cx+r+8,cy); G.textAlign="center"; G.fillText(f2(ph*180/Math.PI,1)+"°",cx,cy+r+14);
    var ax=new Ax(cx+r+96,36,W-(cx+r+96)-24,top-70,{xlim:[0,TAU],ylim:[-1.2,1.2],xticks:PI_TICKS,yticks:[[-1,"−1"],[0,"0"],[1,"1"]],title:"Position sensor  sin(x − phase["+f+"])"});
    ax.frame(); ax.line(X200,sinArr(X200,ph),{c:"#0b7a86",lw:2.6});
    var n=s.N, y0=top+8, bw=(W-80)/n;
    G.font="600 12px "+FONT; G.fillStyle="#1C2620"; G.textAlign="left"; G.textBaseline="top"; G.fillText(n+" 장면 띠",52,y0);
    for(var i=0;i<n;i++){ var dup=s.end&&(i===0||i===n-1); G.fillStyle=i===f?"#0b7a86":(dup?"#F4B9B1":"#E6ECEA"); G.fillRect(52+i*bw,y0+20,Math.max(1,bw-1),24); }
    if(s.end){ G.font="700 11px "+FONT; G.fillStyle="#c93030"; G.textAlign="right"; G.fillText("마지막 칸 = 첫 칸과 같은 그림 (360° = 0°)",W-28,y0+48); }
  },
  readout:function(s,f){ var last=s.end?360:360*(s.N-1)/s.N; return R("영상 길이 N/fps =",f2(s.N/s.fps,2)+" 초")+sep()+R("t = "+f+"/"+s.fps+" =",f2(f/s.fps,3)+" s")+sep()+R("마지막 각도",f2(last,1)+"°",s.end?"r":"v")+sep()+R("장면 간격",f2(1000/s.fps,1)+" ms"); },
  check:function(s,f,rt){ return rt.sawEnd; },
  doneMsg:function(){ return "끝점을 넣으니 마지막(360°)과 첫 장면(0°)이 같은 그림이라 한 번 멈칫해요. arange(N)/N 으로 끝점을 빼요."; }
};
/* 6 · 생선 길과 꼬리 */
LABS.trail={ratio:.56,
  controls:[{k:"tail",t:"select",label:"꼬리",opts:[["all","처음부터 전부"],["20","최근 20칸"],["0","없음"]],v:"all"},
            {k:"bin",t:"select",label:"목적지 칸",opts:[["A","A 칸"],["B","B 칸 (코드와 같음)"],["C","C 칸"]],v:"B"},
            {k:"eq",t:"toggle",label:"비율 같게 (aspect='equal')",v:true}],
  frames:function(){ return 120; }, interval:function(){ return 33; },
  onTick:function(s,f,rt){ if(s.tail==="20"&&!s.eq) rt.ok=true; },
  BINS:{A:[3.2,4.6],B:[6.8,8.2],C:[8.3,9.0]},
  path:function(s){ var stop={A:2.4,B:6,C:6}[s.bin], b=this.BINS[s.bin], end=(b[0]+b[1])/2, px=[],py=[];
    for(var i=0;i<120;i++){ var t=i/119; if(t<0.6){ px.push(t/0.6*stop); py.push(2); } else { var u=(t-0.6)/0.4; px.push(stop+u*(end-stop)); py.push(2-u*u*2); } } return [px,py]; },
  draw:function(s,f){
    clear(); var ax, w=W-80, h=H-62, xr=[0,9], yr=[-.6,3];
    if(s.eq){ var sc=Math.min(w/9,h/3.6); ax=new Ax(56+(w-sc*9)/2,24,sc*9,sc*3.6,{xlim:xr,ylim:yr,nx:9,ny:4,title:"Fish sorting line"}); }
    else ax=new Ax(56,24,w,h,{xlim:xr,ylim:yr,nx:9,ny:4,title:"Fish sorting line"});
    ax.frame(); ax.rect(0,1.88,{A:2.4,B:6,C:6}[s.bin],2.12,"rgba(120,120,120,.5)");
    var BB=this.BINS; ["A","B","C"].forEach(function(k){ var b=BB[k]; ax.rect(b[0],-.5,b[1],.1,k===s.bin?"#9cc3f5":"#e3eefb"); ax.text(((b[0]+b[1])/2)/9,(-.2+.6)/3.6,k,{align:"center",base:"middle",w:"700"}); });
    var p=this.path(s), lo=s.tail==="all"?0:(s.tail==="20"?Math.max(0,f-19):f);
    ax.line(p[0],p[1],{c:"#1f6fd6",lw:1,dash:[4,5],a:.4});
    if(s.tail!=="0") ax.line(p[0].slice(lo,f+1),p[1].slice(lo,f+1),{c:"#1f6fd6",lw:3});
    ax.dots([p[0][f]],[p[1][f]],{c:"#f28c28",r:9});
  },
  readout:function(s,f){ var p=this.path(s); return R("frame",f)+sep()+R("fish.set_data(","["+f2(p[0][f],2)+"], ["+f2(p[1][f],2)+"])")+sep()+R("꼬리",s.tail==="all"?(f+1)+" 점":(s.tail==="20"?Math.min(20,f+1)+" 점":"0"))+sep()+R("모양",s.eq?"제 모양":"가로로 늘어남",s.eq?"v":"r"); },
  check:function(s,f,rt){ return rt.ok; },
  doneMsg:function(){ return "꼬리 길이는 자르는 범위로 정해지고, 비율을 풀면 미끄럼틀이 가로로 늘어나요. 길·궤도 그림은 aspect='equal' 이 기본!"; }
};
/* 7 · 생선 무게 + 등급 글자 */
LABS.multi={ratio:.5,
  controls:[{k:"blit",t:"toggle",label:"blit=True",v:true},{k:"drop",t:"toggle",label:"return 에서 label 빼기",v:false,cls:"bad"}],
  frames:function(){ return (DATA().w||[]).length||40; }, interval:function(){ return 180; },
  reset:function(s,rt){ rt.shown=""; },
  grade:function(k){ return k>=1.2?"L":(k>=.7?"M":"S"); },
  onTick:function(s,f,rt){ if(s.blit&&s.drop) rt.froze=true; if(rt.froze&&!s.drop) rt.ok=true; },
  draw:function(s,f,rt){
    clear(); var w=DATA().w; if(!w) return; var self=this;
    var ax=new Ax(64,26,W*.62,H-70,{xlim:[0,40],ylim:[0,2],nx:8,ny:4,xlabel:"fish #",ylabel:"weight (kg)",title:"Fish grading scale"});
    ax.frame(); ax.hline(1.2,{c:"#c93030"}); ax.hline(.7,{c:"#d98e22"});
    var xs=[],ys=[]; for(var i=0;i<=f;i++){ xs.push(i); ys.push(w[i]); } ax.line(xs,ys,{c:"#1f6fd6",lw:1.6}); ax.dots(xs,ys,{c:"#1f6fd6",r:3});
    if(!(s.blit&&s.drop)) rt.shown="fish "+f+": "+w[f]+" kg -> grade "+this.grade(w[f]);
    ax.text(.02,.95,rt.shown||"",{c:"#c93030",size:14,w:"700",mono:true});
    var bx=ax.x+ax.w+34, bw=W-bx-20, cnt={S:0,M:0,L:0}; for(i=0;i<=f;i++) cnt[self.grade(w[i])]++;
    G.fillStyle="#EEF4FD"; G.strokeStyle="#1f6fd6"; G.lineWidth=2; G.beginPath(); if(G.roundRect) G.roundRect(bx,26,bw,110,12); else G.rect(bx,26,bw,110); G.fill(); G.stroke();
    G.fillStyle="#1C2620"; G.font="700 13px "+FONT; G.textAlign="center"; G.textBaseline="top"; G.fillText("지금 저울 위 (실제)",bx+bw/2,34);
    G.fillStyle="#1f6fd6"; G.font="800 44px "+MONO; G.fillText(this.grade(w[f]),bx+bw/2,56); G.font="12px "+MONO; G.fillStyle="#56625B"; G.fillText(w[f]+" kg",bx+bw/2,108);
    var cols={S:"#9cc3f5",M:"#1f6fd6",L:"#0b3d91"}, by=160, bh=H-by-30, mx=24;
    ["S","M","L"].forEach(function(g,j){ var x=bx+12+j*(bw-24)/3, ww=(bw-24)/3-10, hh=bh*cnt[g]/mx; G.fillStyle=cols[g]; G.fillRect(x,by+bh-hh,ww,hh); G.fillStyle="#1C2620"; G.font="700 12px "+FONT; G.fillText(g+" "+cnt[g],x+ww/2,by+bh+4); });
  },
  readout:function(s,f,rt){ var frozen=s.blit&&s.drop; return R("return",frozen?"line,":"line, label")+sep()+R("글자",rt.shown||"(빈 글자)",frozen?"r":"v")+(frozen?' <span class="r">— 명단에 없는 배우는 다시 그려지지 않아요</span>':""); },
  check:function(s,f,rt){ return rt.ok; },
  doneMsg:function(){ return "label 을 return 에서 빼자 등급 글자가 얼었고, 다시 넣자 살아났어요. blit 은 돌려받은 배우만 다시 그려요."; }
};
/* 8 · 가마 겉면 열화상 */
LABS.field={ratio:.6,
  controls:[{k:"speed",t:"range",label:"회전 속도 (0.1 i)",min:.03,max:.3,step:.01,v:.1,fmt:function(v){return f2(v,2);}},
            {k:"amp",t:"range",label:"열기 세기",min:.2,max:1,step:.05,v:1,fmt:function(v){return f2(v,2);}},
            {k:"fixed",t:"toggle",label:"색 범위 고정 (150~350 ℃)",v:true}],
  frames:function(s){ return Math.round(TAU/s.speed); }, interval:function(){ return 50; },
  draw:function(s,f){
    clear(); var size=H-66, ax=new Ax(Math.max(80,(W-size)/2-40),28,size*1.15,size,{xlim:[0,60],ylim:[0,360],nx:6,yticks:[[0,"0"],[90,"90"],[180,"180"],[270,"270"],[360,"360"]],nofill:true,xlabel:"kiln length (m)",ylabel:"around (deg)",title:"Kiln shell thermal camera   i = "+f});
    var sh=s.speed*f, A=s.amp, lo=250-100*A, hi=250+100*A, vmin=s.fixed?150:lo, vmax=s.fixed?350:hi;
    ax.image(60,function(u,v){ return 250+100*A*Math.sin(u*TAU-sh)*Math.cos(v*TAU); },vmin,vmax); ax.frame();
    var cx=ax.x+ax.w+22, ch=ax.h*.8, cy=ax.y+ax.h*.1;
    for(var k=0;k<ch;k++){ var c=coolwarm(1-k/ch); G.fillStyle="rgb("+c.map(Math.round).join(",")+")"; G.fillRect(cx,cy+k,16,1.5); }
    G.strokeStyle="#222"; G.lineWidth=1; G.strokeRect(cx,cy,16,ch);
    G.font="11px "+MONO; G.fillStyle="#333"; G.textAlign="left"; G.textBaseline="middle";
    G.fillText(Math.round(vmax)+" ℃",cx+22,cy); G.fillText(Math.round((vmin+vmax)/2)+" ℃",cx+22,cy+ch/2); G.fillText(Math.round(vmin)+" ℃",cx+22,cy+ch);
    G.fillStyle="#1C2620"; G.font="800 15px "+FONT; G.textAlign="center"; G.fillText("돌아가는 방향 →",ax.x+ax.w/2,ax.y+ax.h/2);
  },
  readout:function(s){ var lo=250-100*s.amp, hi=250+100*s.amp; return R("겉면 온도",Math.round(lo)+" ~ "+Math.round(hi)+" ℃")+sep()+R("색 눈금",s.fixed?"150 ~ 350 ℃ (고정)":Math.round(lo)+" ~ "+Math.round(hi)+" ℃ (자동)",s.fixed?"v":"r")+sep()+R("한 바퀴",this.frames(s)+" 장면"); },
  check:function(s){ return !s.fixed&&s.amp<=.35; },
  doneMsg:function(s){ return "열기를 "+f2(s.amp,2)+" 까지 낮춰 온도 차이가 "+Math.round(200*s.amp)+" ℃ 로 줄었는데, 자동 눈금이 그 범위를 새로 잡아서 색은 똑같이 진해요. 비교하려면 vmin·vmax 고정!"; }
};
/* 9 · 생산일보 저장 */
var ACT=[95,118,125,110,80,122,128,119];
LABS.save={ratio:.5,useTime:true,
  controls:[{k:"frames",t:"range",label:"frames",min:60,max:240,step:10,v:120,fmt:function(v){return v;}},
            {k:"interval",t:"range",label:"interval (화면)",min:10,max:200,step:1,v:33,fmt:function(v){return v+" ms";}},
            {k:"fps",t:"range",label:"저장 fps (파일)",min:5,max:60,step:1,v:30,fmt:function(v){return v;}}],
  frames:function(s){ return s.frames; }, interval:function(s){ return s.interval; },
  draw:function(s,f,rt){
    clear(); var t=rt.time||0, n=s.frames, f2_=Math.floor(t/(1000/s.fps))%n, gap=40, w=(W-60-24-gap)/2, h=H-104;
    [[f,"화면 재생 (interval "+s.interval+" ms)","#0b7a86"],[f2_,"저장 파일 (fps "+s.fps+")","#7a3fd6"]].forEach(function(p,j){
      var ax=new Ax(60+j*(w+gap),34,w,h,{xlim:[.4,8.6],ylim:[0,150],xticks:[1,2,3,4,5,6,7,8].map(function(k){return [k,String(k)];}),ny:3,title:p[1]});
      ax.frame(); ax.hline(120,{c:"#c93030"});
      var fr=p[0]*120/n; for(var k=0;k<8;k++){ var hh=ACT[k]*Math.max(0,Math.min(1,(fr-k*15)/15)); ax.rect(k+1-.35,0,k+1+.35,hh,p[2]); }
      ax.text(.97,.95,"Frame "+(p[0]+1)+"/"+n,{align:"right",c:p[2],w:"700",size:12});
      var pb=ax.y+ax.h+28; G.fillStyle="#E6ECEA"; G.fillRect(ax.x,pb,ax.w,8); G.fillStyle=p[2]; G.fillRect(ax.x,pb,ax.w*(p[0]+1)/n,8);
    });
  },
  readout:function(s){ return R("파일 길이 = "+s.frames+" ÷ "+s.fps+" =",f2(s.frames/s.fps,2)+" 초")+sep()+R("화면 한 바퀴 = "+s.frames+" × "+s.interval+" ms =",f2(s.frames*s.interval/1000,2)+" 초")+sep()+R("실제 report.gif",this.gifkb||"—"); },
  check:function(s){ return s.fps===15; },
  doneMsg:function(s){ return "fps 15 → 파일은 "+f2(s.frames/15,1)+"초. interval 을 아무리 바꿔도 파일 속 속도는 저장 fps 가 정해요."; }
};
/* 10 · 고장 다섯 가지 */
LABS.fix={ratio:.5,
  controls:[{k:"p1",t:"toggle",label:"① ani 안 담음",v:false,cls:"bad"},{k:"p2",t:"toggle",label:"② 매번 ax.plot",v:false,cls:"bad"},
            {k:"p3",t:"toggle",label:"③ return 빠뜨림",v:false,cls:"bad"},{k:"p4",t:"toggle",label:"④ 범위 안 고정",v:false,cls:"bad"},
            {k:"p5",t:"toggle",label:"⑤ Colab 정지 그림",v:false,cls:"bad"},{k:"fixall",t:"button",label:"모두 고치기"}],
  frames:function(){ return 63; }, interval:function(){ return 45; },
  onButton:function(k,s,rt,setv){ if(k==="fixall") ["p1","p2","p3","p4","p5"].forEach(function(p){ setv(p,false); }); },
  reset:function(s,rt){ rt.pile=[]; rt.seen={}; },
  onTick:function(s,f,rt){ rt.seen=rt.seen||{}; ["p1","p2","p3","p4","p5"].forEach(function(p){ if(s[p]) rt.seen[p]=1; }); if(s.p2&&!s.p1&&!s.p5){ rt.pile=rt.pile||[]; rt.pile.push(f); if(rt.pile.length>80) rt.pile.shift(); } if(!s.p2) rt.pile=[]; },
  draw:function(s,f,rt){
    clear(); var ff=(s.p1||s.p5)?0:f, amp=s.p4?(0.6+0.5*Math.sin(TAU*f/63)):1, yl=s.p4?[-amp*1.05,amp*1.05]:[-1.2,1.2];
    var ax=new Ax(56,26,W*.58,H-66,{xlim:[0,6],ylim:yl,nx:3,ny:4,xlabel:"time",title:"Vibration sensor (control room)"}); ax.frame();
    var xs=lin(0,6,200);
    if(!s.p1){
      if(s.p2) (rt.pile||[]).forEach(function(k){ ax.line(xs,sinArr(xs,0.1*k,amp),{c:"#c93030",a:.16,lw:1.2}); });
      if(s.p3){ var half=xs.filter(function(x){return x<=3;}),rest=xs.filter(function(x){return x>=3;}); ax.line(half,sinArr(half,0.1*ff,amp),{c:"#0b7a86",lw:2.4}); ax.line(rest,sinArr(rest,0,amp),{c:"#9aa5b1",lw:1.6,dash:[6,5]}); }
      else ax.line(xs,sinArr(xs,0.1*ff,amp),{c:"#0b7a86",lw:2.4});
    }
    if(s.p5) tag(ax.x+8,ax.y+8,"정지 그림 1장 (PNG)","#7a3fd6");
    var lx=ax.x+ax.w+30, names=["① 화면이 하얗거나 멈춤","② 선이 쌓임","③ 일부만 바뀜","④ 축이 흔들림","⑤ 한 장면만 보임"];
    G.font="700 13px "+FONT; G.fillStyle="#1C2620"; G.textAlign="left"; G.textBaseline="middle"; G.fillText("고장 신호등",lx,ax.y+6);
    names.forEach(function(nm,i){ var on=s["p"+(i+1)],y=ax.y+34+i*((ax.h-30)/5); G.fillStyle=on?"#c93030":"#2e9e5b"; G.beginPath(); G.arc(lx+8,y,8,0,TAU); G.fill(); G.fillStyle=on?"#A3271B":"#17633A"; G.font=(on?"700 ":"")+"13px "+FONT; G.fillText(nm,lx+24,y); });
  },
  readout:function(s,f,rt){ var on=["p1","p2","p3","p4","p5"].filter(function(p){return s[p];}).length, seen=Object.keys(rt.seen||{}).length; return R("켜진 고장",on+" / 5",on?"r":"v")+sep()+R("겪어 본 고장",seen+" / 5")+sep()+R("선 개수",s.p2?(rt.pile||[]).length+1:1,s.p2?"r":"v"); },
  check:function(s,f,rt){ return Object.keys(rt.seen||{}).length===5&&!s.p1&&!s.p2&&!s.p3&&!s.p4&&!s.p5; },
  doneMsg:function(){ return "다섯 고장을 모두 겪어 보고 다섯 개 다 초록불! ani 담기 · set_data · 전부 return · 범위 고정 · to_jshtml."; }
};
/* 11 · 네 공장 관제실 */
LABS.control={ratio:.68,
  controls:[{k:"speed",t:"select",label:"속도",opts:[["200","느리게 (200 ms)"],["80","보통 (80 ms)"],["30","빠르게 (30 ms)"]],v:"80"}],
  frames:function(){ return (DATA().vib||[]).length||120; }, interval:function(s){ return +s.speed; },
  clock:function(i){ return (10+Math.floor(i/60))+":"+("0"+(i%60)).slice(-2); },
  draw:function(s,i){
    clear(); var d=DATA(); if(!d.vib) return; var gx=60,gy=28,gw=(W-gx-30-56)/2,gh=(H-gy-38-46)/2;
    var lo=Math.max(0,i-29), al=d.vib[i]>1, a1=new Ax(gx,gy,gw,gh,{xlim:[0,30],ylim:[-1.5,2.2],ny:4,title:"Smart factory: vibration",edge:al?"#c93030":"#222",edgew:al?3:1.1,bg:al?"#FFF4F2":"#fff"});
    a1.frame(); a1.hline(1,{c:"#c93030"}); var xs=[],ys=[]; for(var k=lo;k<=i;k++){ xs.push(k-lo); ys.push(d.vib[k]); } a1.line(xs,ys,{c:"#0b7a86",lw:1.8});
    if(al) a1.text(.03,.95,"ALARM: vibration > 1.0",{c:"#c93030",w:"700",size:12});
    var a2=new Ax(gx+gw+56,gy,gw,gh,{xlim:[0,120],ylim:[1380,1520],ny:4,title:"Cement: kiln outlet temp (C)"}); a2.frame(); a2.hline(1450,{c:"#9aa5b1",dash:[2,4]});
    xs=[];ys=[]; for(k=0;k<=i;k++){ xs.push(k); ys.push(d.kiln[k]); } a2.line(xs,ys,{c:"#c2410c",lw:1.6});
    var y2=gy+gh+46, top=Math.max.apply(null,d.fish[d.fish.length-1])*1.15, a3=new Ax(gx,y2,gw,gh,{xlim:[0,3],ylim:[0,top],ny:4,xticks:[[.5,"S"],[1.5,"M"],[2.5,"L"]],title:"Fish sorting: count by grade"});
    a3.frame(); ["#9cc3f5","#1f6fd6","#0b3d91"].forEach(function(c,j){ var h=d.fish[i][j]; a3.rect(j+.15,0,j+.85,h,c); G.fillStyle="#1C2620"; G.font="11px "+MONO; G.textAlign="center"; G.textBaseline="bottom"; G.fillText(h,a3.sx(j+.5),a3.sy(h)-2); });
    var a4=new Ax(gx+gw+56,y2,gw,gh,{xlim:[0,120],ylim:[0,Math.max(d.prod[119],d.plan[119])*1.1],ny:4,title:"Packing line: cumulative units"});
    a4.frame(); a4.line(d.plan.map(function(v,k){return k;}),d.plan,{c:"#c93030",lw:1,dash:[6,4]}); xs=[];ys=[]; for(k=0;k<=i;k++){ xs.push(k); ys.push(d.prod[k]); } a4.line(xs,ys,{c:"#7a3fd6",lw:2});
    a4.text(.03,.95,"actual "+d.prod[i]+" / plan "+d.plan[i],{size:11,mono:true});
  },
  readout:function(s,i){ var d=DATA(); if(!d.vib) return ""; var al=d.vib[i]>1; return R("시각",this.clock(i))+sep()+R("진동",f2(d.vib[i],2),al?"r":"v")+(al?' <span class="r">경보!</span>':"")+sep()+R("가마",Math.round(d.kiln[i])+" ℃")+sep()+R("생선 S/M/L",d.fish[i].join("/"))+sep()+R("생산",d.prod[i]+" / "+d.plan[i]); },
  check:function(s,i,rt){ return rt.everPlayed&&!rt.playing&&DATA().vib&&DATA().vib[i]>1; },
  doneMsg:function(s,i){ return this.clock(i)+" ("+i+"분) 에서 경보를 잡았어요. 진동 "+f2(DATA().vib[i],2)+" — 정비 담당에게 알려야 할 순간이에요."; }
};

/* ============ 재생기 ============ */
var STATE={idx:0}, RT={}, S={}, L=null, last=0, acc=0, fpsWin=[];
function nF(){ return L.frames(S); }
function setFrame(f){ RT.f=((f%nF())+nF())%nF(); $("fslider").max=nF()-1; $("fslider").value=RT.f; $("fnum").textContent=RT.f; }
function render(){ if(!L) return; L.draw(S,RT.f,RT); $("readout").innerHTML=L.readout(S,RT.f,RT); evalMission(); }
function tick(now){
  requestAnimationFrame(tick); if(!RT.playing) return;
  var dt=now-last; last=now; if(dt>250) dt=250; RT.time=(RT.time||0)+dt;
  if(L.stopped&&L.stopped(S,RT.f,RT)){ RT.fps=0; render(); return; }
  acc+=dt; var iv=L.interval(S), st=false;
  while(acc>=iv){ acc-=iv; setFrame(RT.f+1); if(L.onTick) L.onTick(S,RT.f,RT); fpsWin.push(now); st=true; }
  while(fpsWin.length&&now-fpsWin[0]>1000) fpsWin.shift(); RT.fps=fpsWin.length;
  if(st||L.useTime) render();
}
function play(on){ RT.playing=on==null?!RT.playing:on; if(RT.playing){ RT.everPlayed=true; last=performance.now(); acc=0; } $("play").textContent=RT.playing?"❚❚ 멈춤":"▶ 재생"; render(); }
function setv(k,v){ S[k]=v; var b=$("c_"+k); if(b) b.setAttribute("aria-pressed",v?"true":"false"); }
function buildControls(){
  var box=$("ctrls"); box.innerHTML="";
  L.controls.forEach(function(c){
    if(c.t==="range"){ var w=el("div","ctl"),id="c_"+c.k; w.innerHTML='<label for="'+id+'">'+esc(c.label)+'</label>';
      var inp=el("input"); inp.type="range"; inp.id=id; inp.min=c.min; inp.max=c.max; inp.step=c.step; inp.value=S[c.k];
      var out=el("output"); out.textContent=c.fmt(S[c.k]);
      inp.addEventListener("input",function(){ S[c.k]=+inp.value; out.textContent=c.fmt(S[c.k]); setFrame(Math.min(RT.f,nF()-1)); render(); });
      w.appendChild(inp); w.appendChild(out); box.appendChild(w);
    } else if(c.t==="toggle"){ var b=el("button","tg"+(c.cls?" "+c.cls:""),"<i></i>"+esc(c.label)); b.type="button"; b.id="c_"+c.k; b.setAttribute("aria-pressed",S[c.k]?"true":"false");
      b.addEventListener("click",function(){ S[c.k]=!S[c.k]; b.setAttribute("aria-pressed",S[c.k]?"true":"false"); if(L.onTick&&!RT.playing) L.onTick(S,RT.f,RT); render(); }); box.appendChild(b);
    } else if(c.t==="select"){ var w2=el("div","ctl"); w2.innerHTML='<label for="c_'+c.k+'">'+esc(c.label)+'</label>';
      var sel=el("select"); sel.id="c_"+c.k; c.opts.forEach(function(o){ var op=el("option",null,esc(o[1])); op.value=o[0]; sel.appendChild(op); }); sel.value=S[c.k];
      sel.addEventListener("change",function(){ S[c.k]=sel.value; if(L.reset&&c.k==="mode") L.reset(S,RT); if(L.onTick&&!RT.playing) L.onTick(S,RT.f,RT); render(); }); w2.appendChild(sel); box.appendChild(w2);
    } else if(c.t==="button"){ var bt=el("button","btn"+(c.cls?" "+c.cls:""),esc(c.label)); bt.type="button";
      bt.addEventListener("click",function(){ if(L.onButton) L.onButton(c.k,S,RT,setv); render(); }); box.appendChild(bt); }
  });
}
function evalMission(){
  var c=window.LAB_CARDS[STATE.idx], m=$("mission"); if(!m) return;
  if(!RT.done&&L.check(S,RT.f,RT)){ RT.done=true; RT.msg=L.doneMsg(S,RT.f,RT); if(window.onLabDone) window.onLabDone(c,RT.msg); }
  var g=/시아/.test(c.mission)?"sia":"moa";
  if(RT.done){ m.classList.add("done"); $("mistag").textContent="성공"; $("mistext").textContent=RT.msg; if($("misimg")) $("misimg").src=BASE+"assets/chars/"+(g==="sia"?"sia_proud":"moa_cheer")+".webp"; }
  else { m.classList.remove("done"); $("mistag").textContent="해 보기"; $("mistext").textContent=c.mission; if($("misimg")) $("misimg").src=BASE+"assets/chars/"+(g==="sia"?"sia_think":"moa_report")+".webp"; }
}
function openLab(i){
  var c=window.LAB_CARDS[i]; STATE.idx=i; L=LABS[c.lab]; S={}; RT={f:0,playing:false};
  L.controls.forEach(function(k){ if(k.v!==undefined) S[k.k]=k.v; }); if(L.reset) L.reset(S,RT);
  if(c.lab==="save"){ var m=/report\.gif:\s*(\d+)\s*KB/.exec(c.output||""); L.gifkb=m?m[1]+" KB":"—"; }
  buildControls(); sizeCanvas(L.ratio); setFrame(0); play(false);
}
$("play").addEventListener("click",function(){ play(); });
$("step").addEventListener("click",function(){ play(false); setFrame(RT.f+1); if(L.onTick) L.onTick(S,RT.f,RT); render(); });
$("rew").addEventListener("click",function(){ play(false); RT.time=0; setFrame(0); if(L.reset) L.reset(S,RT); render(); });
$("fslider").addEventListener("input",function(){ play(false); setFrame(+this.value); RT.time=RT.f*L.interval(S); render(); });
document.addEventListener("keydown",function(e){ if(/input|select|textarea|button/i.test(e.target.tagName)) return; if(e.key===" "){ e.preventDefault(); play(); } });
var rt0; window.addEventListener("resize",function(){ clearTimeout(rt0); rt0=setTimeout(function(){ if(L){ sizeCanvas(L.ratio); render(); } },120); });
requestAnimationFrame(tick);
window.LabEngine={open:openLab,render:render,play:play};
})();
