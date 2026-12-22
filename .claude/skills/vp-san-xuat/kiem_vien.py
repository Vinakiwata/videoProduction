import subprocess,sys,numpy as np
f=sys.argv[1]; W,H=108,192
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf",f"fps=2,scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(float)
def flat(s): return s.reshape(-1,3).std(0).mean()<4
res=[]
for i,fr in enumerate(a):
    e=dict(tren=flat(fr[:int(H*.12)]),duoi=flat(fr[-int(H*.12):]),trai=flat(fr[:,:int(W*.1)]),phai=flat(fr[:,-int(W*.1):]))
    res.append(e)
n=len(res)
for k in ["tren","duoi","trai","phai"]:
    print(k, f"{sum(r[k] for r in res)/n*100:.0f}%")
both=[i/2 for i,r in enumerate(res) if (r['tren'] and r['duoi']) or (r['trai'] and r['phai'])]
print("khung có 2 cạnh đối diện phẳng:",f"{len(both)/n*100:.0f}%", both[:40])
