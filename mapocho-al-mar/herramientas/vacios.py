"""Mapa de vacíos: qué resultados públicos hay en cada comuna y qué falta. Escribe vacios.json.
Estados: P publicado y posterior al 19-dic; V publicado, pero anterior; M tomado o informado sin resultado por comuna; N no se encontró."""
import json
d=json.load(open('out/region.json'));C={o['n']:o for o in d['comunas'] if o['c']!='R'}
F=dict(rep='https://www.gob.cl/reportemapocho/',dga='https://sniaqa.mop.gob.cl/informes-laboratorio-ambiental/',
achi='https://www.achipia.gob.cl/wp-content/uploads/2026/12/Minuta-Tecnica-N%C2%B014_-seguimiento-de-los-riesgos-agronomicos-y-de-inocuidad-evento-Los-Bronces.pdf',
gore='https://www.cnnchile.com/pais/estudio-encargado-por-el-gore-de-santiago-detecta-manganeso-en-el-mapocho-hasta-94-veces-sobre-el-limite-para-riego/',
univ='https://www.biobiochile.cl/static/documentos/2026/12/rio-maipo.pdf',arm='https://g5noticias.cl/2026/12/24/monitoreos-realizados-por-la-armada-y-la-seremi-de-salud-no-evidencian-hasta-ahora-alteraciones-en-la-calidad-del-agua-en-la-region-de-valparaiso/',
esv='https://www.emol.com/noticias/Nacional/2026/12/17/1220261/preocupacion-mapocho-agua-maipo.html',siss='https://g5noticias.cl/2026/12/22/siss-asegura-que-el-agua-potable-de-la-region-metropolitana-es-segura-y-cumple-con-la-normativa-tras-contingencia-del-rio-mapocho/',
agr='https://www.df.cl/empresas/mineria/gobierno-descarta-vinculo-entre-niveles-de-manganeso-y-emergencia-de-los',lt='https://www.latercera.com/nacional/noticia/hectareas-en-vilo-y-metales-que-pueden-permanecer-decadas-en-suelos-el-mapa-de-la-amenaza-agricola-provocada-por-los-bronces/',
mma='https://www.latercera.com/nacional/noticia/sma-cita-nuevamente-a-ejecutivos-de-los-bronces-y-agricultores-alertan-por-posibles-perdidas-de-cultivos/',
secos='https://www.diariosustentable.com/2026/12/fueron-millones-de-litros-cientificos-toman-muestras-en-la-desembocadura-del-maipo-para-medir-el-alcance-de-la-contaminacion-del-mapocho/',
ser='https://www.t13.cl/noticia/nacional/derrame-bronces-sernapesca-advierte-posibles-danos-especies-24-12-2026',golf='https://www.emol.com/noticias/Nacional/2026/12/23/1220816/club-los-leones-contaminacion.html',
pes='https://eldesconcierto.cl/medio-ambiente/pescadores-artesanales-exigen-aclarar-si-metales-del-mapocho-llegaron-al-litoral-central-y-contaminaron-peces-n5465143')
R={n:{} for n in C}
def s(m,ns,e,es,en,f=None):
    for n in ([ns] if isinstance(ns,str) else ns): R[n][m]=[e,es,en]+([F[f]] if f else [])
rio=[n for n,o in C.items() if o['r'].get('map') or o['r'].get('sf') or o['r'].get('bajo')]
# río
s('rio',rio,'N','No encontré una medición pública de metales en el río dentro de esta comuna desde el derrame.','I found no public reading of metals in the river within this municipality since the spill.')
s('rio','Lo Barnechea','P','El tramo más medido: lectura oficial diaria en San Enrique y varias campañas de laboratorio.','The most measured stretch: a daily official reading at San Enrique and several lab campaigns.','rep')
s('rio','Las Condes','N','El punto público más cercano es San Enrique, aguas arriba. No encontré uno dentro de la comuna.','The nearest public point is San Enrique, upstream. I found none within the municipality.')
s('rio','Vitacura','V','El 17 de diciembre la DGA midió 0,875 mg/L de manganeso tras la junta con el estero Las Hualtatas. Es anterior a la mayor descarga.','On 17 December the water authority measured 0.875 mg/L of manganese below the Las Hualtatas creek junction. That predates the largest discharge.','dga')
s('rio','Quinta Normal','V','El 4 de diciembre el manganeso llegó a unas 72 veces la norma de riego. No encontré una medición posterior.','On 4 December manganese reached about 72 times the irrigation standard. I found no later reading.','gore')
s('rio','El Monte','V','Aquí está la estación oficial MP2. El último informe público que encontré es del 17 de agosto, antes del derrame.','The official MP2 station is here. The latest public report I found is from 17 August, before the spill.','dga')
s('rio',['San Antonio','Santo Domingo'],'P','El 20 de diciembre dos universidades midieron entre 0,509 y 1,080 mg/L de manganeso en el Maipo, entre Cuncumén y Santo Domingo. La DGA lo considera dentro del rango histórico y sin vínculo probado con el derrame.','On 20 December two universities measured 0.509 to 1.080 mg/L of manganese in the Maipo, between Cuncumén and Santo Domingo. The water authority says this is within the historical range, with no proven link to the spill.','univ')
# agua de la llave
nomar=['Casablanca','Valparaíso','Navidad'];lit=['Cartagena','El Tabo','El Quisco','Algarrobo']
s('llave',[n for n in C if n not in nomar+lit],'M','La autoridad informa que el agua de la llave cumple la norma en toda la región. No encontré los resultados separados para esta comuna.','Authorities report that tap water meets the standard across the region. I found no separate results for this municipality.','siss')
s('llave',['Lo Barnechea','Las Condes','Vitacura'],'P','2.402 análisis sin incumplimientos en estas tres comunas, desde noviembre.','2,402 tests with no violations in these three municipalities since November.','rep')
s('llave',['San Antonio','Santo Domingo'],'P','0,02 mg/L de manganeso el 20 y 21 de diciembre. El límite es 0,1.','0.02 mg/L of manganese on 20 and 21 December. The limit is 0.1.','arm')
s('llave',lit,'M','La sanitaria Esval informa valores bajo el límite para la zona que usa agua del Maipo. No encontré el detalle por comuna.','The utility Esval reports values below the limit in the area supplied from the Maipo. I found no breakdown by municipality.','esv')
# canales de riego
can=[n for n,o in C.items() if o['k'].get('mapocho') or o['k'].get('bajo')]
s('riego',can,'N','No encontré un resultado público de los canales de esta comuna. El Gobierno informó que reabrió las bocatomas tras medir bajo la norma.','I found no public result for this municipality\'s canals. The government said it reopened the intakes after readings below the standard.')
s('riego',['Curacaví','María Pinto','Maipú'],'P','Canal Las Mercedes: hasta 0,564 mg/L de manganeso el 23 de diciembre, sobre la norma de riego de 0,2. Dos días después se ordenó reabrir las bocatomas.','Las Mercedes canal: up to 0.564 mg/L of manganese on 23 December, above the 0.2 irrigation standard. The intakes were ordered reopened two days later.','achi')
s('riego','Padre Hurtado','P','Canal Esperanza Bajo: 3,26 mg/L de manganeso el 22 de diciembre. Canal Las Mercedes: hasta 0,564 el 23. La norma de riego es 0,2.','Esperanza Bajo canal: 3.26 mg/L of manganese on 22 December. Las Mercedes canal: up to 0.564 on the 23rd. The irrigation standard is 0.2.','achi')
s('riego','Talagante','P','Canal Lo Aguirre: 0,422 mg/L de manganeso el 23 de diciembre, sobre la norma de riego de 0,2.','Lo Aguirre canal: 0.422 mg/L of manganese on 23 December, above the 0.2 irrigation standard.','achi')
s('riego','Melipilla','P','Canal Mallarauco: 0,081 mg/L de manganeso el 23 de diciembre, bajo la norma de riego de 0,2.','Mallarauco canal: 0.081 mg/L of manganese on 23 December, below the 0.2 irrigation standard.','achi')
s('riego','Peñaflor','P','Canal Mallarauco: 0,081 mg/L de manganeso el 23 de diciembre, bajo la norma. Canal Romero: 1,19 el 9 de diciembre, sin una medición posterior que haya encontrado.','Mallarauco canal: 0.081 mg/L of manganese on 23 December, below the standard. Romero canal: 1.19 on 9 December, with no later reading that I could find.','achi')
s('riego','El Monte','V','El 9 de diciembre: canal El Paico 1,13 mg/L y canal San Miguel 1,05, unas cinco veces la norma de riego. No encontré resultados posteriores a la mayor descarga.','On 9 December: El Paico canal 1.13 mg/L and San Miguel canal 1.05, about five times the irrigation standard. I found no results after the largest discharge.','dga')
# suelo y cultivos
agr=[n for n,o in C.items() if o['c'] in 'BD']+['Isla de Maipo','San Pedro','San Antonio','Santo Domingo']
s('suelo',agr,'N','No encontré resultados públicos de suelo ni de cultivos para esta comuna.','I found no public soil or crop results for this municipality.')
s('suelo',['Peñaflor','María Pinto','Talagante','Melipilla'],'M','Es zona prioritaria del muestreo oficial de agua, suelo y plantas. No encontré los resultados por comuna.','It is a priority area for official water, soil and plant sampling. I found no results by municipality.','agr')
s('suelo','María Pinto','M','Se informó una lechuga con cobre elevado y muestreo prioritario. No encontré el detalle de los resultados.','One lettuce with high copper and priority sampling were reported. I found no detailed results.','agr')
# pozos y napas
s('pozos',agr,'N','No encontré mediciones públicas de pozos en esta comuna desde el derrame.','I found no public well readings in this municipality since the spill.')
s('pozos',['María Pinto','Melipilla','Talagante','Padre Hurtado','Peñaflor'],'M','Hay agua potable rural a 200 metros o menos del río. Se informó en general que no hay efectos en las captaciones vigiladas, sin decir cuáles.','A rural drinking water system lies within 200 meters of the river. Authorities said monitored wells show no effects, without naming them.','lt')
s('pozos','San Antonio','P','Pozo rural de Cuncumén, antes de tratarse: entre 0,403 y 1,004 mg/L de manganeso el 20 de diciembre. Ese manganeso se conoce hace años y se filtra antes de llegar a las casas.','Cuncumén rural well, before treatment: 0.403 to 1.004 mg/L of manganese on 20 December. This manganese has been known for years and is filtered before reaching homes.','univ')
# sedimentos
s('sed',rio,'N','No encontré análisis públicos del fondo del río en esta comuna.','I found no public riverbed analysis for this municipality.')
s('sed',[n for n in rio if C[n]['r'].get('map')],'M','El Ministerio del Medio Ambiente anunció tres meses de monitoreo hasta la junta con el Maipo, incluida la vida en los sedimentos. Aún no hay resultados.','The Environment Ministry announced three months of monitoring down to the Maipo junction, including life in the sediment. No results yet.','mma')
s('sed',['San Antonio','Santo Domingo'],'M','Científicos de SECOS y la UC tomaron muestras en el estuario el 23 de diciembre. Los resultados están pendientes.','Scientists from SECOS and UC took samples in the estuary on 23 December. Results are pending.','secos')
# peces y vida del río
s('fauna',rio+['Algarrobo','Cartagena','Casablanca','El Quisco','El Tabo','Navidad','Valparaíso'],'N','No encontré análisis públicos de peces ni de otra fauna acuática en esta comuna.','I found no public tests of fish or other aquatic life in this municipality.')
s('fauna','Lo Barnechea','P','Inspección de Sernapesca el 22 de diciembre: no logró capturar peces ni vio peces muertos. El agua del río San Francisco tenía pH 5,38, ácido para la vida acuática.','Fisheries service inspection on 22 December: no fish were caught and no dead fish were seen. San Francisco river water had a pH of 5.38, acidic for aquatic life.','ser')
s('fauna','El Monte','M','Se confirmaron peces muertos en La Patera. No hay una causa oficial ni análisis publicados.','Dead fish were confirmed at La Patera. There is no official cause and no published analysis.','ser')
s('fauna','Las Condes','M','Murieron cisnes, patos y peces en la laguna de un club. Los análisis estaban pendientes y la causa no está establecida.','Swans, ducks and fish died in a club\'s lagoon. Tests were pending and the cause is not established.','golf')
s('fauna',['San Antonio','Santo Domingo'],'N','Pescadores artesanales piden analizar peces, mariscos y algas. No encontré resultados publicados.','Small-scale fishers are asking for tests of fish, shellfish and algae. I found no published results.','pes')
# mar
s('mar',nomar+lit,'N','La simulación muestra rastros muy diluidos cerca de esta costa, pero eso no es una medición. No encontré muestras publicadas.','The simulation shows very dilute traces near this coast, but that is not a measurement. I found no published samples.')
s('mar',['San Antonio','Santo Domingo'],'P','La Armada midió 0,049 mg/L de manganeso el 20 de diciembre, bajo la referencia de 0,2. Hay muestras del 23 y 24 pendientes.','The Navy measured 0.049 mg/L of manganese on 20 December, below the 0.2 reference. Samples from the 23rd and 24th are pending.','arm')
O=['rio','llave','riego','suelo','pozos','sed','fauna','mar']
# los textos repetidos se guardan una vez
T=[];ix={};out={}
for n,r in R.items():
    out[n]={}
    for m in O:
        if m in r:
            k=json.dumps(r[m],ensure_ascii=False)
            if k not in ix: ix[k]=len(T);T.append(r[m])
            out[n][m]=ix[k]
json.dump({'corte':'2026-12-27','textos':T,'comunas':out},open('out/vacios.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
c=Counter(T[i][0] for r in out.values() for i in r.values());print(c,sum(c.values()),len(T))
for n in sorted(out,key=lambda n:-sum(T[i][0]!='P' for i in out[n].values())):print(n,C[n]['c'],''.join(T[out[n][m]][0] if m in out[n] else '·' for m in O),sum(T[i][0]!='P' for i in out[n].values()))
