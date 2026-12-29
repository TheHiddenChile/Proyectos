import json,numpy as np
R='r/miguelcarcamov/data/mar/'
d=json.load(open(R+'campos.json'));m=d['especies']['mn'];g=d['malla'];nl=g['nlon'];na=g['nlat'];print('esp',d['espesor_m'],d['remocion_dia']['mn'])
z=np.load(R+'flujo_mar.npz');f=np.median(z['f_mn'],axis=1) # kg/s
print('masa t',f.sum()*3600/1000)
hh=float(np.sqrt(d['espesor_m'][0]*d['espesor_m'][1]));k=float(np.sqrt(d['remocion_dia']['mn'][0]*d['remocion_dia']['mn'][1]))
lat=g['lat0']+np.arange(na)*.02;area=(.02*111320)*(.02*111320*np.cos(np.radians(lat)))
def lev(c): # mg/L
    return np.where(c>=.05,4,np.where(c>=.01,3,np.where(c>=.001,2,np.where(c>=.0001,1,0))))
def act(resp,T):
    r=resp;s=(r['it']==T);C=np.zeros(na*nl)
    b=r['bloque'][s];age=(T-(b*3+1))/24
    w=np.array([f[int(x*3):int(x*3)+3].sum()*3600 for x in range(234)])
    np.add.at(C,r['celda'][s],r['cuenta'][s]/60*w[b]*np.exp(-k*age));return C.reshape(na,nl)/(area[:,None]*hh)*1000
rs=[np.load(R+'respuesta/smoc/respuesta_base.npz'),np.load(R+'respuesta/respuesta_base.npz')]
def their(i):
    c=np.array(m['mapas'][i]['c']).reshape(-1,3);C=np.zeros(na*nl)
    if len(c): C[np.cumsum(c[:,0])]=np.where(c[:,1]>-80,10**(c[:,1]/20),0)
    return C.reshape(na,nl)
for i in (100,160,200,230):
    T=int(m['mapas'][i]['t_h']);A=(act(rs[0],T)+act(rs[1],T))/2;B=their(i)
    print(T,'propio',np.bincount(lev(A).ravel(),minlength=5)[1:],round(A.max(),3),'usach',np.bincount(lev(B).ravel(),minlength=5)[1:],round(B.max(),3))
# kernel medio por edad (horas), desde cada bloque
ages=np.arange(0,24*22,6);G=np.zeros((len(ages),na*nl));n=np.zeros(len(ages))
for r in rs:
    a=r['it']-(r['bloque']*3+1)
    for i,x in enumerate(ages):
        s=np.abs(a-x)<=1;tb=sum(1 for b in range(234) if b*3+1+x<=702);np.add.at(G[i],r['celda'][s],r['cuenta'][s]/60.);n[i]+=0
        steps=len(np.unique(a[s])) if s.any() else 1
        G[i]+=0
    for i,x in enumerate(ages): pass
# normalizar a masa retenida: fraccion media
for i in range(len(ages)):
    t=G[i].sum(); 
    if t>0: G[i]/=t
keep=[]
for x in ages:
    v=[]
    for r in rs:
        a=r['it']-(r['bloque']*3+1);s=np.abs(a-x)<=1;pairs=len(np.unique(r['it'][s].astype(np.int64)*1000+r['bloque'][s]));v.append(r['cuenta'][s].sum()/60/max(1,pairs))
    keep.append(np.mean(v))
print('dentro del dominio',np.round(keep[::8],2))
def esc(T):
    C=np.zeros(na*nl)
    for s in range(0,778,3):
        age=T-s-1
        if age<0: continue
        i=min(len(ages)-1,int(round(age/6)))
        if age>24*22: continue
        C+=G[i]*keep[i]*f[s:s+3].sum()*3600*np.exp(-k*age/24)
    return C.reshape(na,nl)/(area[:,None]*hh)*1000

fr=[];T0=24-14
def env(C):
    M=(C*area[:,None]).ravel();o=np.argsort(-M);cs=np.cumsum(M[o])/M.sum();L=np.zeros(na*nl,int);L[o[cs<=.9]]=6;L[o[cs<=.5]]=5;return L.reshape(na,nl)
for q in range(0,87):
    T=T0+q*12
    L=lev(their(int(round(T/3)))) if T<=690 else env(esc(T))
    fr.append((q,L));
    if q>=56 and q%6==2 or q==57:
        ij=np.argwhere(L>=(1 if T<=690 else 5));jj=np.argwhere(L>0);b=lambda a:[round(float(v),2) for v in(-73.6+a[:,1].min()*.02,-73.6+a[:,1].max()*.02,lat[a[:,0].min()],lat[a[:,0].max()])]
        i5=np.argwhere(L==5);print(q,(L==5).sum(),(L>0).sum(),b(i5) if len(i5) else '',b(jj))
def rle(L):
    o=[];x=L.ravel();idx=np.flatnonzero(x);i=0
    while i<len(idx):
        j=i
        while j+1<len(idx) and idx[j+1]==idx[j]+1 and x[idx[j+1]]==x[idx[i]]: j+=1
        o+=[int(idx[i]),int(j-i+1),int(x[idx[i]])];i=j+1
    return o
json.dump(dict(malla=[-73.6,-35.0,.02,nl,na],fr=[rle(L) for q,L in fr]),open('mar.json','w'),separators=(',',':'))
