from playwright.sync_api import sync_playwright
from PIL import Image
import io,os
S='/home/claude/shop-sample/';os.makedirs(S+'vitrina/img',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':390,'height':780},device_scale_factor=1.5);g=c.new_page()
    for n,u in dict(flowers='index.html',cakes='cakes/index.html',salon='salon/index.html',wedding='invite/wedding/index.html',christening='invite/christening/index.html',birthday='invite/birthday/index.html',guesthouse='guesthouse/index.html',menu='menu/index.html',love='love/index.html').items():
        g.goto('file://'+S+u);g.wait_for_timeout(900)
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.resize((468,936),3).save(S+f'vitrina/img/{n}.jpg',quality=80,optimize=True);im.save(n+'.png')
ims=[Image.open(S+f'vitrina/img/{n}.jpg').resize((234,468)) for n in ['flowers','cakes','salon','wedding','christening','birthday','guesthouse','menu']]
o=Image.new('RGB',(8*240,470),'white')
for i,m in enumerate(ims):o.paste(m,(i*240,0))
o.save('sheet.png')
