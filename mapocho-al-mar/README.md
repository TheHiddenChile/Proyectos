# Mapocho al Mar

Observatorio ciudadano en 3D del derrame de la mina Los Bronces (Chile, 2026): del globo terráqueo a la cuenca, y del Mapocho al Pacífico, comuna por comuna y día a día.

El objetivo de este panel es contribuir a registrar, integrar y difundir antecedentes sobre el trayecto de los ríos Mapocho y Maipo.

**Ver el mapa:** https://thehiddenchile.github.io/Proyectos/mapocho-al-mar/

Un aporte de The Hidden Chile SpA, creado por [José Miguel Aránguiz Cádiz](https://www.linkedin.com/in/jos%C3%A9-ar%C3%A1nguiz/) y el [Dr. Humberto Rivas Ortega](https://www.linkedin.com/in/humberto-rivas-ortega-00b70834/). No representa a ninguna universidad ni organismo público. No es una fuente oficial ni reemplaza los avisos de las autoridades de salud.

## Qué muestra

- 61 comunas de tres regiones: 21 con vínculo con el agua del derrame, 11 por vigilar y 29 cubiertas solo por la alerta sanitaria y la emergencia agrícola de la Región Metropolitana.
- Ríos, canales de riego, bocatomas y origen del agua potable.
- Línea de tiempo desde el 25 de noviembre de 2026. Avanza sola: llega al menos diez días más allá del último dato.
- Un aviso automático cuando la última medición del río tiene más de dos días.
- Qué falta medir: ocho tipos de medición en 32 comunas, con su fuente y una solicitud de transparencia lista para copiar.
- El mar, separando medición, simulación y escenario.
- Áreas protegidas y parques, con su contorno y su relación con el agua.
- Ecosistemas: especies en juego, cadena alimentaria, aguas subterráneas, por dónde pasó el agua, qué se midió y qué podría pasar en semanas, años y décadas.
- Turismo: atractivos oficiales cerca del río y la costa, balnearios históricos y cierres.

Un vínculo no significa que el agua de la llave esté contaminada. Los análisis publicados cumplen la norma chilena.

## Qué es dato y qué no

| Elemento | Tipo |
|---|---|
| Barras de manganeso | Serie oficial de la captación San Enrique (Aguas Andinas, en el Reporte Mapocho). Máximo del día hasta el 22 de diciembre; después, una medición puntual |
| Color del río en el tiempo | Estimación: serie de San Enrique trasladada aguas abajo |
| Mar hasta el 23 de diciembre | Simulación de mapocho_sim (mediana de 100 corridas) |
| Mar desde el 23 de diciembre | Escenario propio con la deriva promedio del mes anterior |
| Qué falta medir | Revisión propia de fuentes públicas. «No encontré» no prueba que la medición no exista |
| Comunas por vigilar | Cruce propio, sin mediciones que confirmen un daño |
| Zona de impacto en ecosistemas | Franja referencial propia. Los plazos son posibilidades, según casos estudiados en otros ríos; no son un pronóstico |
| Atractivos turísticos | Registro de Sernatur, publicado como dato abierto (CC0) por el Ministerio del Medio Ambiente. No indica si hoy están abiertos |

La fecha de corte está en `datos.json`. Cada actualización se propone en un *pull request* y el autor la aprueba antes de publicarla.

## Archivos

- `index.html`, `mapa.js`, `textos.js`: la página. Todos los textos, en español e inglés, están en `textos.js`.
- `datos.json`: fecha de corte, mediciones diarias y hechos, cada uno con su fuente. `san_enrique` es la serie principal; `los_almendros`, la que entrega la empresa a la SMA; `dga_los_almendros`, el contraste de la DGA. Cambia en la actualización diaria.
- `visita.json`: lugares abiertos, con cuidado o cerrados (`A`, `R`, `C`), con fecha de revisión. Conviene revisarlo a diario: pasados dos días, el panel avisa que puede estar desactualizado.
- `agua_rural.json`: sistemas de agua potable rural a menos de 5 km del recorrido y su resultado publicado, si existe. Lo genera `herramientas/agua_rural.py`.
- `vacios.json`: qué resultados públicos hay por comuna. Estados: `P` publicado y posterior al 19 de diciembre, `V` publicado pero anterior, `M` tomado o informado sin detalle por comuna, `N` no se encontró. `textos` guarda cada estado con su explicación y fuente; `comunas` apunta a esa lista.
- `extras.js`: buscador y ficha por comuna, impresión, historia guiada, antes y después, recuperación, humedal, reloj de respuestas, reportes, avisos, descarga de datos y lectura fácil.
- `recuperacion.json`: señales de que el río vuelve a su estado anterior. Mismos estados que `compromisos.json`.
- `cambios.json`: novedades por comuna (`"*"` es para todas). Con ellas se generan `avisos.xml` y `avisos/<comuna>.xml`, en formato Atom.
- `terreno_m.jpg`, `globo_m.jpg` y `relieve_m.json`: versiones livianas para celular o ahorro de datos.
- `compromisos.json`: pedidos y anuncios públicos. `P` pendiente, `C` cumplido en parte, `L` cumplido.
- `areas.json`: áreas protegidas y parques según su relación con el agua. `A` en el recorrido, `B` conectada con la desembocadura, `C` la simulación marina pasa a menos de 4 km, `U` parque urbano con cierres, `D` vecina sin contacto conocido.
- `esencial.json`: preguntas y respuestas de la vista general. Revisar cada vez que cambie un dato.
- `modos.js`: vista general y vista profesional, y controles plegables del mapa. `?modo=pro` abre la profesional.
- `resultados.json`: análisis tomados, anunciados u ordenados que aún no se publican, con su fecha esperada.
- `caudal.json`: caudal medio diario del Mapocho en Los Almendros.
- `pulso.json`: sensores de la DGA por hora y muestras desde 1980 en Los Almendros. Se crea con `herramientas/pulso.py`.
- `zonas.json`: contornos simplificados de las áreas de `areas.json` y una franja a su alrededor.
- `especies.json`: especies destacadas, con categoría de conservación, si viven solo en Chile, dónde se registraron y su fuente.
- `ecos.json`: siete ecosistemas y las aguas subterráneas, con su zona, lo medido, tres plazos y sus fuentes; y observaciones de iNaturalist de 2025 y 2026.
- `citas.json`: fichas en formato APA de todas las fuentes. Se genera con `python3 herramientas/citas.py`; ahí se agrega cada fuente nueva. En los textos, `{c:CLAVE}` pone la cita y `{c:OWN}`, «elaboración propia».
- `turismo.json`: atractivos de Sernatur: nombre, comuna, grupo (`S` naturaleza, `Q` cultura), jerarquía, longitud, latitud y tipo. `fiestas`: selección de fiestas del río y la costa. `ribera`: atractivos a unos 150 metros de la ribera o en la desembocadura (`herramientas/ribera.py`).
- `vida.json`: cierres y reaperturas (`T`) y balnearios históricos (`H`).
- `puntos.json`: manganeso en doce lugares, en veces la norma de riego: valor más alto y último, con fecha y fuente.
- `metales.json`: cobre y cadmio total en Los Almendros, primera muestra de cada día, con su norma de riego y el contraste de la DGA.
- `qr/`: un código QR para el mapa y otro por comuna.
- `paquete/`: datos congelados para citar, en CSV, con diccionario. Se crea con `python3 herramientas/empaqueta.py VERSION`.
- `reportes.json`: reportes ciudadanos ya revisados: `{"p": [longitud, latitud], "texto": ["español", "inglés"]}`.
- `region.json`: comunas, ríos, canales, bocatomas, costa y mar.
- `relieve.json`: alturas divididas por 5. `terreno.jpg`, `entorno.jpg` y `entorno.json`: imagen del relieve y contexto hasta el horizonte. `mundo.json`: países y Chile.
- `herramientas/`: programas con que se armaron los datos, como referencia. Requieren descargar antes las fuentes y ajustar las rutas.

Para verlo en tu computador: `python3 -m http.server` en esta carpeta y abre `http://localhost:8000`.

## Orden de las fuentes

1. El documento original de quien midió o decidió: laboratorio de la DGA, Reporte Mapocho, SMA (SNIFA), ACHIPIA, SISS, Minsal, Diario Oficial y Ley Chile.
2. Universidades y centros de investigación.
3. Prensa, solo si no se encuentra lo anterior. El panel lista esos casos en «¿Qué tan sólidas son las fuentes?».

Si hay un dato de la empresa y otro de un organismo independiente, se muestran los dos y se dice quién midió cada uno.

Referencias de apoyo: [OMS, manganeso en agua potable](https://cdn.who.int/media/docs/default-source/wash-documents/water-safety-and-quality/chemical-fact-sheets-2022/manganese-fact-sheet-2022.pdf), [FAO, calidad del agua para riego](https://www.fao.org/4/t0234e/t0234e06.htm), [Universidad de Chile, Ciencias Agronómicas](https://agronomia.uchile.cl/noticias/248759/descargas-de-los-bronces-al-rio-mapocho-implicancias-para-la-agricultura-) y estudios de la cuenca alta del Mapocho (doi: 10.1016/j.jhydrol.2020.125063, 10.1016/j.scitotenv.2021.147266, 10.1016/j.chemosphere.2020.127318; se consultó el resumen).

Los Almendros: primera muestra de cada día. Diez días (25 de noviembre al 2 de diciembre, 7 y 8 de diciembre) vienen del documento 35 del expediente MP-016-2026 de la SMA, según la extracción de [mapocho_sim](https://github.com/mvillalobosc/mapocho_sim).

## Actualizar los datos

1. Agrega en `datos.json` la medición o el hecho, con fuente `https://`, y cambia `corte`.
2. Revisa con `python3 herramientas/validar.py`. Los errores impiden publicar; los avisos piden confirmar.
3. Si el cambio importa a una comuna, agrégalo a `cambios.json` y corre `python3 herramientas/avisos.py`.
4. No reemplaces una medición publicada sin explicar por qué.

Si cambias `mapa.js`, `textos.js` o `extras.js`, corre `python3 herramientas/version.py` antes de publicar.

## Enlaces directos

- Mapa en 2D, sin necesidad de aceleración gráfica: `#plano`. Aparece solo cuando el equipo no puede abrir el 3D.
- Versión para insertar en otra página: `?mini`, sola o con comuna: `?mini#comuna=el-monte`.
- Una comuna: `#comuna=el-monte`. La historia guiada: `#historia`.

## Resumen semanal

`python3 herramientas/resumen.py CARPETA` crea una imagen y borradores de texto para redes con los datos vigentes. No publica nada. Usa la tipografía Montserrat, incluida en `herramientas/fuentes/` con licencia OFL.

## Reportes ciudadanos

Llegan por un formulario de Google que solo ve el autor. Si se vacía `CANAL.form` en `extras.js`, se usan los *issues* de GitHub, que son públicos. Antes de pasar uno a `reportes.json`, confirma lugar, fecha y contenido, y no publiques datos personales. Un reporte no prueba la causa de lo observado.

## Revisión externa

Pendiente. La pauta para especialistas está en [REVISION.md](REVISION.md).

## Fuentes y licencias

- Simulación marina, canales y trazado de ríos: [mapocho_sim](https://github.com/miguelcarcamov/mapocho_sim), de M. Cárcamo, M. Villalobos y J. Álvarez (USACH), GPL-3.0-or-later. Canales originales: Comisión Nacional de Riego.
- Ríos: © colaboradores de OpenStreetMap, [ODbL](https://www.openstreetmap.org/copyright).
- Relieve y ríos menores: [mapochoverde-web](https://github.com/vaiciant/mapochoverde-web) y [visor-cuenca-maipo](https://github.com/fmirandaa68/visor-cuenca-maipo), a partir de Terrain Tiles (Mapzen, AWS); el resto, UIT-R P.1511.
- Comunas: Biblioteca del Congreso Nacional, vía [chile-geojson](https://github.com/caracena/chile-geojson). Costa: GSHHG. Países: Natural Earth. Relieve del globo: UIT-R P.1511. Motor 3D: [three.js r128](lib/LICENSE-three.txt) (MIT).
- Contornos de áreas protegidas y humedales urbanos: SIMBIO, Ministerio del Medio Ambiente, consultado el 29-12-2026 (`herramientas/limites.py`). Los dos parques urbanos: © colaboradores de OpenStreetMap, ODbL.
- Caudal en Los Almendros: Dirección General de Aguas, provisorio; recopilado por Minería Transparente y [Guillermo A. Olivares](https://github.com/gaolivaresm/mapocho-2026), CC BY 4.0.
- Agua potable rural: registro de la Dirección de Obras Hidráulicas, vía [mapocho-maipo-data](https://github.com/Saryace/mapocho-maipo-data) (MIT). Resultados: [Vigilancia de la calidad del agua](https://repositoriodeis.minsal.cl/Publicaciones/vigilancia_calidad_de_aguas.html), Ministerio de Salud, datos preliminares, consultados el 30-12-2026.
- Turismo: [atractivos turísticos de Sernatur](https://lineasdebasepublicas.mma.gob.cl/datos_abiertos/dataset/atractivos-turisticos), versión 2020.
- Observaciones de especies: proyecto RIO MAPOCHO en [iNaturalist](https://www.inaturalist.org/projects/rio-mapocho-75c1d6d4-1005-4ac8-9744-7f05c49546d4). Solo se usan conteos.
- Calidad del agua: [Laboratorio Ambiental de la DGA](https://sniaqa.mop.gob.cl/informes-laboratorio-ambiental/), [Reporte Mapocho](https://www.gob.cl/reportemapocho/), ACHIPIA, PUCV y UPLA. Parte de la recopilación por punto viene de mapocho_sim.
- Prensa y organismos: enlazados en el panel, en "Fuentes y límites".

## Derechos

© 2026 The Hidden Chile SpA. Creado por José Miguel Aránguiz Cádiz y el Dr. Humberto Rivas Ortega. El diseño, los textos, la clasificación de comunas y el código propios se publican bajo [GPL-3.0 o posterior](LICENSE), con los [términos adicionales de atribución](NOTICE.md). Los datos de terceros conservan las condiciones de su fuente.

## Idiomas

Español, inglés y portugués de Brasil (`?idioma=es`, `en` o `pt`). Español e inglés van en pares dentro del código y los datos. El portugués está en `pt.json`, donde la clave es el texto en español: al cambiar un texto en español hay que cambiar también su clave. Si falta una traducción se ve el español, y `validar.py` lo avisa.

## Mapa 2D y fiabilidad del 3D

`mapa2d.js` muestra los mismos datos sobre un mapa a escala, con regla, coordenadas UTM y vista doble. `herramientas/fiabilidad.py` compara las alturas y el trazado del modelo 3D con las estaciones de la Dirección General de Aguas y la red oficial de ríos, y guarda el resultado en `fiabilidad.json`.

Créditos: [Leaflet](https://leafletjs.com) 1.9.4 (BSD-2). Calles: © [colaboradores de OpenStreetMap](https://www.openstreetmap.org/copyright). Satélite: [Sentinel-2 cloudless 2016](https://cloudless.eox.at) de EOX IT Services GmbH, CC BY 4.0, contiene datos Copernicus Sentinel modificados de 2016 y 2017. Estaciones y red de ríos: [mapocho-maipo-data](https://github.com/Saryace/mapocho-maipo-data), MIT.

## Cómo citar

The Hidden Chile SpA, Aránguiz Cádiz, J. M., & Rivas Ortega, H. (2026). *Mapocho al Mar: observatorio ciudadano del derrame* (versión 1.0.0) [mapa interactivo y datos]. https://thehiddenchile.github.io/Proyectos/mapocho-al-mar/

## Seguridad

La página no usa cookies y no pide datos personales. Trae un contador de visitas ([GoatCounter](https://www.goatcounter.com), código abierto), que se apaga dejando vacía `CUENTA` en `visitas.js`: registra país o región aproximados, idioma, navegador, pantalla y sitio de origen, y no cuenta a quien pide no ser rastreado. La comuna que sigues, el idioma y la lectura fácil se guardan solo en tu navegador. Un reporte sale de la página solo si lo envías en el formulario de Google. Sus programas se sirven desde este mismo repositorio, y una política de seguridad de contenido bloquea los de terceros. Lo externo son la tipografía, de Google Fonts; los fondos Calles (OpenStreetMap) y Satélite (EOX) del mapa 2D, solo si se abren; y el contador, si está activo. Todos reciben la dirección IP del visitante. Para informar una falla, ver [SECURITY.md](SECURITY.md).

## Correcciones

Si encuentras un error, abre un *issue* con la fuente correcta.

---

**English:** 3D citizen observatory of the Los Bronces mine spill in Chile, from the Andes to the Pacific. It separates measurements, simulations and scenarios. The map itself is available in English. Not an official source.
