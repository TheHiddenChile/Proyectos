import csv,json
R=sorted(csv.DictReader(open('r/miguelcarcamov/data/sma/mediciones.csv')),key=lambda r:(r['fecha'],r['hora']))
S={'cu':{},'cd':{}}
for r in R:
    if r['punto']=='RM-LA' and r['nombre'] in('Cobre Total','Cadmio Total') and r['fecha']>='2026-11-24' and r['valor'] and r['indicador']=='=': S[r['parametro']].setdefault(r['fecha'],float(r['valor']))
D={}
for r in csv.DictReader(open('r/miguelcarcamov/data/dga_laboratorio/muestras.csv')):
    if 'ALMENDROS' in r['lugar'].upper() and r['fecha']>='2026-11-24': D[r['fecha']]=float(r['cu'].replace(',','.'))
json.dump({'corte':max(S['cu']),'unidad':'mg/L','lugar':'Río Mapocho, sector Los Almendros (RM-LA)','criterio':'Metal total, primera muestra de cada día','limites':{'mn':.2,'cu':.2,'cd':.01},'fuente':'https://snifa.sma.gob.cl/MedidaProvisional/Ficha/536','fuente_dga':'https://sniaqa.mop.gob.cl/informes-laboratorio-ambiental/','series':S,'dga':{'cu':D}},open('out/metales.json','w'),ensure_ascii=False,indent=1)
print(len(S['cu']),len(S['cd']),D)
