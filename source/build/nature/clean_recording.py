"""Cleans a nature sound recorded on a phone for Ingenium's nature sounds (8.18, Cambridge winter nights, modules/r423.js).

    python3 -I clean_recording.py WORKDIR

WORKDIR holds orig.m4a (the recording, never committed). In order: the loud burst in 23.5 to 24.6 seconds (a sniffle: 6 dB or more over
the median of 1.5 to 12 kHz) is replaced by wind from the same recording (the passage whose bands best match the wind on either side and
which holds no burst of its own), its tone matched by third-octave bands (at most 4 dB), with 120 ms equal-power crossfades; 0.80 s comes
off the front (the tap that started the recording) and it ends at 57.45 s; what lies below about 45 Hz (the microphone's own rumble in the
wind) is eased by a zero-phase high-pass of 12 dB an octave; sharp clicks (each under 3 ms wide and 30 dB or more over the high band's own
level: something touching the phone) have their part above 1.5 kHz replaced, under a smooth window, by the 6 ms just before, levelled to
the wind around them, the leaves' own ticks left as they are. It writes unlooped.f32 (48 kHz, one channel). The MP3 in this folder was then
made from it, its peak at -1 dBFS (unlooped_n.f32), with:
    ffmpeg -f f32le -ar 48000 -ac 1 -i unlooped_n.f32 -map_metadata -1 -fflags +bitexact -flags:a +bitexact -c:a libmp3lame -b:a 128k OUT.mp3
The page folds the loop itself (r423).
"""
import numpy as np, subprocess, sys, json
sr=48000
W=sys.argv[1]
raw=subprocess.run(["ffmpeg","-v","error","-i",W+"/orig.m4a","-f","f32le","-ac","1","-ar","48000","-"],capture_output=True).stdout
x=np.frombuffer(raw,dtype=np.float32).astype(np.float64)
def bands(seg):
    n=len(seg); s=np.abs(np.fft.rfft(seg*np.hanning(n)))**2; f=np.fft.rfftfreq(n,1/sr)
    B=[(20,150),(150,500),(500,1500),(1500,4000),(4000,9000),(9000,16000)]
    return np.array([10*np.log10(s[(f>=a)&(f<b)].mean()+1e-20) for a,b in B])
# --- 1. the sniffle's exact bounds: 10 ms frames of 1.5-12 kHz energy
def hb(t0,t1,hop=0.01,n=1024):
    out=[]
    f=np.fft.rfftfreq(n,1/sr); m=(f>1500)&(f<12000)
    for t in np.arange(t0,t1,hop):
        i=int(t*sr); s=np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2; out.append((t,10*np.log10(s[m].sum()+1e-20)))
    return np.array(out)
e=hb(22.0,26.5)
base=np.median(e[:,1])
hot=e[e[:,1]>base+6]
hot=hot[(hot[:,0]>23.5)&(hot[:,0]<24.6)]
a=hot[:,0].min(); b=hot[:,0].max()+1024/sr
print("sniffle above +6 dB from %.3f to %.3f s"%(a,b))
# widen a little for the soft onset and tail
a-=0.06; b+=0.08
print("repair region %.3f to %.3f s (%.0f ms)"%(a,b,(b-a)*1000))
xf=0.12
L=int((b-a+2*xf)*sr)
ref=(bands(x[int((a-0.6)*sr):int(a*sr)])+bands(x[int(b*sr):int((b+0.6)*sr)]))/2
lo_pre=bands(x[int((a-xf-0.15)*sr):int((a-xf)*sr)])[0]; lo_post=bands(x[int((b+xf)*sr):int((b+xf+0.15)*sr)])[0]
# events to avoid in a donor: anything 6 dB over the median in the high band, measured over the whole recording
E=hb(0.9,57.0,hop=0.02)
bad=E[E[:,1]>np.median(E[:,1])+6,0]
best=None
for t in np.arange(1.0,56.0-L/sr,0.02):
    if t< b+0.5 and t+L/sr > a-0.5: continue
    if np.any((bad>t-0.05)&(bad<t+L/sr+0.05)): continue
    seg=x[int(t*sr):int(t*sr)+L]
    d=bands(seg)-ref
    s1=bands(seg[:int(0.15*sr)])[0]-lo_pre; s2=bands(seg[-int(0.15*sr):])[0]-lo_post
    score=np.sum(d**2)+0.5*(s1**2+s2**2)+0.02*abs(t-a)
    if best is None or score<best[0]: best=(score,t,d)
print("donor from %.2f s, score %.2f, band differences dB %s"%(best[1],best[0],np.round(best[2],1)))
t=best[1]; d=x[int(t*sr):int(t*sr)+L].copy()
# the donor's tone matched to the wind on either side, by third-octave bands (at most 4 dB), so no quieter patch is left
def spec(seg,n=8192):
    S=np.zeros(n//2+1); k=0
    for i in range(0,len(seg)-n,n//4): S+=np.abs(np.fft.rfft(seg[i:i+n]*np.hanning(n)))**2; k+=1
    return S/max(k,1)
nbr=np.concatenate([x[int((a-1.0)*sr):int(a*sr)],x[int(b*sr):int((b+1.0)*sr)]])
Sr=spec(nbr); Sd=spec(np.concatenate([x[int((t-0.3)*sr):int(t*sr)+L+int(0.3*sr)]]))
ff=np.fft.rfftfreq(8192,1/sr); cents=30*2**(np.arange(0,30)/3); gdb=[]
for c in cents:
    m=(ff>=c/2**(1/6))&(ff<c*2**(1/6)); gdb.append(np.clip(10*np.log10(Sr[m].mean()/Sd[m].mean()),-4,4) if m.any() else 0)
gdb=np.array(gdb); print("donor tone correction dB",np.round(gdb[::3],1))
D=np.fft.rfft(d); fd=np.fft.rfftfreq(len(d),1/sr)
D*=10**(np.interp(np.log2(np.maximum(fd,30)),np.log2(cents),gdb)/20); d=np.fft.irfft(D,len(d))
y=x.copy(); i0=int((a-xf)*sr); nf=int(xf*sr)
w=np.sin(np.linspace(0,np.pi/2,nf)); v=np.cos(np.linspace(0,np.pi/2,nf))
seg=y[i0:i0+L].copy()
out=d.copy(); out[:nf]=seg[:nf]*v+d[:nf]*w; out[-nf:]=d[-nf:]*v+seg[-nf:]*w
y[i0:i0+L]=out
# --- 2. the start's tap (0.30-0.55 s) and the very end trimmed
s0=int(0.80*sr); s1=int(57.45*sr); y=y[s0:s1]
# --- 3. the wind's rumble on the microphone tamed below about 45 Hz (zero phase), nothing else changed
n=len(y); Y=np.fft.rfft(y); f=np.fft.rfftfreq(n,1/sr)
hp=1/np.sqrt(1+(45/np.maximum(f,1e-3))**4)
Y*=hp; y=np.fft.irfft(Y,n)
# --- 3b. sharp clicks (something touching the phone): only those under 3 ms wide and 30 dB or more over the high band's own level;
#         in each, the part above 1.5 kHz is replaced, under a smooth window, by the high band of the 6 ms just before it, levelled to
#         the wind around it; what lies below 1.5 kHz is left as it was
Yf=np.fft.rfft(y); Z=Yf.copy(); Z[f<1500]=0; h=np.fft.irfft(Z,n); hr=np.sqrt(np.mean(h**2))
ev=np.where(np.abs(h)>20*hr)[0]; groups=[]
for i in ev:
    if groups and i-groups[-1][1]<480: groups[-1][1]=i
    else: groups.append([i,i])
fixed=[]
for a0,b0 in groups:
    pk=np.abs(h[a0:b0+1]).max(); lo=max(0,a0-200); seg=np.abs(h[lo:b0+200]); w=np.where(seg>pk/4)[0]
    width=(w[-1]-w[0]+1)/sr*1000; db=20*np.log10(pk/hr)
    if width>=3.0 or db<30: continue
    c0=lo+w[0]-int(0.0015*sr); c1=lo+w[-1]+int(0.0015*sr); L2=c1-c0
    if c0-L2-int(0.006*sr)<0: continue
    don=h[c0-L2-int(0.002*sr):c0-int(0.002*sr)].copy()
    ref=np.sqrt(np.mean(h[c0-int(0.03*sr):c0-int(0.002*sr)]**2)); don*=ref/(np.sqrt(np.mean(don**2))+1e-12)
    win=np.hanning(L2+2)[1:-1]
    y[c0:c1]=y[c0:c1]-h[c0:c1]*win+don*win
    fixed.append((round((c0+s0)/sr,3),round(db,1),round(width,2)))
print("clicks softened (time in the recording, dB over the high band, width ms):",fixed)
y.astype(np.float32).tofile(W+'/unlooped.f32')
# --- 4. the loop: the last 3 s fold into the first 3 s, equal power
F=int(3.0*sr); m=n-F
wi=np.sin(np.linspace(0,np.pi/2,F)); wo=np.cos(np.linspace(0,np.pi/2,F))
z=y[:m].copy(); z[:F]=y[:F]*wi+y[m:m+F]*wo
# --- 5. peak to -1 dBFS for the encoder (the page sets the loudness itself, as for every place)
z*=10**(-1/20)/np.abs(z).max()
print("loop length %.2f s, peak %.3f"%(len(z)/sr,np.abs(z).max()))
np.save(W+"/clean.npy",z.astype(np.float32))
z.astype(np.float32).tofile(W+"/clean.f32")
json.dump({"sniffle":[a,b],"donor":t,"trim":[0.80,57.45],"hp":45,"loop_fold":3.0,"len":len(z)/sr},open(W+"/clean.json","w"))
