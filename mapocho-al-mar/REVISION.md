# Pauta de revisión externa

**Estado: pendiente.** Mapocho al Mar es un aporte de The Hidden Chile SpA, creado por José Miguel Aránguiz Cádiz y el Dr. Humberto Rivas Ortega con datos públicos. Ningún especialista externo lo ha revisado todavía.

## Qué conviene comprobar

| Tema | Qué mirar | Dónde está |
|---|---|---|
| Calidad del agua | ¿Es correcto comparar con 0,2 mg/L (norma de riego), 0,6 mg/L (exigencia para volver a captar) y 0,64 mg/L (mediana de 2026 antes del derrame)? | «El río antes y después», «¿Se está recuperando?» |
| Series de manganeso | La serie principal es San Enrique, leída del gráfico oficial. ¿Es correcto mostrar aparte Los Almendros, que informa la empresa? En los tres días comunes la DGA obtuvo cerca de la mitad, a otra hora. | `datos.json` |
| Color del río | La medición de San Enrique se traslada aguas abajo a 4,7 km/h, sin dilución ni sedimentación. ¿Es aceptable como estimación visual? | `mapa.js`, función `tinte` |
| Mar hasta el 23 de diciembre | ¿Se representa bien la mediana de 100 corridas de mapocho_sim? Se omiten las tres filas del borde norte por acumulación artificial. | `region.json`, `mapa.js`, función `mar` |
| Mar después del 23 de diciembre | Escenario propio con la deriva media del mes anterior. ¿Es razonable mostrarlo o conviene quitarlo? | `herramientas/mar.py` |
| Comunas | ¿Es correcta la separación entre vínculo directo, indirecto, por vigilar y medida regional? | `region.json`, campo `c` |
| Áreas protegidas | ¿Falta alguna? ¿Es correcta su relación con el agua? | `areas.json` |
| Dónde medir primero | ¿Son razonables los cuatro criterios, su escala de 0 a 3 y que pesen lo mismo? | `mapa.js`, función `prioridad` |
| Caudal y metal | ¿Es válido comparar cada día con el 24 de noviembre, con una muestra diaria y el caudal medio? | `extras.js`, función `caudal` |
| Ecosistemas | ¿Es correcta la franja de impacto, la clasificación por evidencia y lo que podría pasar en semanas, años y décadas? ¿Son comparables los casos de otros países? | `ecos.json` |
| Especies y cadena alimentaria | ¿Es correcta la selección, la categoría de cada especie y las relaciones de dieta del esquema? ¿Falta alguna endémica importante? | `especies.json`, `textos.js` (`CAD`) |
| Aguas subterráneas | ¿Es correcta la franja de infiltración y lo que se dice de plazos y pozos? | `textos.js` (`ECX`) |
| Otros metales | ¿Está bien resumido el cobre y el cadmio, y su comparación con la norma de riego? | «El río antes y después» |
| Aves y humedal | Especies, rutas migratorias esquemáticas y recomendaciones al visitar. | «El humedal y sus aves» |
| Salud | ¿Son prudentes y claras las recomendaciones de cada ficha? | `extras.js`, función `ficha` |
| Qué falta medir | ¿Hay resultados públicos que no encontré? | `vacios.json` |

## Límites conocidos

- La serie de San Enrique es el máximo del día hasta el 22 de diciembre y una medición puntual desde el 23.
- El gráfico oficial no dice si el manganeso es total o disuelto.
- El relieve del borde sur poniente, la costa norte y el borde norte es más grueso.
- «No encontré» describe una búsqueda, no prueba que la medición no exista.

## Cómo enviar observaciones

Abre un [*issue*](https://github.com/TheHiddenChile/Proyectos/issues) con el tema, el problema y, si existe, la fuente. Los *issues* son públicos. Cada observación aceptada se corrige y se registra en el historial del repositorio.

El nombre o la institución de quien revise se publica solo con su autorización escrita. Revisar no implica respaldar el proyecto.
