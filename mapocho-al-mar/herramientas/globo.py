# Textura del globo: relieve mundial ITU-R P.1511 (1/12 de grado) con sombreado y color propio
import json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import map_coordinates,gaussian_filter
z=np.load('/usr/local/lib/python3.13/site-packages/itur/data/1511/v2_topo.npz');t=z[z.files[0]].astype(float)
W,H=4096,2048
la=90-(np.arange(H)+.5)/H*180;lo=-180+(np.arange(W)+.5)/W*360
a,o=np.meshgrid((90.125-la)*12,(lo+180.125)*12,indexing='ij')
h=map_coordinates(t,[a,o],order=1,mode='nearest');print('rango',h.min(),h.max())
g=json.load(open('out/mundo.json'));S=2;m=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(m)

def un(r):
    o=[r[0][:]]
    for x,y in r[1:]:
        while x-o[-1][0]>180: x-=360
        while x-o[-1][0]<-180: x+=360
        o.append([x,y])
    if abs(o[-1][0]-o[0][0])>300: s_=-90; o+=[[o[-1][0],s_],[o[0][0],s_]]
    return o
for p in json.load(open('tierra.json')):
    for i,r in enumerate(p):
        u=un(r)
        for k_ in(-360,0,360): d.polygon([((x+k_+180)/360*W*S,(90-y)/180*H*S) for x,y in u],fill=0 if i else 255)
m=m.resize((W,H),Image.LANCZOS);M=np.asarray(m)/255.
hp=np.clip(h,0,None);k=1/np.clip(np.cos(np.radians(la)),.25,1)[:,None]
gy,gx=np.gradient(gaussian_filter(hp,.6));s=np.clip(.5+(-gx*k-gy)*-.0011*-1,0,1)
lerp=lambda x,xs,cs:np.stack([np.interp(x,xs,[c[i] for c in cs]) for i in range(3)],-1)
land=lerp(hp,[0,300,1200,2500,4200,6000],[(38,82,88),(52,98,98),(88,122,112),(138,150,134),(196,198,186),(240,242,238)])
land*=(.52+.96*s)[...,None]
co=gaussian_filter(M,14);co=np.maximum(co,gaussian_filter(M,40)*.8)
lat=np.abs(la)[:,None]/90
sea=lerp(np.clip(co*1.5,0,1),[0,.5,1],[(7,28,52),(10,50,80),(24,96,122)])*(1.05-.25*lat)[...,None]
im=sea*(1-M[...,None])+land*M[...,None]
Image.fromarray(np.clip(im,0,255).astype('uint8')).save('out/globo.jpg',quality=84,optimize=True)
