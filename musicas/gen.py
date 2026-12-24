import numpy as np, random, subprocess, sys, os
SR=44100
def note(m): return 440*2**((m-69)/12)
def env(n,a,d,s,r,sl):
    e=np.zeros(n); A=int(a*SR); D=int(d*SR); R=int(r*SR)
    A=min(A,n); e[:A]=np.linspace(0,1,A,False)
    D=min(D,n-A); e[A:A+D]=np.linspace(1,s,D,False)
    e[A+D:]=s
    if R>0 and R<n: e[-R:]*=np.linspace(1,0,R)
    return e
def osc(f,n,kind='saw',det=0.0):
    t=np.arange(n)/SR; out=0
    for dd in ([0] if det==0 else [-det,0,det]):
        ph=(f*(1+dd)*t)%1
        if kind=='saw': out=out+2*ph-1
        elif kind=='sq': out=out+np.sign(np.sin(2*np.pi*f*(1+dd)*t))
        elif kind=='tri': out=out+2*np.abs(2*ph-1)-1
        else: out=out+np.sin(2*np.pi*f*(1+dd)*t)
    return out/(1 if det==0 else 3)
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); acc=0.0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
def lpf(x,cut):
    a=1-np.exp(-2*np.pi*cut/SR)
    from scipy.signal import lfilter
    return lfilter([a],[1,-(1-a)],x)
def kick(n):
    t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def snare(n):
    t=np.arange(n)/SR; nz=np.random.randn(n)
    from scipy.signal import lfilter
    nz=nz-lfilter([1],[1,-0.6],nz)*0.5
    return (0.7*nz*np.exp(-t*18)+0.4*np.sin(2*np.pi*190*t)*np.exp(-t*25))
def hat(n,open_=False):
    t=np.arange(n)/SR; nz=np.random.randn(n); nz=np.diff(np.r_[0,nz])
    return nz*np.exp(-t*(12 if open_ else 60))*0.5
PROGS=[[0,7,9,5],[9,5,0,7],[0,9,5,7],[5,7,9,9],[0,5,9,7],[9,7,5,7]]
def chord(root_deg,key,minor_shape=False):
    # degree relative semitones in major key -> triad
    scale=[0,2,4,5,7,9,11]
    idx={0:0,2:1,4:2,5:3,7:4,9:5,11:6}[root_deg]
    tones=[scale[(idx+k)%7]+12*((idx+k)//7) for k in (0,2,4)]
    return [key+t for t in tones]
def make(seed,style,out):
    random.seed(seed); np.random.seed(seed)
    bpm={'pop':random.choice([112,116,120]),'lofi':random.choice([84,88,92]),'house':random.choice([122,124,126]),'tropical':random.choice([100,104,108])}[style]
    key=random.choice([57,58,60,62,63,65])  # A..F
    prog=random.choice(PROGS)
    beat=60/bpm; bar=4*beat; dur=21.0
    N=int(dur*SR); mix=np.zeros((N,2))
    def add(sig,start,gain=1,pan=0):
        s=int(start*SR); e=min(N,s+len(sig))
        if s>=N: return
        L=np.sqrt(0.5*(1-pan)); R=np.sqrt(0.5*(1+pan))
        mix[s:e,0]+=sig[:e-s]*gain*L; mix[s:e,1]+=sig[:e-s]*gain*R
    nbars=int(dur/bar)+1
    arp_kind=random.choice(['tri','sq','sin']); lead_pat=[random.choice([0,1,2,3,4,5]) for _ in range(8)]
    for b in range(nbars):
        t0=b*bar; ch=chord(prog[b%4],key)
        intro = b==0
        # pad
        n=int(bar*SR)
        pad=sum(osc(note(m),n,'saw' if style!='lofi' else 'tri',0.004) for m in ch)
        pad=lpf(pad,1800 if style!='lofi' else 900)*env(n,0.08,0.2,0.8,0.2,0)
        add(pad,t0,0.10 if style!='house' else 0.07,0)
        # bass
        bpat={'pop':[0,1,2,3],'lofi':[0,2.5],'house':[0.5,1.5,2.5,3.5],'tropical':[0,1.5,2,3]}[style]
        for p in bpat:
            nb=int(beat*0.9*SR); f=note(ch[0]-24)
            bs=lpf(osc(f,nb,'saw'),400)+0.6*osc(f,nb,'sin'); bs*=env(nb,0.005,0.1,0.7,0.05,0)
            add(bs, t0+p*beat, 0.22 if not intro else 0.0)
        # arp / pluck
        steps=8 if style!='lofi' else 4
        for k in range(steps):
            m=ch[lead_pat[k%8]%3]+12+(12 if lead_pat[k%8]>=3 else 0)
            if style=='lofi' and random.random()<0.3: continue
            nn=int(beat*0.45*SR); pl=osc(note(m),nn,arp_kind)*env(nn,0.003,0.12,0.25,0.05,0)
            if style=='tropical': pl=osc(note(m),nn,'sin')*np.exp(-np.arange(nn)/SR*14)  # marimba-ish
            add(pl, t0+k*(bar/steps), 0.09, (-0.4 if k%2 else 0.4))
        # drums
        if not intro or style=='house':
            for q in range(4):
                if style in('pop','house') or (style=='tropical' and q in(0,2)) or (style=='lofi' and q in (0,)):
                    add(kick(int(0.35*SR)), t0+q*beat, 0.55)
                if style=='lofi' and q==2: add(kick(int(0.3*SR)), t0+(q+0.5)*beat,0.45)
                if q in (1,3): add(snare(int(0.25*SR)), t0+q*beat, 0.18 if style!="lofi" else 0.14)
                for h in (0,0.5):
                    if style=='house' and h==0: continue
                    sw=0.08 if style=='lofi' and h==0.5 else 0
                    add(hat(int(0.15*SR), style=='house'), t0+(q+h+sw)*beat, 0.035, 0.3)
    # master
    mix=np.tanh(mix*1.1)
    fade=int(1.5*SR); mix[-fade:]*=np.linspace(1,0,fade)[:,None]; mix[:int(0.3*SR)]*=np.linspace(0,1,int(0.3*SR))[:,None]
    mix/=np.max(np.abs(mix))+1e-9; mix*=0.9
    raw=(mix*32767).astype('<i2').tobytes()
    p=subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:a','libmp3lame','-b:a','160k',out],input=raw)
    return bpm,key
if __name__=='__main__':
    os.makedirs('/home/claude/musica/out',exist_ok=True)
    plan=[('pop',11),('pop',23),('lofi',31),('lofi',47),('house',52),('house',68),('tropical',73),('tropical',89),('pop',97),('house',101)]
    for i,(st,sd) in enumerate(plan,1):
        name=f'/home/claude/musica/out/musica_{i:02d}_{st}.mp3'
        print(name, make(sd,st,name))
