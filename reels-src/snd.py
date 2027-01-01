import numpy as np,wave,sys
R=44100;N=int(R*10);rng=np.random.default_rng(3)
def mk(ev,extra):
    L=np.zeros(N);Rr=np.zeros(N)
    def put(s,t,g=1,pan=0):
        i=int(t*R);j=min(N,i+len(s));
        if i<0 or i>=N:return
        L[i:j]+=s[:j-i]*g*(1-max(0,pan));Rr[i:j]+=s[:j-i]*g*(1+min(0,pan))
    f=lambda m:440*2**((m-69)/12)
    def mar(m,d=.7):
        t=np.arange(int(R*d))/R;w=f(m)
        return (np.sin(2*np.pi*w*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*w*3.93*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*w*9.2*t)*np.exp(-t*45))*np.minimum(1,t*600)
    def pad(ms,d):
        t=np.arange(int(R*d))/R;s=sum(np.sin(2*np.pi*f(m)*t+k)+.3*np.sin(2*np.pi*f(m)*2*t)+.5*np.sin(2*np.pi*f(m)*1.003*t) for k,m in enumerate(ms));return s*np.minimum(1,t*5)*np.minimum(1,(d-t)*5)/len(ms)
    def bass(m,d=.45):
        t=np.arange(int(R*d))/R;return (np.sin(2*np.pi*f(m)*t)+.25*np.sin(2*np.pi*f(m)*2*t))*np.exp(-t*4)*np.minimum(1,t*200)*np.minimum(1,(d-t)*40)
    def kick():
        t=np.arange(int(R*.28))/R;return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*13)
    def hat(d=.05):
        x=rng.standard_normal(int(R*d));x=np.diff(x,prepend=0);return x*np.exp(-np.arange(len(x))/R*80)
    def clap():
        x=rng.standard_normal(int(R*.16));x=x-np.convolve(x,np.ones(30)/30,'same');t=np.arange(len(x))/R;return x*np.exp(-t*26)
    ch=[([60,64,67,71],36),([57,60,64,67],33),([53,57,60,64],29),([55,59,62,65],31),([60,64,67,71],36)]
    for k,(c,b) in enumerate(ch):
        put(pad(c,2.1),k*2,.11)
        for q in(0,.75,1,1.5):put(bass(b+12),k*2+q,.30)
    for k in range(20):
        t=k*.5
        if t>=.5: put(kick(),t,.55) if k%2==0 else put(clap(),t,.13)
        put(hat(),t+.25,.12,.3);put(hat(),t+.125,.05,-.3);put(hat(),t+.375,.05,-.3)
    for t,m,g in ev:put(mar(m),t,g,.35*np.sin(t*5))
    mel=[(6.5,76),(6.75,79),(7,83),(7.25,79),(7.5,84),(8,79),(8.25,76),(8.5,72),(8.75,76),(9,79),(9.25,84)]
    for t,m in mel:put(mar(m),t,.22,.2)
    # tap, then message chime, then soft whoosh
    put(mar(96,.12),5.3,.25);put(mar(83),5.75,.42);put(mar(88),5.87,.42)
    for t in(4.05,7.5):
        d=int(R*.5);x=np.convolve(rng.standard_normal(d),np.ones(14)/14,'same');put(x*np.sin(np.pi*np.arange(d)/d)**2,t,.16)
    for s,t,g in extra(kick,mar):put(s,t,g)
    s=np.stack([L,Rr],1);fd=np.ones(N);fd[-int(R*.35):]=np.linspace(1,0,int(R*.35));s=np.tanh(s*fd[:,None]*1.15);return s/np.abs(s).max()*.86
pen=[60,64,67,69,72,74,76,79,81,84,86,88]
A=[(.5+i*.25,pen[i],.42) for i in range(12)]+[(3.5,91,.4)]
B=[(.5,60,.5),(.5,67,.4),(1.25,64,.5),(1.25,71,.4),(2,67,.5),(2,76,.4)]+[(2.5+i*.125,[72,74,76,79][i],.38) for i in range(4)]+[(3+i*.125,[81,84][i],.38) for i in range(2)]+[(3.25+i*.125,[79,84,88][i],.38) for i in range(3)]+[(3.7,91,.35)]
C=[(.5+i*.125,[60,64,67,72][i%4]+(i//4)*4,.3) for i in range(12)]+[(2+i*.125,[72,76,79,81,84,86][i],.42) for i in range(6)]+[(2.75,60,.4),(2.75,67,.35),(3,91,.45),(3.25,64,.4),(3.25,71,.35)]+[(3.5+i*.06,[84,86,88,91,93,96][i],.24) for i in range(6)]
D=[(.5+i*.25,[60,64,67,71,72,76,79][i],.46) for i in range(7)]+[(2.375+i*.125,[72,76,79,83,84,88,91][i],.36) for i in range(7)]+[(3.3,96,.3)]
E=[(.5,72,.45),(.6,76,.3),(.7,79,.3),(1.25,74,.45),(1.32,77,.28),(1.39,81,.28),(1.46,84,.28),(2,76,.45),(2.08,79,.28),(2.16,83,.28),(2.24,86,.28),(2.75,79,.5),(2.87,84,.36),(2.99,88,.36),(3.5,91,.4),(3.62,96,.25)]
G=[(.05+i*.15,[60,64,67,72,64,67,72,76,67,72,76,79,72,76][i],.3) for i in range(14)]+[(2.75+i*.125,[72,76,79,74,77,81,76,79,83,79,84,86][i],.44) for i in range(12)]+[(4.3,88,.4),(4.42,91,.35)]
for n,e,x in(('draw',G,lambda k,m:[(k(),t,.8) for t in(2.75,3.5,5.2)]),('shop',E,lambda k,m:[(k(),t,.8) for t in(.5,1.25,2,2.75)]),('love',D,lambda k,m:[(k(),t,.8) for t in(3.25,3.45,3.75,3.95)]),('invite',C,lambda k,m:[(k(),t,.7) for t in(2.75,3.25)]),('flowers',A,lambda k,m:[]),('cake',B,lambda k,m:[(k(),t,.9) for t in(.5,1.25,2)])):
    s=mk(e,x);w=wave.open(n+'.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((s*32767).astype('<i2').tobytes());w.close()
