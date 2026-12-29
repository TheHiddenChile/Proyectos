# Texturas y relieve de contexto: mismo lenguaje de color que el globo
import json,base64,numpy as np,gzip,struct,sys
from collections import defaultdict
from scipy.ndimage import map_coordinates,gaussian_filter
from shapely.geometry import shape,LineString,Point,MultiLineString,box
from shapely.ops import unary_union
from shapely.prepared import prep
g=json.load(open('r/vaiciant/fuente/datos/geo.json'))
h=np.frombuffer(base64.b64decode(g['hB']),'<u2').reshape(412,620)/10.-100
B=g['B']
def sB(lo,la): # lat rows linear?
    return map_coordinates(h,[(B[3]-la)/(B[3]-B[1])*411,(lo-B[0])/(B[2]-B[0])*619],order=1,mode='nearest')
raw=gzip.open('r/fmirandaa68/datos/dem_maipo_z12_v2.bin.gz').read();n=struct.unpack('<I',raw[:4])[0];m=json.loads(raw[4:4+n]);e=np.frombuffer(raw[4+n:],'<i2').reshape(m['h'],m['w']).astype(float)
Y=lambda la:np.arcsinh(np.tan(np.radians(la)))
def sE(lo,la):
    return map_coordinates(e,[(Y(m['lat0'])-Y(la))/(Y(m['lat0'])-Y(m['lat1']))*(m['h']-1),(lo-m['lon0'])/(m['lon1']-m['lon0'])*(m['w']-1)],order=1,mode='nearest')
D='/usr/local/lib/python3.13/site-packages/itur/data/1511/'
def ld(f):
    z=np.load(D+f);return z[z.files[0]]
la1,lo1,t1=ld('v2_lat.npz'),ld('v2_lon.npz'),ld('v2_topo.npz')
def sI(lo,la):
    lo=np.where(lo<lo1.min(),lo+360,lo)
    return map_coordinates(t1.astype(float),[(la-la1[0,0])/(la1[1,0]-la1[0,0]),(lo-lo1[0,0])/(lo1[0,1]-lo1[0,0])],order=1)
wb=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
from PIL import Image,ImageDraw
import cv2
top=t1.astype(float)
def sI(lo,la):
    lo=np.where(lo<lo1.min(),lo+360,lo);j,i=(la-la1[0,0])/(la1[1,0]-la1[0,0]),(lo-lo1[0,0])/(lo1[0,1]-lo1[0,0]);a,b=int(j.min())-6,int(i.min())-6;return map_coordinates(top[a:int(j.max())+7,b:int(i.max())+7],[j-a,i-b],order=3)
def z_(lo,la):
    inB=np.minimum.reduce([wb(lo,B[0]-.001,B[0]+.02),wb(-lo,-B[2],-B[2]+.03),wb(la,B[1],B[1]+.1),wb(-la,-B[3],-B[3]+.1)])
    inE=np.minimum.reduce([wb(lo,m['lon0'],m['lon0']+.1),wb(-lo,-m['lon1']-.001,-m['lon1']+.0001),wb(la,m['lat1'],m['lat1']+.1),wb(-la,-m['lat0'],-m['lat0']+.1)])
    z=sI(lo,la);z=z*(1-inE)+sE(lo,la)*inE;return z*(1-inB)+sB(lo,la)*inB
W,E,S,N=-72.02,-69.76,-34.36,-32.76
costa=json.load(open('out/region.json'))['costa'];ne=json.load(open('tierra.json'))
MASK=[0]*6
def tex(w0,e0,s0,n0,TW,out,q,fade=False):
    K=111.32*np.cos(np.radians(33.55));TH=round(TW*(n0-s0)*111.32/((e0-w0)*K))
    lo=w0+(np.arange(TW)+.5)/TW*(e0-w0);la=n0-(np.arange(TH)+.5)/TH*(n0-s0)
    h=np.zeros((TH,TW),'f4')
    for j in range(0,TH,256):
        a,b=np.meshgrid(lo,la[j:j+256]);h[j:j+256]=z_(a,b)
    im=Image.new('L',(TW,TH),0);d=ImageDraw.Draw(im);px=lambda r:[((x-w0)/(e0-w0)*TW,(n0-y)/(n0-s0)*TH) for x,y in r]
    if fade:
        for p in ne: d.polygon(px(p[0]),fill=255)
        x0,x1=(-72.64-w0)/(e0-w0)*TW,(-69.2-w0)/(e0-w0)*TW;y0,y1=(n0+31.9)/(n0-s0)*TH,(n0+35.6)/(n0-s0)*TH;d.rectangle([x0,y0,x1,y1],fill=0)
    for r in costa: d.polygon(px(r),fill=255)
    M=cv2.GaussianBlur(np.asarray(im).astype('f4')/255,(0,0),.8)
    km=TW/((e0-w0)*K)            # píxeles por km
    hp=np.clip(h,0,None);hs=cv2.GaussianBlur(hp,(0,0),max(.8,.12*km))
    gx=cv2.Sobel(hs,cv2.CV_32F,1,0,ksize=3)/8*km/1000;gy=cv2.Sobel(hs,cv2.CV_32F,0,1,ksize=3)/8*km/1000
    ex=1.7;L=np.array([-.62,-.5,.6]);L/=np.linalg.norm(L);nz=1/np.sqrt(1+(ex*gx)**2+(ex*gy)**2)
    sh=np.clip((-ex*gx*L[0]-ex*gy*L[1]+L[2])*nz,0,1)/L[2]
    lerp=lambda x,xs,cs:np.stack([np.interp(x,xs,[c[i] for c in cs]) for i in range(3)],-1).astype('f4')
    land=lerp(hp,[0,250,600,1200,2200,3300,4200,5500],[(34,76,84),(42,88,92),(54,98,98),(74,112,106),(104,128,118),(134,148,138),(176,186,182),(226,232,232)])
    land*=(.5+.5*np.clip(sh,0,1.35))[...,None]
    if fade: MASK[:]=[M,km,w0,e0,s0,n0]
    M0,k0,a0,a1,b0,b1=MASK;H0,W0=M0.shape
    bl=lambda sg:cv2.GaussianBlur(cv2.resize(M0,(W0//2,H0//2),interpolation=cv2.INTER_AREA),(0,0),sg*k0/2)
    mx=((np.linspace(w0,e0,TW)-a0)/(a1-a0)*(W0//2)-.5).astype('f4');my=((b1-np.linspace(n0,s0,TH))/(b1-b0)*(H0//2)-.5).astype('f4');MX,MY=np.meshgrid(mx,my)
    co,co2=(cv2.remap(bl(v),MX,MY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for v in(9,32))
    sea=lerp(np.clip(np.maximum(co,co2*.8)*1.5,0,1),[0,.5,1],[(8,32,56),(11,54,84),(28,104,130)])
    I=sea*(1-M[...,None])+land*M[...,None]
    if fade:
        a,b=np.meshgrid(np.linspace(-1,1,TW),np.linspace(-1,1,TH));r=np.clip((np.maximum(abs(a),abs(b))*.6+np.hypot(a,b)*.4-.62)/.36,0,1);r=(r*r*(3-2*r))[...,None]
        I=I*(1-r)+np.array([9,33,54])*r
    Image.fromarray(np.clip(I,0,255).astype('uint8')).save(out,quality=q);print(out,TW,TH)
# contexto: malla alineada con la del detalle
dx,dy=(E-W)/56,(N-S)/40;a,b,c=66,54,46;w0,e0,s0,n0=W-a*dx,E+b*dx,S-c*dy,N+c*dy;NX,NY=56+a+b+1,40+2*c+1
lo,la=np.meshgrid(np.linspace(w0,e0,NX),np.linspace(n0,s0,NY));cl,cb=np.clip(lo,W,E),np.clip(la,S,N)
zz=np.clip(sI(lo,la)+(z_(cl,cb)-sI(cl,cb))*np.exp(-np.hypot((lo-cl)*92.8,(la-cb)*111.3)/15),0,None)
zz[lo<-72.7]=0
json.dump({'box':[w0,s0,e0,n0],'nx':NX,'ny':NY,'z':[int(v/10) for v in zz.ravel()]},open('out/entorno.json','w'),separators=(',',':'))
tex(w0,e0,s0,n0,2048,'out/entorno.jpg',80,True)
tex(W,E,S,N,4096,'out/terreno.jpg',80);
