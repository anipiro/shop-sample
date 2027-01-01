import re
s=open('flowers.html').read()
css_i=s.index('*{box-sizing');body=s.index('</style>');js=s.index('<script>');fonts=s[:css_i]
lib=s[js:s.index('const L=[[')]
css='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#ffd45e;color:#7d0824;font-family:N,'DejaVu Sans',sans-serif;position:relative}
.h{position:absolute;left:70px;right:70px;top:235px;text-align:center;font:700 96px/1.2 S,serif;text-wrap:balance}
#h2{font-size:88px;left:20px;right:20px}.wd{position:absolute;left:0;right:0;top:490px;text-align:center}.wd span{display:inline-block;background:#c51c40;color:#fff7ef;font:700 82px/1 S,serif;padding:34px 60px 40px;border-radius:20px}
#art{position:absolute;left:0;top:0;width:1080px;height:1080px;transform-origin:50% 50%;overflow:visible}
#tag{position:absolute;left:250px;top:1385px;width:580px;background:#fff7ef;border-radius:26px;text-align:center;padding:44px 30px 40px;transform-origin:50% 0}#tag:before{content:"";position:absolute;left:50%;top:-74px;width:8px;height:84px;margin-left:-4px;background:#c51c40}#tag p{font-size:44px;line-height:1.3;font-weight:600}#tag b{display:block;font:700 112px/1.25 S,serif;color:#c51c40}
.end{position:absolute;inset:0;background:#c51c40;color:#fff7ef;text-align:center;padding:1010px 80px 0}.end h2{font:700 124px/1.2 S,serif}.end p{font-size:52px;line-height:1.4;margin-top:26px;font-weight:600}.end small{display:block;font-size:34px;margin-top:70px}
#mini{position:absolute;left:240px;top:330px;width:600px;height:600px;overflow:visible}'''
html='''</style><body><div class=h id=h1>თქვი ყვავილებით</div><div class=h id=h2>14 თებერვალს<br>სიტყვები ზედმეტია</div>
<svg id=art viewBox="0 0 1080 1080"></svg><div id=w></div>
<div id=tag><p>თაიგული „მიყვარხარ“</p><b>80 ₾</b></div>
<div class=end id=en><svg id=mini viewBox="60 60 960 960"></svg><h2>ვარდისფერი</h2><p>შეუკვეთეთ შეტყობინებით</p><small>ნიმუში: მაღაზია გამოგონილია</small></div>
'''
# keep the bouquet geometry of flowers.html, change which flowers and when
a=s[s.index('const L=[['):s.index('const FL=[')]
a=re.sub(r'K=\[.*?\],S=3.5',"K=[TU(TP,-12),TU(TY,12),TU(TP,0),DA,DA,DA,DA,RO(P),RO(W),RO(P),RO(P),RO(R,1.22),RO(R),RO(R)],S=3.5",a,flags=re.S)
a=a.replace('const L=[[-54,-74],[54,-74],[0,-112],[-29,-94],[31,-96],[-68,-38],[68,-38],[-23,-54],[25,-56],[-45,-12],[45,-12],[0,-18]]',
 "const RO=(c,k=1)=>r=>rose(0,0,r*k,c),TU=(c,d)=>r=>tulip(0,0,r*1.08,c,d),DA=r=>daisy(0,0,r*1.05),TT=[.5,.6,.7,1.25,1.32,1.39,1.46,2,2.08,2.16,2.24,2.75,2.87,2.99],L=[[-42,-98],[42,-98],[0,-118],[-70,-52],[70,-52],[-22,-86],[24,-86],[-48,-68],[48,-68],[-58,-16],[58,-16],[0,-46],[-30,-14],[30,-14]]")
assert 'TT=' in a and 'TU(TP' in a
j='''
const FL=[...document.querySelectorAll('#art .fl')],LF=[...document.querySelectorAll('#art .lf')];$('mini').innerHTML=$('art').innerHTML.replace(/id=bow/g,'').replace(/id="bow"/g,'');
[...$('mini').querySelectorAll('.fl')].forEach((g,i)=>g.setAttribute('transform',`translate(${X+L[i][0]*S} ${Y+L[i][1]*S})`));
const WD=[['გამარჯობა',.5],['გამიცინე',1.25],['მომენატრე',2],['მიყვარხარ',2.75]];$('w').innerHTML=WD.map(w=>`<div class=wd><span>${w[0]}</span></div>`).join('');const WE=[...document.querySelectorAll('.wd')];
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),Q=(t,a,d)=>cl((t-a)/d),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),back=x=>x<=0?0:1+2.9*Math.pow(x-1,3)+1.9*Math.pow(x-1,2);
const art=t=>{LF.forEach((g,i)=>{const s=out(Q(t,-.4+Math.abs(i-3)*.05,.6));g.setAttribute('transform',`translate(${X} ${Y+30}) scale(${s}) translate(${-X} ${-Y-30})`)});
FL.forEach((g,i)=>{const p=Q(t,TT[i],.34);g.setAttribute('transform',`translate(${X+L[i][0]*S} ${Y+L[i][1]*S-(1-out(p))*160}) rotate(${(1-out(p))*-60}) scale(${back(p)})`)});
$('bow').setAttribute('transform',`translate(540 800) scale(${back(Q(t,3.5,.35))}) translate(-540 -800)`)};
window.draw=t=>{art(t);const m=io(Q(t,4.1,.6)),A=$('art');A.style.transform=`translate(0px,${690+(455-690)*m}px) scale(${1-.16*m}) rotate(${Math.sin(t*3.14)*1.1}deg)`;
$('h1').style.opacity=1-Q(t,4.05,.25);$('h2').style.opacity=Q(t,4.45,.3);$('h2').style.transform=`translateY(${(1-out(Q(t,4.45,.4)))*50}px)`;
WE.forEach((e,i)=>{const a=WD[i][1],b=i<3?WD[i+1][1]-.04:4.05,p=Q(t,a,.3);e.style.opacity=t>=a&&t<b?1-Q(t,b-.1,.1):0;e.firstChild.style.transform=`rotate(${(1-out(p))*-8+[-2,2,-1.5,0][i]}deg) scale(${.4+.6*back(p)})`});
const g=back(Q(t,5.3,.45)),o=Q(t,5.3,.1),q=t-5.3;$('tag').style.opacity=o;$('tag').style.transform=`scale(${.3+.7*g}) rotate(${q>0?9*Math.exp(-q*2.2)*Math.cos(q*8):0}deg)`;
$('en').style.transform=`translateY(${(1-io(Q(t,7.5,.55)))*100}%)`;const b=back(Q(t,7.9,.45));$('mini').style.transform=`scale(${b})`;};draw(0)</script>'''
open('shop.html','w').write(fonts+css+html+lib+a+j)
