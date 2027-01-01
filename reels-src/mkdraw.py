import re
s=open('shop.html').read();F=open('love.html').read()
css_i=s.index('*{box-sizing');fonts=s[:css_i];js=s.index('<script>')
lib=s[js:s.index('const FL=[')]
aw=''.join(re.findall(r'\.aw[^{]*\{[^}]*\}',F)).replace('#1c2f7c','#c4213f')
css='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#1c2f7c;color:#fff7ef;font-family:N,'DejaVu Sans',sans-serif;position:relative}
'''+aw+'''
.h{position:absolute;left:50px;right:50px;top:265px;text-align:center;font:700 92px/1.2 S,serif}
.st{position:absolute;left:0;right:0;top:430px;text-align:center;font-size:54px;font-weight:600;color:#ffd45e}
#a{position:absolute;left:0;top:640px;width:1080px;height:1080px;overflow:visible;transform-origin:50% 50%}
#pg{position:absolute;inset:0;background:#ffd45e;border-radius:60px;overflow:hidden;transform-origin:50% 50%}
#tag{position:absolute;left:190px;top:1420px;width:700px;background:#fff7ef;color:#7d0824;border-radius:26px;text-align:center;padding:36px 30px 34px}#tag p{font-size:44px;font-weight:600}#tag b{display:block;font:700 100px/1.25 S,serif;color:#c51c40}
.end{position:absolute;inset:0;background:#6a0c1c;text-align:center;padding:560px 70px 0}.end h2{font:700 108px/1.22 S,serif;text-wrap:balance}.end p{font-size:52px;line-height:1.45;margin-top:40px}.end b{display:inline-block;margin-top:64px;background:#fff7ef;color:#a5152f;border-radius:70px;padding:30px 62px 34px;font-size:50px;font-weight:800}
#sh{position:absolute;inset:0}'''
html='''</style><body><div class=h id=h1>აი, ასე ვხატავთ</div><div class=st id=s1>ჯერ ხაზი</div><div class=st id=s2>მერე ფერი</div><div class=st id=s3>ბოლოს სახელი და ფასი</div>
<svg id=a viewBox="0 0 1080 1080"><g id=lines></g><g id=art></g><g id=pen><path d="M0 0L14-44L40-18Z" fill="#fff7ef"/><path d="M14-44L150-180L176-154L40-18Z" fill="#c4213f"/><path d="M150-180L170-200L196-174L176-154Z" fill="#ffd45e"/><path d="M0 0L6-18L17-7Z" fill="#14205a"/></g></svg>
<div id=tag><p>გაზაფხულის თაიგული</p><b>80 ₾</b></div><div class=end id=en><h2>თქვენი პროდუქტიც დავხატოთ?</h2><p>რილსი მაღაზიისთვის. 60 ₾</p><b>ვიტრინა</b></div><div class=aw></div>
'''
j='''
const SV='http://www.w3.org/2000/svg';
// line layer: same art, blue fill and white outline
const AL=$('lines');AL.innerHTML=$('art').innerHTML.replace(/id=bow|id="bow"/g,'class=bw');
const GR=[...AL.children];GR.filter(g=>g.classList.contains('fl')).forEach((g,i)=>g.setAttribute('transform',`translate(${X+L[i][0]*S} ${Y+L[i][1]*S})`));
const SH=[];GR.forEach((g,gi)=>{const e=g.matches('path')?[g]:[...g.querySelectorAll('path,circle,ellipse')];e.forEach((p,k)=>{const nf=p.getAttribute('fill')==='none';p.setAttribute('fill',nf?'none':'#1c2f7c');p.setAttribute('stroke','#fff7ef');p.setAttribute('stroke-width',4);p.setAttribute('vector-effect','non-scaling-stroke');p.removeAttribute('opacity');p.setAttribute('stroke-linejoin','round');const len=p.getTotalLength();SH.push({p,gi,k,n:e.length,len})})});
const order=[...GR.keys()],N=GR.length,ST=i=>-.55+2.75*i/N,DU=.5;
const C=[...$('art').children];C.filter(g=>g.classList.contains('fl')).forEach((g,i)=>{g.setAttribute('transform',`translate(${X+L[i][0]*S} ${Y+L[i][1]*S})`)});
// colour arrives flower by flower through growing circles
const defs=document.createElementNS(SV,'defs');$('a').prepend(defs);
const cen=C.map((g,i)=>{const b=g.getBBox();const f=g.classList.contains('fl')?[...$('art').querySelectorAll('.fl')].indexOf(g):-1;return f>=0?[X+L[f][0]*S,Y+L[f][1]*S,150]:[b.x+b.width/2,b.y+b.height/2,Math.hypot(b.width,b.height)/2+20]});
C.forEach((g,i)=>{const c=document.createElementNS(SV,'clipPath');c.id='c'+i;c.innerHTML=`<circle cx="${cen[i][0]}" cy="${cen[i][1]}" r="0"/>`;defs.append(c);const w=document.createElementNS(SV,'g');w.setAttribute('clip-path',`url(#c${i})`);g.replaceWith(w);w.append(g)});
const CC=[...defs.querySelectorAll('circle')];
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),Q=(t,a,d)=>cl((t-a)/d),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),back=x=>x<=0?0:1+2.9*Math.pow(x-1,3)+1.9*Math.pow(x-1,2);
const CT=i=>2.75+1.5*i/C.length;
window.draw=t=>{let tip=null;
SH.forEach(o=>{const a=ST(o.gi)+(.3*o.k/o.n),q=Q(t,a,DU*.6);o.p.style.visibility=q>0?'visible':'hidden';o.p.setAttribute('stroke-dasharray',q<1?`${o.len*q*6} ${o.len*6}`:'none');o.p.setAttribute('fill-opacity',q);if(q>0&&q<1)tip=[o,q]});
CC.forEach((c,i)=>c.setAttribute('r',cen[i][2]*1.05*out(Q(t,CT(i),.4))));
$('lines').style.opacity=1-Q(t,4.3,.3);
// pencil follows a smooth path over the flower that is being drawn or coloured
const pt=u=>{const f=Math.max(0,Math.min(N-1,u)),i=Math.floor(f),k=f-i,A=cen[i],B=cen[Math.min(N-1,i+1)];return[A[0]+(B[0]-A[0])*io(k),A[1]+(B[1]-A[1])*io(k)]};
const col=t>2.6,u=col?(t-2.75)/1.5*N:(t+.55)/2.75*N-.2,[px,py]=pt(u),w=t*17;
$('pen').setAttribute('transform',`translate(${px+Math.sin(w)*55} ${py+Math.cos(w*1.13)*45}) rotate(${Math.sin(w)*5}) translate(${Q(t,4.35,.5)*900} ${-Q(t,4.35,.5)*600}) scale(1.25)`);
const m=io(Q(t,4.6,.55));$('a').style.transform=`translateY(${-130*m}px) scale(${1-.17*m}) rotate(${t>4.4?Math.sin((t-4.4)*3.14)*1.3:0}deg)`;

const sw=(e,a,b)=>{const p=Q(t,a,.25);$(e).style.opacity=t>=a&&t<b?1:0;$(e).style.transform=`translateY(${(1-out(p))*26}px)`};sw('s1',-1,2.6);sw('s2',2.6,4.6);sw('s3',4.6,9);
const g=Q(t,5.2,.45),q=t-5.2;$('tag').style.opacity=Q(t,5.2,.08);$('tag').style.transform=`scale(${.3+.7*back(g)}) rotate(${q>0?7*Math.exp(-q*2.4)*Math.cos(q*8):0}deg)`;
$('en').style.transform=`translateY(${(1-io(Q(t,7.3,.55)))*100}%)`;};draw(0)</script>'''
open('draw.html','w').write(fonts+css+html+lib+j)
