import math
h=open('invite.html').read()
def R(a,b,n=1):
    global h
    assert a in h,a[:60];h=h.replace(a,b)
R('background:#1c2f7c;color:#f3f6ff;font-family','background:#a3152f;color:#fff4ea;font-family')
R('#c4213f 50%,#fff7ef 50%','#1c2f7c 50%,#fff7ef 50%')
R('border:16px solid #f3f6ff;border-radius:70px;background:#243a90','border:16px solid #fff4ea;border-radius:70px;background:#8d1027')
R('padding-top:470px','padding-top:44px');R('font:700 92px/1.12 S,serif','font:700 74px/1.15 S,serif')
R('background:#f3f6ff;color:#1c2f7c;border-radius:14px','background:#fff4ea;color:#a3152f;border-radius:14px')
R('background:#c4213f;left:480px;top:1390px','background:#1c2f7c;left:480px;top:1390px');R('color:#121f57;border-radius:40px','color:#5d0c1b;border-radius:40px')
R('.end{position:absolute;inset:0;background:#121f57','.end{position:absolute;inset:0;background:#6d0c1d');R('color:#1c2f7c;border-radius:99px','color:#a3152f;border-radius:99px')
R('მოსაწვევი, რომელიც თავისით იხატება','საჩუქარი, რომელიც თავისით იხსნება');R('და სტუმარმაც უკვე გიპასუხათ','და პასუხიც უკვე მოვიდა')
a=h.index('<b>თეკლა');b=h.index('<div class=btn');h=h[:a]+'<b>ნიტა,<br>ეს შენთვისაა</b>'+h[b:];R('id=bt>მოვდივარ','id=bt>რა თქმა უნდა')
R('<b>გილოცავთ! მოვდივართ.</b><br>ვიქნებით ორნი: ნინო და გიო','<b>რა თქმა უნდა, მოვდივარ!</b><br>14 თებერვალს, 19:00&#8209;ზე')
R('თქვენი მოსაწვევი ერთ ბმულში','უთხარით სიყვარული ერთი ბმულით');R('ქორწილი, ნათლობა, დაბადების დღე. 60&nbsp;₾-დან','სიყვარულის გვერდი 14&nbsp;თებერვლისთვის. 30&nbsp;₾')
R('width:1080px;height:628px;transform-origin:50% 0','width:1080px;height:1080px;transform-origin:50% 50%')
a=h.index('<svg id=art');b=h.index('<div id=rip>')
C='#fff4ea';W=250
dots=''.join(f'<circle cx="{540+368*math.cos(i*math.pi/30):.1f}" cy="{560+368*math.sin(i*math.pi/30):.1f}" r="6" fill="#c4213f"/>' for i in range(60))
sd='<path d="M34 0C54 0 68 16 68 38C68 58 50 72 34 85C18 72 0 58 0 38C0 16 14 0 34 0Z"'
pts=[(540+212*math.cos(math.radians(d)),560+212*math.sin(math.radians(d)),i*60) for i,d in enumerate(range(-90,270,60))]+[(540,560,0)]
seeds=''.join(f'<g id=s{i} data-p="{x:.1f},{y:.1f},{r}"><g transform="scale(2.35) translate(-34 -42)">{sd} fill="#c4213f"/><ellipse cx="22" cy="24" rx="7" ry="11" fill="#fff" opacity=".4" transform="rotate(25 22 24)"/></g><g id=o{i}><g transform="scale(2.35) translate(-34 -42)">{sd} fill="#6d0c1d"/></g><path transform="rotate({-r}) translate(0 -14)" d="M0 26C-20 9 -28 1 -28-11a14 14 0 0 1 28-6 14 14 0 0 1 28 6C28 1 20 9 0 26Z" fill="{C}"/></g></g>' for i,(x,y,r) in enumerate(pts))
h=h[:a]+f'<svg id=art viewBox="0 0 1080 1080"><g id=fr><path d="M540 178L432 44L504 78L540 0L576 78L648 44Z" fill="{C}"/><circle cx="540" cy="560" r="400" fill="{C}"/>{dots}</g>{seeds}</svg>'+h[b:]
a=h.index("const K=[...$('art')");b=h.index('window.draw=')
h=h[:a]+'''const A=[];A.push(t=>{const s=.9+.1*back(Q(t,.02,.4)),hb=t>3.2&&t<4.1?1+.035*Math.max(0,Math.sin((t-3.25)*12.566)):1;$('fr').setAttribute('transform',`translate(540 560) scale(${s*hb}) translate(-540 -560)`)});
[...Array(7)].forEach((_,i)=>{const [x,y,r]=$('s'+i).dataset.p.split(',').map(Number),at=.5+i*.25,op=2.375+i*.125;A.push(t=>{const p=Q(t,at-.22,.22),s=p<=0?0:back(Q(t,at-.22,.4)),d=(1-p)*160,a=Math.atan2(y-560,x-540),q=Q(t,op,.26),f=1+.16*Math.sin(q*3.14);$('s'+i).setAttribute('transform',`translate(${x+Math.cos(a)*d} ${y+Math.sin(a)*d}) rotate(${r}) scale(${s*f})`);$('o'+i).setAttribute('opacity',q>.4?1:0)})});
'''+h[b:]
R('translateY(${840+(600-840)*m}px) scale(${(1+(.55-1)*m)','translateY(${660+(536-660)*m}px) scale(${(1+(.5-1)*m)')
open('love.html','w').write(h)
