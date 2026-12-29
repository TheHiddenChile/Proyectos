# Mapocho al Mar: datos, versión 1.0.0

Datos congelados al 2026-12-28. El mapa en línea sigue cambiando; esta carpeta, no. Cada versión nueva lleva otro número.

**Cómo citar:** The Hidden Chile SpA, Aránguiz Cádiz, J. M., & Rivas Ortega, H. (2026). *Mapocho al Mar: observatorio ciudadano del derrame* (versión 1.0.0) [conjunto de datos]. The Hidden Chile SpA. https://github.com/TheHiddenChile/Proyectos/tree/main/mapocho-al-mar

Cita además la fuente original de cada dato, que está en la columna `fuente` o `enlace`.

## Antes de usarlos

- Son datos recopilados, no mediciones propias. Ningún especialista externo los ha revisado todavía.
- Las series vienen de distintos lugares, laboratorios y horas. No las mezcles en una sola.
- En Los Almendros, la DGA obtuvo valores bastante menores que los informados por la empresa en los tres días comunes, a otra hora.
- La norma de riego (NCh 1333) se usa como referencia. No es la norma de agua potable.
- Los datos de terceros conservan las condiciones de su fuente. Los propios están bajo GPL-3.0 o posterior.
- CSV en UTF-8, separados por coma y con punto decimal.

## Diccionario

### `mediciones.csv` (122 filas)

Metales totales en el río Mapocho por día.

| Columna | Qué es |
|---|---|
| `fecha` | Día del muestreo, AAAA-MM-DD |
| `lugar` | San Enrique (captación de agua potable) o Los Almendros (aguas arriba) |
| `metal` | manganeso, cobre o cadmio |
| `mg_L` | Concentración total, miligramos por litro |
| `norma_riego_mg_L` | Máximo para riego, NCh 1333 |
| `tipo` | maximo_del_dia o muestra_puntual. No son comparables sin considerarlo |
| `quien_mide` | Quién hizo o informó la medición |
| `fuente` | Enlace |

### `puntos.csv` (21 filas)

Manganeso en doce lugares, de la mina a la desembocadura, en veces la norma de riego.

| Columna | Qué es |
|---|---|
| `lugar` | Nombre |
| `dato` | alto (mayor encontrado) o ultimo |
| `veces_norma` | Concentración dividida por 0,2 mg/L |
| `fecha` | Día |
| `fuente` | Quién lo informa |
| `enlace` | Enlace |
| `longitud` | WGS84 |
| `latitud` | WGS84 |

### `comunas.csv` (61 filas)

Las 61 comunas y su vínculo con el agua del derrame. Clasificación propia.

| Columna | Qué es |
|---|---|
| `comuna` | Nombre |
| `vinculo` | Categoría propia |
| `km_mapocho` | Kilómetros en que el río la cruza o bordea |
| `km_canales_mapocho` | Kilómetros de canales que nacen del Mapocho |
| `longitud` | Centro aproximado, WGS84 |
| `latitud` | Centro aproximado, WGS84 |

### `que_falta_medir.csv` (149 filas)

Resultados públicos encontrados por comuna, al 2026-12-28. «no_encontrado» no prueba que la medición no exista.

| Columna | Qué es |
|---|---|
| `comuna` | Nombre |
| `medicion` | rio, llave, riego, suelo, pozos, sed (fondo del río), mar o fauna, según el mapa |
| `estado` | publicado, publicado_antes_del_19_dic, sin_resultado_por_comuna o no_encontrado |
| `detalle` | Explicación |
| `fuente` | Enlace |

### `hechos.csv` (16 filas)

Línea de tiempo.

| Columna | Qué es |
|---|---|
| `fecha` | Día |
| `hecho` | Texto |
| `fuente` | Enlace |

### `compromisos.csv` (13 filas)

Pedidos y anuncios públicos, con su estado.

| Columna | Qué es |
|---|---|
| `fecha` | Día del pedido o anuncio |
| `titulo` | Qué |
| `estado` | pendiente, parcial o cumplido |
| `vence` | Plazo, si se conoce |
| `detalle` | Explicación |
| `fuente` | Enlace |

### `areas_protegidas.csv` (16 filas)

Áreas protegidas y parques, según su relación con el agua. Selección propia.

| Columna | Qué es |
|---|---|
| `area` | Nombre |
| `clase` | A en el recorrido, B conectada con la desembocadura, C cerca de la simulación marina, U parque urbano, D vecina sin contacto conocido |
| `detalle` | Explicación |
| `longitud` | WGS84 |
| `latitud` | WGS84 |
| `fuente` | Enlace |

### `ecosistemas.csv` (7 filas)

Siete ecosistemas. Los plazos son posibilidades según otros casos, no un pronóstico.

| Columna | Qué es |
|---|---|
| `ecosistema` | Nombre |
| `evidencia` | 1 fuera de norma, 2 pocas mediciones, 3 primeros análisis bajos, 4 solo simulación |
| `medido` | Qué se midió |
| `semanas` | Qué podría pasar |
| `anos` | Qué podría pasar |
| `decadas` | Qué podría pasar |
| `fuentes` | Enlaces separados por espacio |

### `turismo.csv` (114 filas)

Atractivos de Sernatur cerca del río y la costa, versión 2020. No indica si hoy están abiertos.

| Columna | Qué es |
|---|---|
| `atractivo` | Nombre |
| `comuna` | Nombre |
| `grupo` | naturaleza o cultura |
| `jerarquia` | I internacional, N nacional, R regional, L local |
| `longitud` | WGS84 |
| `latitud` | WGS84 |

`SHA256SUMS` permite comprobar que los archivos no cambiaron.
