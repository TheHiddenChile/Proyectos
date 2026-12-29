"""Versiones livianas para celular: texturas a 2048 px y relieve a la mitad de resolución."""
import json,cv2
for a,q in(('terreno',74),('globo',74)):
    im=cv2.imread(f'out/{a}.jpg');h,w=im.shape[:2];cv2.imwrite(f'out/{a}_m.jpg',cv2.resize(im,(2048,round(h*2048/w)),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,q])
import numpy as np
z=np.array(json.load(open('out/relieve.json')),dtype='f4');s=cv2.resize(z,(240,202),interpolation=cv2.INTER_AREA)
s[0],s[-1]=z[0,np.linspace(0,479,240).round().astype(int)],z[-1,np.linspace(0,479,240).round().astype(int)]
s[:,0],s[:,-1]=z[np.linspace(0,403,202).round().astype(int),0],z[np.linspace(0,403,202).round().astype(int),-1]
open('out/relieve_m.json','w').write('[\n'+',\n'.join(json.dumps([int(round(float(v))) for v in r],separators=(',',':')) for r in s)+'\n]')
