"""Turns the states in A/ into, per animation: img/a/<name>-<mode>.webp (first picture, then every patch that changes), a timeline in
img/a/<name>-<mode>.json, and the still picture img/<name>-<mode>.webp (the last state)."""
import json,glob,sys,os
import numpy as np
from PIL import Image
from scipy import ndimage
R='/home/claude/road-to-9/';only=sys.argv[1:]
os.makedirs(R+'img/a',exist_ok=True)
FX={'cut':0,'fade':1,'wipe':2,'pop':3,'rise':4};TAP=560   # the dot needs this long to travel before a tap
def clampbox(b,W,H):
    x,y=max(0,int(round(b[0]))),max(0,int(round(b[1])));x2,y2=min(W,int(round(b[0]+b[2]))),min(H,int(round(b[1]+b[3])));return [x,y,x2-x,y2-y]
def diff(a,b):
    m=(np.abs(a.astype(int)-b.astype(int)).max(axis=2)>8);m=ndimage.binary_dilation(m,iterations=10)
    lab,n=ndimage.label(m);out=[]
    for s in ndimage.find_objects(lab): out.append([s[1].start+6,s[0].start+6,s[1].stop-s[1].start-12,s[0].stop-s[0].start-12])
    # join boxes that overlap
    ch=True
    while ch:
        ch=False
        for i in range(len(out)):
            for j in range(i+1,len(out)):
                p,q=out[i],out[j]
                if p[0]<q[0]+q[2] and q[0]<p[0]+p[2] and p[1]<q[1]+q[3] and q[1]<p[1]+p[3]:
                    x,y=min(p[0],q[0]),min(p[1],q[1]);out[i]=[x,y,max(p[0]+p[2],q[0]+q[2])-x,max(p[1]+p[3],q[1]+q[3])-y];out.pop(j);ch=True;break
            if ch: break
    return out
tot=0;sizes={}
for jf in sorted(glob.glob('A/*.json')):
    n=os.path.basename(jf)[:-5]
    if only and not any(o in n for o in only): continue
    J=json.load(open(jf));W,H=J['w']*2,J['h']*2
    im=[np.asarray(Image.open(f'A/{n}-{k}.png').convert('RGB')) for k in range(len(J['steps'])+1)]
    assert im[0].shape[:2]==(H,W),(n,im[0].shape,H,W)
    ops=[];dot=[];t=0
    for k,s in enumerate(J['steps']):
        a,b=im[k],im[k+1];t+=s['wait']
        if s.get('tap'):
            t=max(t,(dot[-1][0] if dot else 0)+TAP+60);dot.append([int(t),round(s['tap'][0],4),round(s['tap'][1],4)]);t+=90
        if s.get('whole'): bx=[clampbox(q,W,H) for q in diff(a,b)]; x=min(q[0] for q in bx);y=min(q[1] for q in bx);bx=[[x,y,max(q[0]+q[2] for q in bx)-x,max(q[1]+q[3] for q in bx)-y]]
        elif s.get('fixed') or s.get('boxes'): bx=[clampbox([v*2 for v in q],W,H) for q in (s.get('fixed') or s['boxes'])]
        else: bx=[clampbox(q,W,H) for q in diff(a,b)]
        bx=[q for q in bx if q[2]>0 and q[3]>0]
        g=s['stagger'] or (s['total']/max(1,len(bx)) if s.get('total') else 0)
        for i,q in enumerate(bx):
            ops.append([int(t+i*g),s['d'],FX[s['fx']],k+1,q])
            if s.get('with'): ops.append([int(t+i*g+s['d']*.55),320,1,k+1,clampbox([v*2 for v in s['with'][i]],W,H)])
        t+=(len(bx)-1)*g+s['d'] if bx else 0
    ops.sort(key=lambda o:o[0])
    # shelf packing under the first picture
    AW=max(W,800);order=sorted(range(len(ops)),key=lambda i:-ops[i][4][3]);x=0;y=H+2;sh=0;pos={}
    for i in order:
        _,_,_,_,(bxx,byy,w,h)=ops[i]
        if x+w>AW: x=0;y+=sh+2;sh=0
        pos[i]=(x,y);x+=w+2;sh=max(sh,h)
    AH=y+sh+2;A=Image.new('RGB',(AW,AH),tuple(int(v) for v in im[0][H//2,8]))
    A.paste(Image.fromarray(im[0]),(0,0))
    for i,(px,py) in pos.items():
        k,(bxx,byy,w,h)=ops[i][3],ops[i][4];A.paste(Image.fromarray(im[k][byy:byy+h,bxx:bxx+w]),(px,py))
    A.save(f'{R}img/a/{n}.webp',quality=88,method=6)
    Image.fromarray(im[-1]).save(f'{R}img/{n}.webp',quality=86,method=6)
    end=int(max(o[0]+o[1] for o in ops))
    json.dump({'w':W,'h':H,'end':end,'ops':[[o[0],o[1],o[2],*pos[i],*o[4]] for i,o in enumerate(ops)],'dot':dot},open(f'{R}img/a/{n}.json','w'),separators=(',',':'))
    b=os.path.getsize(f'{R}img/a/{n}.webp')+os.path.getsize(f'{R}img/a/{n}.json');tot+=b;print(n,f'{end/1000:.1f}s',len(ops),'patches',f'{AW}x{AH}',b//1024,'KB')
    nm=n.rsplit('-',1)[0];sizes.setdefault(nm,set()).add((J['w'],J['h']))
print(tot//1024,'KB');f=R+'tools/homepics.json';o=json.load(open(f))
for k,v in sizes.items():
    if len(v)>1: print('SIZES DIFFER',k,v)
    o[k]=list(sorted(v)[-1])
open(f,'w').write(json.dumps(o,indent=1)+'\n')
