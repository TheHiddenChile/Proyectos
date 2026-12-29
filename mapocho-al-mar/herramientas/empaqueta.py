"""Congela los datos en paquete/ para citarlos. Uso: python3 herramientas/empaqueta.py 1.0.0
CSV en UTF-8, separados por coma y con punto decimal. No sobrescribe una versión distinta sin avisar."""
import csv,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'paquete';O.mkdir(exist_ok=True);V=sys.argv[1]
J=lambda f:json.loads((R/f).read_text('utf8'));d,z,me,pu,co,ar,ec,tu,re_=map(J,('datos.json','vacios.json','metales.json','puntos.json','compromisos.json','areas.json','ecos.json','turismo.json','region.json'))
VIN={'A':'Directo: río y captación de agua potable','B':'Directo: río y riego agrícola','C':'Directo: el río cruza la ciudad','G':'Directo: desembocadura en el mar','D':'Indirecto: canales de riego','E':'Por vigilar','R':'Solo medida regional'}
T={}
def tabla(n,desc,cols,filas): T[n]=(desc,cols);w=csv.writer(open(O/f'{n}.csv','w',newline='',encoding='utf8'));w.writerow([c[0] for c in cols]);w.writerows(filas)
C=lambda *x:[tuple(c.split('|')) for c in x]
emp='Laboratorio autorizado, informado por la empresa a la SMA';M=[]
for k,l,q in (('san_enrique','San Enrique','Aguas Andinas'),('los_almendros','Los Almendros',emp),('dga_los_almendros','Los Almendros','Dirección General de Aguas')):
    M+=[[f,l,'manganeso',v,me['limites']['mn'],'maximo_del_dia' if k=='san_enrique' and f<d['puntual_desde'] else 'muestra_puntual',q,d['fuentes'][k]] for f,v in d[k].items()]
for k,n in (('cu','cobre'),('cd','cadmio')):
    M+=[[f,'Los Almendros',n,v,me['limites'][k],'muestra_puntual',emp,me['fuente']] for f,v in me['series'][k].items()]
    M+=[[f,'Los Almendros',n,v,me['limites'][k],'muestra_puntual','Dirección General de Aguas',me['fuente_dga']] for f,v in me['dga'].get(k,{}).items()]
tabla('mediciones','Metales totales en el río Mapocho por día.',C('fecha|Día del muestreo, AAAA-MM-DD','lugar|San Enrique (captación de agua potable) o Los Almendros (aguas arriba)','metal|manganeso, cobre o cadmio','mg_L|Concentración total, miligramos por litro','norma_riego_mg_L|Máximo para riego, NCh 1333','tipo|maximo_del_dia o muestra_puntual. No son comparables sin considerarlo','quien_mide|Quién hizo o informó la medición','fuente|Enlace'),sorted(M,key=lambda r:(r[2],r[1],r[0])))
tabla('puntos','Manganeso en doce lugares, de la mina a la desembocadura, en veces la norma de riego.',C('lugar|Nombre','dato|alto (mayor encontrado) o ultimo','veces_norma|Concentración dividida por 0,2 mg/L','fecha|Día','fuente|Quién lo informa','enlace|Enlace','longitud|WGS84','latitud|WGS84'),[[p['nombre'][0],k,p[k][0],p[k][1],pu['fuentes'][p[k][2]][0],pu['fuentes'][p[k][2]][2],*p['p']] for p in pu['puntos'] for k in ('alto','ultimo') if p[k]])
tabla('comunas','Las 61 comunas y su vínculo con el agua del derrame. Clasificación propia.',C('comuna|Nombre','vinculo|Categoría propia','km_mapocho|Kilómetros en que el río la cruza o bordea','km_canales_mapocho|Kilómetros de canales que nacen del Mapocho','longitud|Centro aproximado, WGS84','latitud|Centro aproximado, WGS84'),[[o['n'],VIN[o['c']],o['r'].get('map',0),o['k'].get('mapocho',0),*o['p']] for o in re_['comunas']])
EST={'P':'publicado','V':'publicado_antes_del_19_dic','M':'sin_resultado_por_comuna','N':'no_encontrado'}
tabla('que_falta_medir',f"Resultados públicos encontrados por comuna, al {z['corte']}. «no_encontrado» no prueba que la medición no exista.",C('comuna|Nombre','medicion|rio, llave, riego, suelo, pozos, sed (fondo del río), mar o fauna, según el mapa','estado|publicado, publicado_antes_del_19_dic, sin_resultado_por_comuna o no_encontrado','detalle|Explicación','fuente|Enlace'),[[n,k,EST[z['textos'][i][0]],z['textos'][i][1],(z['textos'][i]+['','',''])[3]] for n,c in z['comunas'].items() for k,i in c.items()])
tabla('hechos','Línea de tiempo.',C('fecha|Día','hecho|Texto','fuente|Enlace'),[[e['fecha'],e['es'],e['fuente']] for e in d['eventos']])
tabla('compromisos','Pedidos y anuncios públicos, con su estado.',C('fecha|Día del pedido o anuncio','titulo|Qué','estado|pendiente, parcial o cumplido','vence|Plazo, si se conoce','detalle|Explicación','fuente|Enlace'),[[c['fecha'],c['titulo'][0],{'P':'pendiente','C':'parcial','L':'cumplido'}[c['estado']],c['vence'],c['texto'][0],c['fuente']] for c in co['compromisos']])
tabla('areas_protegidas','Áreas protegidas y parques, según su relación con el agua. Selección propia.',C('area|Nombre','clase|A en el recorrido, B conectada con la desembocadura, C cerca de la simulación marina, U parque urbano, D vecina sin contacto conocido','detalle|Explicación','longitud|WGS84','latitud|WGS84','fuente|Enlace'),[[a['nombre'][0],a['clase'],a['texto'][0],*a['p'],a['fuente']] for a in ar['areas']])
tabla('ecosistemas','Siete ecosistemas. Los plazos son posibilidades según otros casos, no un pronóstico.',C('ecosistema|Nombre','evidencia|1 fuera de norma, 2 pocas mediciones, 3 primeros análisis bajos, 4 solo simulación','medido|Qué se midió','semanas|Qué podría pasar','anos|Qué podría pasar','decadas|Qué podría pasar','fuentes|Enlaces separados por espacio'),[[e['nombre'][0],e['clase'],e['texto'][0],*[p[0] for p in e['plazos']],' '.join(f[0] for f in e['fuentes'])] for e in ec['eco']])
tabla('turismo','Atractivos de Sernatur cerca del río y la costa, versión 2020. No indica si hoy están abiertos.',C('atractivo|Nombre','comuna|Nombre','grupo|naturaleza o cultura','jerarquia|I internacional, N nacional, R regional, L local','longitud|WGS84','latitud|WGS84'),[[n,c,'naturaleza' if k=='S' else 'cultura',j,x,y] for n,c,k,j,x,y in tu['atractivos']])
filas=lambda n:sum(1 for _ in csv.reader(open(O/f'{n}.csv',encoding='utf8')))-1
json.dump({'name':'mapocho-al-mar','title':'Mapocho al Mar: datos','version':V,'created':d['corte'],'licenses':[{'name':'GPL-3.0-or-later'}],'contributors':[{'title':'The Hidden Chile SpA','role':'publisher'},{'title':'José Miguel Aránguiz Cádiz','role':'author','organization':'The Hidden Chile SpA'},{'title':'Humberto Rivas Ortega','role':'author'}],'resources':[{'name':n,'path':f'{n}.csv','description':D,'encoding':'utf-8','schema':{'fields':[{'name':a,'description':b} for a,b in c]}} for n,(D,c) in T.items()]},open(O/'datapackage.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
(O/'LEEME.md').write_text(f"""# Mapocho al Mar: datos, versión {V}

Datos congelados al {d['corte']}. El mapa en línea sigue cambiando; esta carpeta, no. Cada versión nueva lleva otro número.

**Cómo citar:** The Hidden Chile SpA, Aránguiz Cádiz, J. M., & Rivas Ortega, H. (2026). *Mapocho al Mar: observatorio ciudadano del derrame* (versión {V}) [conjunto de datos]. The Hidden Chile SpA. https://github.com/TheHiddenChile/Proyectos/tree/main/mapocho-al-mar

Cita además la fuente original de cada dato, que está en la columna `fuente` o `enlace`.

## Antes de usarlos

- Son datos recopilados, no mediciones propias. Ningún especialista externo los ha revisado todavía.
- Las series vienen de distintos lugares, laboratorios y horas. No las mezcles en una sola.
- En Los Almendros, la DGA obtuvo valores bastante menores que los informados por la empresa en los tres días comunes, a otra hora.
- La norma de riego (NCh 1333) se usa como referencia. No es la norma de agua potable.
- Los datos de terceros conservan las condiciones de su fuente. Los propios están bajo GPL-3.0 o posterior.
- CSV en UTF-8, separados por coma y con punto decimal.

## Diccionario

"""+'\n'.join(f"### `{n}.csv` ({filas(n)} filas)\n\n{D}\n\n| Columna | Qué es |\n|---|---|\n"+'\n'.join(f'| `{a}` | {b} |' for a,b in c)+'\n' for n,(D,c) in T.items())+"\n`SHA256SUMS` permite comprobar que los archivos no cambiaron.\n",'utf8')
F=sorted(p for p in O.iterdir() if p.name!='SHA256SUMS');(O/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in F))
print({n:filas(n) for n in T})
