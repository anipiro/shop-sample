c=open('cake.html').read();fonts=c[:c.index('*{box-sizing')]
art=open('art.txt').read()
html=fonts+'''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#1c2f7c;color:#f3f6ff;font-family:N,sans-serif;position:relative}
.aw{position:absolute;inset:0 0 auto;height:200px;background:linear-gradient(90deg,#c4213f 50%,#fff7ef 50%) calc(50% + 45px) 0/180px 100%;-webkit-mask:linear-gradient(#000 0 0) 50% 0/100% calc(100% - 44px) no-repeat,radial-gradient(circle at 50% 0,#000 44.5px,#0000 45px) 50% 100%/90px 45px repeat-x}
.h{position:absolute;left:70px;right:70px;top:270px;text-align:center;font:700 92px/1.2 S,serif;text-wrap:balance}
#art{position:absolute;left:0;top:0;width:1080px;height:628px;transform-origin:50% 0;overflow:visible}
.ph{position:absolute;left:215px;top:560px;width:650px;height:1010px;border:16px solid #f3f6ff;border-radius:70px;background:#243a90;overflow:hidden;text-align:center;padding-top:470px}
.ph b{display:block;font:700 92px/1.12 S,serif}.ph i{display:block;font:400 40px/1.5 S,serif}.ph p{font-size:34px;margin-top:22px}
.btn{position:absolute;left:34px;right:34px;bottom:44px;background:#f3f6ff;color:#1c2f7c;border-radius:14px;font-weight:800;font-size:42px;line-height:1;padding:34px}
#rip{position:absolute;width:120px;height:120px;border-radius:50%;background:#c4213f;left:480px;top:1390px}
.msg{position:absolute;left:120px;right:160px;top:1345px;background:#fff;color:#121f57;border-radius:40px 40px 40px 8px;padding:38px 44px;font-size:42px;line-height:1.5;box-shadow:0 20px 60px rgb(5 10 45/.45);transform-origin:0 100%}.msg b{font-weight:800}
.end{position:absolute;inset:0;background:#121f57;color:#fff;text-align:center;padding:560px 80px 0}.end h2{font:700 108px/1.18 S,serif;text-wrap:balance}.end p{font-size:50px;line-height:1.45;margin-top:44px}.end b{display:inline-block;margin-top:70px;background:#fff7ef;color:#1c2f7c;border-radius:99px;padding:30px 60px;font-size:50px;font-weight:800}
</style><body><div class=h id=h1>მოსაწვევი, რომელიც თავისით იხატება</div><div class=h id=h2>და სტუმარმაც უკვე გიპასუხათ</div>
<div class=ph id=ph><b>თეკლა</b><i>და</i><b>სანდრო</b><p>შაბათი, 12 ივნისი</p><div class=btn id=bt>მოვდივარ</div></div>
<svg id=art viewBox="0 0 640 372">'''+art+'''</svg><div id=rip></div>
<div class=msg id=ms><b>გილოცავთ! მოვდივართ.</b><br>ვიქნებით ორნი: ნინო და გიო</div>
<div class=end id=en><h2>თქვენი მოსაწვევი ერთ ბმულში</h2><p>ქორწილი, ნათლობა, დაბადების დღე. 60&nbsp;₾-დან</p><b>ვიტრინა</b></div><div class=aw></div>
<script>const $=i=>document.getElementById(i),cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),Q=(t,a,d)=>cl((t-a)/d),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),back=x=>x<=0?0:Math.max(0,1+2.9*Math.pow(x-1,3)+1.9*Math.pow(x-1,2));
const K=[...$('art').children],A=[],NS='http://www.w3.org/2000/svg';
const wrap=e=>{const w=document.createElementNS(NS,'g');e.replaceWith(w);w.append(e);return w},org=e=>{const m=/translate\\(([-\\d.]+) ([-\\d.]+)/.exec(e.getAttribute('transform')||'');return[+m[1],+m[2]]};
const pop=(e,at,x,y)=>A.push(t=>{if(!pop.c.has(w))pop.c.add(w);const s=back(Q(t,at,.34));w.setAttribute('transform',`translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})`)},0)&&0;pop.c=new Set();
function P(e,at,x,y){const w=wrap(e);if(x==null)[x,y]=org(e);A.push(t=>{const s=back(Q(t,at,.34));w.setAttribute('transform',`translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})`)})}
function D(e,at,d){const L=e.getTotalLength();e.style.strokeDasharray=L+' '+(L+20);A.push(t=>{e.style.strokeDashoffset=L*(1-out(Q(t,at,d)));e.style.opacity=t>=at?1:0})}
// base + trunk
D(K[0],-.15,.65);
[3,7].forEach((g,si)=>{[...K[g].children].forEach((e,i)=>{const tier=Math.floor(i/5),k=i%5,at=.5+tier*.5;k?P(e,at+.1+k*.07):D(e,at,.35)})});
[[4,2],[8,2.125],[5,2.25],[9,2.375],[6,2.5],[10,2.625],[15,3]].forEach(([i,at])=>P(K[i],at));
[11,12,13,14].forEach((i,n)=>P(K[i],1.75+n*.06));
[[59,3.5],[60,3.56],[61,3.62],[62,3.68],[63,3.74],[64,3.8]].forEach(([i,at])=>P(K[i],at));
// birds hop in
[[16,-1,2.75],[17,1,3.25]].forEach(([i,dir,at])=>{const w=wrap(K[i]),cx=i==16?130:510;A.push(t=>{const p=Q(t,at-.45,.45),x=dir*330*(1-out(p)),y=-70*Math.abs(Math.sin(p*Math.PI*2))*(1-p*.4),q=t-at,sq=q>0?.1*Math.exp(-q*7)*Math.cos(q*22):0;const nod=t>4.1?0:2.5*Math.sin(Math.max(0,t-at)*6.28);w.setAttribute('opacity',p>0?1:0);w.setAttribute('transform',`translate(${x} ${y}) rotate(${q>0?nod*dir:0} ${cx} 350) translate(${cx} 356) scale(${1+sq} ${1-sq}) translate(${-cx} -356)`)})});
window.draw=t=>{A.forEach(f=>f(t));const m=io(Q(t,4.15,.6)),br=1+.008*Math.sin(t*6.283);
$('art').style.transform=`translateY(${840+(600-840)*m}px) scale(${(1+(.55-1)*m)*(t<4.15?br:1)})`;
$('h1').style.opacity=1-Q(t,4.1,.25);$('h1').style.transform=`scale(${1+.03*Math.sin(cl(t/.4)*3.14)})`;
$('h2').style.opacity=Q(t,4.55,.3);$('h2').style.transform=`translateY(${(1-out(Q(t,4.55,.4)))*50}px)`;
$('ph').style.transform=`translateY(${(1-out(Q(t,4.05,.7)))*1500}px)`;
const r=Q(t,5.35,.45);$('rip').style.opacity=r>0&&r<1?.35*(1-r):0;$('rip').style.transform=`scale(${.4+r*1.8})`;$('bt').style.transform=`scale(${1-.07*Math.sin(Q(t,5.3,.3)*3.14)})`;
$('ms').style.opacity=Q(t,5.75,.12);$('ms').style.transform=`scale(${back(Q(t,5.75,.4))})`;
$('en').style.transform=`translateY(${(1-io(Q(t,7.5,.55)))*100}%)`};draw(0)</script>'''
import re
html=re.sub(r"const pop=.*?new Set\(\);\n",'',html,flags=re.S)
open('invite.html','w').write(html)
