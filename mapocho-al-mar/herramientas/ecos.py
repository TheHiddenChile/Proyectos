"""turismo.json (Sernatur) y ecos.json (zona de impacto y ecosistemas)."""
import json,math
from shapely.geometry import LineString,Polygon,MultiPolygon,box
from shapely.ops import unary_union
CM=['Lo Barnechea','Vitacura','Las Condes','Providencia','Recoleta','Independencia','Santiago','Renca','Quinta Normal','Cerro Navia','Pudahuel','Maipú','Padre Hurtado','Peñaflor','Talagante','El Monte','Isla de Maipo','Melipilla','San Pedro','San Antonio','Santo Domingo','Cartagena','El Tabo','El Quisco','Algarrobo','Navidad']
L=[]
for l in open('turismo.txt').read().strip().split('\n'):
    n,c,k,j,p=l.split('|');x,y=p.split('/');L.append([n,CM[int(c)],k,j,-int(x)/1e4,-int(y)/1e4])
json.dump({'fuente':'https://www.sernatur.cl/destinos/','version':'2020','atractivos':L},open('out/turismo.json','w'),ensure_ascii=False,indent=0)
KX=111.32*math.cos(math.radians(33.5));km=lambda p:((p[0]+72)*KX,(p[1]+34.5)*111.32);gr=lambda x,y:[round(x/KX-72,4),round(y/111.32-34.5,4)]
R=json.load(open('out/region.json'));riv={r['n']:r['l'] for r in R['rios'] if r['c']};Z=json.load(open('out/zonas.json'))
def tramo(n,a=-80,b=-60):
    pts=[p for l in riv[n] for p in l if a<=p[0]<=b];return LineString([km(p) for p in pts])
rg=lambda g,t:[[gr(*q) for q in p.simplify(t).exterior.coords] for p in (g.geoms if isinstance(g,MultiPolygon) else [g]) if p.area>1]
M=R['mar'];x0,y0,d,nx,ny=M['malla'];cel=set()
for q in range(4,57):
    f=M['fr'][q]
    for i in range(0,len(f),3): cel|=set(range(f[i],f[i]+f[i+1]))
mar=unary_union([box(*km((x0+(c%nx)*d,y0+(c//nx)*d)),*km((x0+(c%nx+1)*d,y0+(c//nx+1)*d))) for c in cel if y0+(c//nx)*d>-34.35 and y0+(c//nx)*d<-32.8]).buffer(1).buffer(-1)
mar=max(mar.geoms,key=lambda p:p.area) if isinstance(mar,MultiPolygon) else mar
mar=mar.buffer(4).buffer(-6).buffer(3.2)
est=unary_union([Polygon([km(p) for p in r]).buffer(0) for n in('Santuario Humedal Río Maipo','Humedal Urbano Ojos de Mar') for r in Z[n]['g']]).buffer(.7)
B=.9;G={'vegas':tramo('Estero San Francisco').buffer(B),'pre':tramo('Río Mapocho',-70.55).buffer(B),'urb':tramo('Río Mapocho',-70.80,-70.55).buffer(B),'valle':tramo('Río Mapocho',-80,-70.80).buffer(B),'maipo':tramo('Río Maipo, bajo la junta',-71.60).buffer(B),'est':est,'mar':mar,'napa':tramo('Río Mapocho',-70.60,-70.45).buffer(2.2)}
SP='https://www.pagina7.cl/actualidad/alerta-por-derrame-de-los-bronces-cuatro-peces-nativos-estan-en-riesgo-y-uno-esta-en-peligro/'
HER='https://pmc.ncbi.nlm.nih.gov/articles/PMC6837168/';GUA='https://doi.org/10.1002/rra.2944'
E=[
('vegas','1',(-70.352,-33.27),['Esteros y vegas de altura','High mountain creeks and wetlands'],['Estero San Francisco · cordillera','San Francisco creek · Andes'],
 ['Anfibios de altura, como el sapo de pecho espinoso de La Parva, En Peligro y exclusivo de Chile, y plantas de vega.','High mountain amphibians, such as the La Parva spiny-chest frog, Endangered and found only in Chile, and wetland plants.'],
 ['pH 5,38 el 22 de diciembre: agua ácida, bajo lo que necesita la vida acuática.','pH 5.38 on 22 December: acidic water, below what aquatic life needs.'],
 [['Insectos y anfibios del estero, los más expuestos al agua ácida.','Creek insects and amphibians, the most exposed to acidic water.'],['Pueden cambiar las plantas: en Yerba Loca, el pH y el cobre definen cuáles crecen.','Plants may change: in Yerba Loca, pH and copper decide which ones grow.'],['Los tramos junto a una mina suelen ser los últimos en recuperarse.','Stretches next to a mine are usually the last to recover.']],
 [[SP,'Sernapesca, en Página 7'],['https://educacion.mma.gob.cl/wp-content/uploads/2022/05/Mapa-de-Educacion-para-la-Biodiversidad-de-la-Region-Metropolitana-Especies-Emblematicas-y-Ecosistemas-donde-habitan.pdf','Ministerio del Medio Ambiente'],['https://doaj.org/article/6d4ca2c8469c4d6f901bafbdc154e7ab','Ginocchio et al., 2008'],[HER,'Herbst et al., 2018']]),
('pre','1',(-70.475,-33.365),['Río y bosque de precordillera','Foothill river and woodland'],['Lo Barnechea · bosque esclerófilo','Lo Barnechea · sclerophyll woodland'],
 ['El bagrecito, pez nativo Vulnerable, visto en El Arrayán. En las laderas, peumo, boldo y litre: el bosque propio de Chile central.','The bagrecito, a Vulnerable native catfish, seen at El Arrayán. On the slopes, peumo, boldo and litre: the woodland of central Chile.'],
 ['Manganeso sobre la norma de riego todos los días desde el derrame, en San Enrique.','Manganese above the irrigation standard every day since the spill, at San Enrique.'],
 [['El cobre puede afectar la supervivencia y la reproducción de los peces nativos.','Copper can affect the survival and reproduction of native fish.'],['El riesgo está en la ribera. No encontré evidencia de daño al bosque de las laderas.','The risk is on the riverbank. I found no evidence of harm to the woodland on the slopes.'],['Las crecidas pueden volver a mover los metales del fondo.','Floods can stir up metals from the riverbed again.']],
 [[SP,'Sernapesca, en Página 7'],['https://www.gob.cl/reportemapocho/','Reporte Mapocho'],[HER,'Herbst et al., 2018']]),
('urb','1',(-70.672,-33.425),['Río urbano','Urban river'],['Vitacura a Pudahuel · humedal urbano','Vitacura to Pudahuel · urban wetland'],
 ['83 especies de fauna registradas en el humedal urbano, en pleno Santiago.','83 animal species recorded in the urban wetland, in the middle of Santiago.'],
 ['El 4 de diciembre, unas 72 veces la norma de riego junto al Parque de la Familia. No encontré mediciones posteriores allí, ni del fondo del río.','On 4 December, about 72 times the irrigation standard beside La Familia Park. I found no later measurements there, nor of the riverbed.'],
 [['Menos insectos de agua, que son el alimento de aves y peces.','Fewer water insects, which feed birds and fish.'],['Puede retroceder lo avanzado en recuperar flora y fauna.','Progress made in recovering plants and animals may be set back.'],['Los sedimentos pueden guardar metales aunque el agua se vea limpia.','Sediments can hold metals even when the water looks clean.']],
 [['https://mma.gob.cl/declaran-humedal-urbano-a-toda-la-extension-del-rio-mapocho-desde-lo-barnechea-hasta-padre-hurtado-en-la-rm/','Ministerio del Medio Ambiente'],['https://interferencia.cl/articulos/el-dano-ambiental-que-dejo-los-bronces-en-el-mapocho-tres-episodios-de-contaminacion-con','P. Bahamonde, en Interferencia'],['https://www.gobiernosantiago.cl/2026/12/15/informe-del-gobierno-de-santiago-revela-que-el-manganeso-en-el-rio-mapocho-alcanzo-casi-94-veces-el-limite-para-riego/','Gobierno de Santiago']]),
('valle','2',(-70.905,-33.605),['Humedales del valle','Valley wetlands'],['Maipú a El Monte · los peces más amenazados','Maipú to El Monte · the most threatened fish'],
 ['La carmelita, pez En Peligro que solo vive en Chile, registrada en El Monte en 2024. Y la pancora de Papudo, un cangrejo de río En Peligro Crítico, también exclusivo de Chile, con registro en Talagante.','The carmelita, an Endangered fish found only in Chile, recorded in El Monte in 2024. And the Papudo pancora, a Critically Endangered river crab also found only in Chile, recorded in Talagante.'],
 ['Peces muertos en La Patera, sin causa oficial. No encontré análisis públicos posteriores al derrame.','Dead fish at La Patera, with no official cause. I found no public tests since the spill.'],
 [['Muerte o huida de peces y crustáceos.','Fish and crustaceans may die or flee.'],['Los peces pueden volver si el agua mejora. En España regresaron en unos 2 años, pero después ganaron terreno las especies invasoras.','Fish can return if the water improves. In Spain they came back in about 2 years, but invasive species later gained ground.'],['Si una población local desaparece, puede no volver sola: estas especies no viven fuera de Chile.','If a local population disappears, it may not return by itself: these species live nowhere outside Chile.']],
 [[SP,'Sernapesca, en Página 7'],['https://clasificacionespecies.mma.gob.cl/wp-content/uploads/2023/01/Aegla_papudo_18RCE_FINAL.pdf','Ministerio del Medio Ambiente'],[GUA,'De Miguel et al., 2015']]),
('maipo','2',(-71.23,-33.735),['Maipo bajo','Lower Maipo'],['El Monte a Cuncumén','El Monte to Cuncumén'],
 ['Corredor que une los humedales del valle con el mar.','The corridor linking the valley wetlands to the sea.'],
 ['Entre 0,509 y 1,080 mg/L de manganeso, sobre la norma de riego. La DGA lo ve dentro del rango histórico, sin vínculo probado.','Between 0.509 and 1.080 mg/L of manganese, above the irrigation standard. The water authority sees it within the historical range, with no proven link.'],
 [['El agua del Maipo diluye la del Mapocho.','Maipo water dilutes the Mapocho.'],['Puede acumularse metal donde el río corre lento.','Metal may build up where the river runs slowly.'],['Sin una medición previa del fondo, será difícil saber cuánto cambió.','Without earlier riverbed measurements, it will be hard to know how much changed.']],
 [['https://www.biobiochile.cl/static/documentos/2026/12/rio-maipo.pdf','PUCV y UPLA']]),
('est','3',(-71.622,-33.618),['Estuario y lagunas costeras','Estuary and coastal lagoons'],['San Antonio y Santo Domingo','San Antonio and Santo Domingo'],
 ['Más de 180 especies de aves. El pilpilén anida en sus dunas.','More than 180 bird species. The oystercatcher nests in its dunes.'],
 ['Metales bajos en el primer muestreo de la Armada; una de seis muestras superó la referencia de zinc. Es preliminar.','Low metals in the Navy\'s first sampling; one of six samples exceeded the zinc reference. Preliminary.'],
 [['Aves que comen en el barro, expuestas si ese alimento se contamina.','Birds feeding in the mud, exposed if that food is contaminated.'],['Donde se juntan agua dulce y salada, los metales tienden a depositarse.','Where fresh and salt water meet, metals tend to settle.'],['Un estuario británico mostró mejoras 10 a 12 años después de desviar el drenaje ácido.','A British estuary showed improvement 10 to 12 years after acid drainage was diverted.']],
 [['https://media-front.elmostrador.cl/2026/12/INFOTEC-MONITOREO-1-DESEMBOCADURA-RIO-MAIPO.pdf','Armada de Chile'],['https://rvl.uv.cl/entrevistas/12842-un-derrame-de-pocos-dias-no-es-una-emergencia-pasajera-deja-un-dano-permanente','H. Díaz, en Radio U. de Valparaíso'],['https://doi.org/10.1016/j.scitotenv.2025.178726','Dean et al., 2025']]),
('mar','4',(-71.72,-33.40),['Mar costero','Coastal sea'],['Santo Domingo a Valparaíso · y posible hacia Navidad','Santo Domingo to Valparaíso · possibly toward Navidad'],
 ['Pingüino de Humboldt en Algarrobo, bosques de algas y caletas de pescadores.','Humboldt penguins in Algarrobo, kelp forests and fishing coves.'],
 ['Solo hay simulación. No encontré mediciones publicadas de mar abierto, peces ni mariscos.','There is only a simulation. I found no published measurements of open sea, fish or shellfish.'],
 [['El mar diluye mucho: la simulación muestra rastros muy bajos.','The sea dilutes a lot: the simulation shows very low traces.'],['Algas y mariscos pueden acumular metales. Habría que medirlos.','Seaweed and shellfish can accumulate metals. They would need testing.'],['No hay datos para proyectarlo.','There are no data to project this.']],
 [['https://github.com/miguelcarcamov/mapocho_sim','Simulación de M. Cárcamo y otros'],['https://simbio.mma.gob.cl/CbaAP/DownloadDocument/3943','Ministerio del Medio Ambiente']]),
('napa','5',(-70.525,-33.395),['Aguas subterráneas','Groundwater'],['Entrada del Mapocho al valle · franja referencial','Where the Mapocho enters the valley · indicative band'],
 ['Son el agua de pozos y norias, y en la parte baja del valle vuelven a salir hacia el río.','They supply wells, and in the lower valley they flow back into the river.'],
 ['No encontré mediciones de metales en napas de esta zona desde el derrame.','I found no metal measurements in groundwater of this area since the spill.'],
 [['Lo que se infiltra puede tardar más que esto en llegar a un pozo.','What seeps in may take longer than this to reach a well.'],['Según hidrogeólogos, un pozo cercano podría verse afectado por años.','According to hydrogeologists, a nearby well could be affected for years.'],['Una napa se recupera mucho más lento que un río.','Groundwater recovers much more slowly than a river.']],
 [['https://www.timeline.cl/mapocho-fallas-de-contencion-manganeso-y-riesgo-en-las-napas-bajo-analisis-de-expertos-de-la-ucn/','C. Herrera, U. Católica del Norte, en Timeline'],['https://repositorio.uchile.cl/handle/2250/176921','Briceño, 2020, Universidad de Chile'],['https://mma.gob.cl/wp-content/uploads/2017/12/Maipo.pdf','Dirección General de Aguas, 2004']]),
]
out={'zonas':{},'eco':[]}
for i,k,p,n,t,v,m,pl,f in E:
    out['zonas'][n[0]]=dict(g=rg(G[i],.12),z=rg(G[i].buffer(1),.2))
    out['eco'].append(dict(clase=k,p=list(p),nombre=n,tipo=t,texto=m,vive=v,plazos=pl,fuentes=f,fuente=f[0][0]))
out['avistamientos']={'2025':101,'2026':224,'desde':'25 de noviembre al 27 de diciembre','fuente':'https://www.inaturalist.org/projects/rio-mapocho-75c1d6d4-1005-4ac8-9744-7f05c49546d4'}
json.dump(out,open('out/ecos.json','w'),ensure_ascii=False,indent=0)
import os;print({k:len(v['g']) for k,v in out['zonas'].items()},os.path.getsize('out/ecos.json'),len(L))
