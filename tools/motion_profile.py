import numpy as np, cv2, subprocess, sys, json
def load(path, w=320, h=180):
    r = subprocess.run(['ffmpeg','-v','error','-i',path,'-f','rawvideo','-pix_fmt','gray','-s',f'{w}x{h}','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(-1,h,w)
def prof(path):
    g=load(path); out=[0.0]
    for i in range(1,len(g)):
        f=cv2.calcOpticalFlowFarneback(g[i-1],g[i],None,0.5,3,15,3,5,1.1,0)
        out.append(float(np.median(np.hypot(f[...,0],f[...,1]))*0.5+np.mean(np.hypot(f[...,0],f[...,1]))*0.5))
    return np.array(out)
if __name__=='__main__':
    for name,path in [('clip1','site2/stage1.mp4'),('stage12','site2/stage12.mp4')]:
        m=prof(path); np.save('walk/motion_'+name+'.npy',m)
        k=np.ones(5)/5; ms=np.convolve(m,k,'same')
        print(name,'frames',len(m),'median %.2f'%np.median(m))
        step=max(1,len(m)//40)
        print('  per ~%.2fs: '%(step/24)+' '.join('%.1f'%ms[i] for i in range(0,len(m),step)))
