import sys,subprocess
from playwright.sync_api import sync_playwright
n,mode=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file://'+__import__('os').getcwd()+'/{n}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400)
    if mode=='test':
        for t in(0.05,1.6,3.95,5.0,6.6,9):g.evaluate(f'draw({t})');g.screenshot(path=f't_{n}_{t}.png')
    else:
        q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'{n}_v.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(300):g.evaluate(f'draw({i/30})');q.stdin.write(g.screenshot(type='jpeg',quality=92))
        q.stdin.close();assert q.wait()==0;subprocess.run(['mv',f'{n}_v.tmp.mp4',f'{n}_v.mp4'])
