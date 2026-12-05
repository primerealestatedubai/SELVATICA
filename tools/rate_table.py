import numpy as np, json
m1=np.load('motion_clip1.npy'); m5=np.load('motion_stage12.npy')
m1=m1[:72]                                       # clip 1 is used up to D1 = 3.0 s (72 frames)
m=np.concatenate([m1,m5]).astype(float); n=len(m)
k=np.ones(7)/7; ms=np.convolve(np.pad(m,(3,3),mode='edge'),k,'valid')       # smooth the measured motion
ms=np.maximum(ms,0.25)
cum=np.cumsum(ms); u=(cum-ms/2)/cum[-1]                                    # share of the whole journey covered up to each frame
def f(u):                                                                  # a gentle start and a soft landing, constant in between
    a=np.clip(u/0.10,0,1); b=np.clip((1-u)/0.18,0,1)
    return (0.55+0.45*(a*a*(3-2*a)))*(0.38+0.62*(b*b*(3-2*b)))
RMIN,RMAX=1.6,12.0
def total(V):
    r=np.clip(V*f(u)/ms,RMIN,RMAX); return (1/24/r).sum(), r
T=3.9; lo,hi=0.05,200
for _ in range(60):
    mid=(lo+hi)/2; t,_r=total(mid)
    if t>T: lo=mid
    else: hi=mid
t,r=total(hi)
# smooth the rate itself so it never jumps between frames
r=np.exp(np.convolve(np.pad(np.log(r),(4,4),mode='edge'),np.ones(9)/9,'valid'))
r=np.clip(r,RMIN,RMAX)
wall=(1/24/r).cumsum()
print('V=%.3f total wall time %.2f s | rate min %.1f max %.1f | clip1 part %.2f s, stage12 part %.2f s'%(hi,wall[-1],r.min(),r.max(),wall[71],wall[-1]-wall[71]))
perceived=r*ms/24*24   # px of motion per second of wall time = rate*motion per frame (24 fps)
print('perceived motion (rate*motion) per 0.25 s of wall time:')
tt=np.linspace(0,wall[-1],16)
idx=np.searchsorted(wall,tt).clip(0,n-1)
print(' '.join('%.1f'%(r[i]*ms[i]) for i in idx))
print('old fixed speeds for comparison (rate*motion):')
old=np.concatenate([np.full(72,4.2),np.where(np.arange(354)<175,6.0,np.where(np.arange(354)<251,3.0,3.5))])*ms
print(' '.join('%.1f'%old[i] for i in np.linspace(0,n-1,16).astype(int)))
json.dump({'r1':[round(float(x),2) for x in r[:72]],'r5':[round(float(x),2) for x in r[72:]]},open('rates.json','w'))
