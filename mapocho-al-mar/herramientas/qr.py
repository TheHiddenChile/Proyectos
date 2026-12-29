import json,unicodedata,re,segno,cv2,os
W='https://thehiddenchile.github.io/Proyectos/mapocho-al-mar/'
sl=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower()).strip('-')
L=[('mapa',W)]+[(sl(o['n']),W+'#comuna='+sl(o['n'])) for o in json.load(open('repo/region.json'))['comunas']]
for s,u in L:
    f=f'out/qr/{s}.png';segno.make(u,error='q',micro=False).save(f,scale=16,border=4)
    assert cv2.QRCodeDetector().detectAndDecode(cv2.imread(f))[0]==u,s
print(len(L),'QR leídos bien',sum(os.path.getsize(f'out/qr/{s}.png') for s,_ in L)//1024,'KB',{os.path.basename(x)[:-4] for x in os.listdir('repo/avisos')}-{s+'.' for s,_ in L}-{s for s,_ in L})
