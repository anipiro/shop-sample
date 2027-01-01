"""Puts the same Vitrina order bar at the end of every sample page. Safe to run again: it replaces its own bar."""
import re,os
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
P={'':('','shop','გნებავთ ასეთი საიტი თქვენი მაღაზიისთვის?'),'cakes':('../','shop','გნებავთ ასეთი საიტი თქვენი საკონდიტროსთვის?'),'salon':('../','shop','გნებავთ ასეთი საიტი თქვენი სალონისთვის?'),
'guesthouse':('../','stay','გნებავთ ასეთი საიტი თქვენი სასტუმროსთვის?','Want a website like this for your guesthouse?'),'menu':('../','stay','გნებავთ ასეთი მენიუ თქვენი კაფესთვის?','Want a menu like this for your cafe?'),
'love':('../','love','გნებავთ ასეთი გვერდი თქვენი საყვარელი ადამიანისთვის?'),'invite':('../','invite','გნებავთ მოსაწვევი თქვენი დღესასწაულისთვის?'),
**{'invite/'+k:('../../','invite','გნებავთ ასეთი მოსაწვევი თქვენი დღესასწაულისთვის?') for k in('wedding','christening','birthday')}}
for d,(up,k,q,*en) in P.items():
    f=os.path.join(S,d,'index.html'); s=open(f,encoding='utf-8').read()
    s=re.sub(r'<aside id="vbar".*?</aside>\n?','',s,flags=re.S)
    a=lambda t:f' data-en="{t}"' if en else ''
    bar=(f'<aside id="vbar" aria-label="ვიტრინა" style="background:#1c2f7c;color:#f3f6ff;text-align:center;padding:34px 20px 38px;font-size:18px;line-height:1.5">'
      f'<p style="margin:0 auto 16px;max-width:24em;font-size:21px;font-weight:600;color:#f3f6ff"{a(en[0] if en else "")}>{q}</p>'
      f'<a href="{up}order/?k={k}" style="display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:10px 32px;background:#f3f6ff;color:#1c2f7c;font-weight:700;text-decoration:none;border-radius:4px"{a("Order from Vitrina")}>შეკვეთა ვიტრინასთან</a>'
      f'<br><a href="{up}vitrina/" style="display:inline-block;padding:12px;margin-top:8px;color:#f3f6ff;text-decoration:underline;text-underline-offset:4px;font-size:16px"{a("All samples and prices")}>ყველა ნიმუში და ფასი</a></aside>\n')
    i=s.rfind('</footer>'); assert i>0,d
    i+=9; s=s[:i]+'\n'+bar+s[i:].lstrip('\n'); open(f,'w',encoding='utf-8').write(s)
