# Spike #1 · AESAN como fuente de alimentos para Foodex

| | |
|---|---|
| Issue | #1 `spike(datos): probar AESAN como fuente de alimentos para Foodex` |
| Rama | `feature/1-spike-aesan` |
| Fecha de la investigación | 27 y 28/11/2026 |
| Alcance | Solo viabilidad. No autoriza integrar AESAN, importar datos ni cambiar la arquitectura |
| Actualización | 14/12/2026: resolución de AESAN del 11/12/2026 (#24). Ver el [apartado 10](#10-actualización-resolución-de-aesan-11122026); prevalece sobre lo anterior donde lo contradiga |
| Script | [`scripts/spikes/explorar_aesan.py`](../../scripts/spikes/explorar_aesan.py) (solo lectura, biblioteca estándar de Python) |

Cada respuesta lleva su grado de certeza, según la norma A2 de `AGENTS.md`:

- **Lo sé**: comprobado, con la fuente o el comando.
- **Lo supongo**: deducción no comprobada.
- **No lo sé**: sin evidencia, con una forma de averiguarlo.

---

## 1. La fuente

| | |
|---|---|
| Organismo | Agencia Española de Seguridad Alimentaria y Nutrición (AESAN) |
| Página oficial | <https://www.aesan.gob.es/datos-abiertos/alimentos-y-bebidas> |
| Archivo | `BasedatosWeb.xlsx`: <https://www.aesan.gob.es/dam/jcr:5f9691b8-10dc-4c23-9963-9b4e829308eb/BasedatosWeb.xlsx> |
| Tamaño y huella | 12.218.665 bytes · SHA-256 `027fcd9022075e592b2292f9fd3b3bad35ed7c31d9412a76ac3e821547675cb2` |
| Fecha | `Last-Modified` en el servidor: 27/11/2025. Metadatos internos: creado el 28/03/2025, modificado el 29/07/2025 |
| Informe metodológico | «Informe sobre la base de datos de alimentos y bebidas comercializados en España en 2022», AESAN, 2025, NIPO 236-25-012-2, 188 páginas: <https://www.aesan.gob.es/dam/jcr:c0653dfc-cf6d-44e9-a0ac-c29e0897f64a/INFORME_SOBRE_LA_BASE_DE_DATOS.pdf> |
| Anuncio | <https://aesan.gob.es/actualidad/actualidad-noticias/Nota_Datos_abiertos> |
| Condiciones de uso | Aviso legal: <https://www.aesan.gob.es/aviso-legal> |

**Procedencia de los datos** (informe, pp. 15–17):

- AESAN definió los criterios y las 20 categorías.
- Kantar Worldpanel (Taylor Nelson Sofres, S.A.U.) eligió los productos con más volumen de ventas y **copió la información de su etiquetado** entre el 15/08/2022 y el 05/11/2022.
- La cuota de mercado sale del panel de 12.500 hogares de Kantar, del 06/11/2021 al 05/11/2022.
- Se dejaron fuera los productos de temporada, como los de Navidad.

**Dónde está la copia local.** El archivo original no se sube al repositorio.
Se guarda fuera de él, en el servidor de desarrollo:

```text
~/datos/foodex/aesan/2022/
├── BasedatosWeb.xlsx                    (el Excel, tal cual se descargó)
├── INFORME_SOBRE_LA_BASE_DE_DATOS.pdf   (el informe metodológico)
└── SHA256SUMS                           (huellas para comprobar que no han cambiado)
```

Para comprobar las huellas: `cd ~/datos/foodex/aesan/2022 && sha256sum -c SHA256SUMS`.
Si se pierde la copia, se vuelve a descargar con los enlaces de la tabla de arriba
y se compara la huella del Excel. Si no coincide, AESAN ha cambiado el archivo y
este informe ya no lo describe.

## 2. Respuestas a las preguntas del ticket

| ID | Pregunta | Respuesta | Certeza y fuente |
|---|---|---|---|
| P01 | ¿Cuántos productos? | **29.575** en la hoja `Tabla1` y **29.573** en la hoja `DATOS`. Comparten 29.571 EAN | **Lo sé**: `explorar_aesan.py comparar` |
| P02 | ¿Nombre y marca? | Sí: nombre comercial, marca, fabricante (solo `Tabla1`), submarca (solo `Tabla1`) y denominación legal. 7.199 marcas y 2.976 fabricantes. Falta el nombre comercial en 462 filas (1,6 %) y 1.010 llevan la marca «SIN MARCA» | **Lo sé**: `resumen` |
| P03 | ¿EAN/GTIN? | **Sí, en el 100 % de las filas.** Ningún EAN se repite dentro de una misma hoja y todos tienen el dígito de control válido. Hay 27.817 de 13 dígitos, 1.738 de 8 (sobre todo Lidl y Aldi) y 20 de 12. 23.390 empiezan por 84 (GS1 España) y 188 de 13 dígitos empiezan por 2 (uso interno o peso variable) | **Lo sé**: `resumen` |
| P04 | ¿Qué nutrientes? | Ver la sección 4: los 7 obligatorios más kJ, y fibra parcial | **Lo sé** |
| P05 | ¿Por 100 g, 100 ml o ración? | **Por 100 g o 100 ml**, según las cabeceras de `DATOS` y el informe (p. 16). **Ningún campo indica cuál de las dos unidades aplica** a cada producto. **No hay ración**: la columna `Tamañoporción` está vacía en el 100 % de las filas | **Lo sé** |
| P06 | ¿Formato? | Un `.xlsx` con dos hojas. `Tabla1` está oculta y es una tabla de Power Query de 31 columnas; `DATOS` es la visible, con 19 columnas y un título en la fila 1 | **Lo sé**: `xl/workbook.xml` del archivo |
| P07 | ¿Hay API? | No se ha encontrado. AESAN ofrece el Excel y una visualización en Power BI. Tampoco aparece en datos.gob.es | **Lo supongo**: la búsqueda en datos.gob.es fue solo por título. Para confirmarlo, preguntar a AESAN |
| P08 | ¿Licencia? | No hay una licencia propia del conjunto de datos. Se aplica el aviso legal del portal: se permite reproducir, modificar, distribuir y comunicar la información, **con uso comercial incluido**, «salvo indicación expresa en contrario», con tres condiciones: (1) no desnaturalizar el contenido, (2) citar la fuente y (3) citar la fecha de la última actualización | **Lo sé**: aviso legal |
| P09 | ¿Sirve para un TFG? ¿Y para una app pública? | Para el TFG, sí: cumple las condiciones citando la fuente y la fecha. Para una app pública, las condiciones también lo permiten, pero AESAN «declina toda responsabilidad» por errores y recuerda que la veracidad de la etiqueta corresponde al operador económico | TFG: **lo supongo** con mucha confianza. App pública: **lo supongo**, no es una opinión jurídica |
| P10 | ¿Qué porcentaje está completo? | **94,4 %** en `Tabla1` (27.917 registros con los 8 valores de etiqueta numéricos). El hueco está casi todo en fruta y verdura fresca: 1.422 registros sin energía | **Lo sé**: `resumen` |
| P11 | ¿Duplicados, ausentes o incoherencias? | Ver las secciones 3 y 5 | **Lo sé** |
| P12 | ¿Cuándo se recogieron? | Etiquetas del 15/08 al 05/11/2022. Publicación en julio de 2025. AESAN lo llama «punto de partida» de un sistema que se actualizará periódicamente (informe, pp. 8 y 13), pero **no hay fecha de una nueva edición** | Fechas: **lo sé**. Actualizaciones: **no lo sé**; se puede preguntar a AESAN o seguir la acción europea JA PreventNCD (informe, p. 13) |
| P13 | ¿Qué supermercados y marcas? | Las cadenas solo aparecen a través de su **marca de distribuidor**: fabricante `PL-<cadena>-FB` en 14.099 filas (47,7 %). Por orden: Carrefour (2.173), Lidl (1.613), Mercadona (1.471), Dia (949), Aldi (932), Eroski (840), El Corte Inglés (840), Alcampo (778), Consum (613), Bon Preu, Ahorramas, IFA, Euromadi, Bon Àrea, Froiz, Spar, Alimerka y «Resto» (803). Las marcas de fabricante con más filas son Nestlé (413), Mondelez (268), Danone (242) y Lactalis (197). **Ningún campo dice en qué supermercado se vende un producto** | **Lo sé**: `resumen` |

## 3. Comparativa entre las dos hojas

Se hizo antes del resto del análisis, a petición del responsable, para no
contar dos veces el mismo producto. Comando: `explorar_aesan.py --xlsx RUTA comparar`.

### 3.1 Las dos hojas son dos versiones de los mismos productos

- 29.571 EAN están en las dos hojas. **Juntar las dos hojas duplicaría casi todo el catálogo**, así que hay que elegir una.
- 4 EAN solo están en `Tabla1` y 2 solo en `DATOS`. Dos de ellos son el mismo producto con otro EAN:

| `Tabla1` | `DATOS` | Producto | Diferencia |
|---|---|---|---|
| 8433329026284 | 8422241804087 | El Corte Inglés loncha edam natural | grasas saturadas |
| 8480000291349 | 8437001893072 | Aragonesa harina integral uso común | sal |
| 8427163080014 | — | Nortindal tinta calamar | solo en `Tabla1` |
| 8436009678148 | — | El Horno de Mercadona croissant natural surtido | solo en `Tabla1` |

### 3.2 Mismo EAN en las dos hojas, pero con valores distintos

| Campo | Filas distintas | Tipo de diferencia |
|---|---:|---|
| Fuente | 29.571 | Errata: «Kantar Wordlpanel» en `Tabla1`, «Kantar Worldpanel» en `DATOS` |
| Denominación legal | 29.571 | `DATOS` en mayúsculas. Sin contar mayúsculas, tildes ni espacios siguen siendo distintas 3.751 |
| Ingredientes | 28.954 | Mayúsculas. Sin contarlas, siguen siendo distintas 49 |
| Marca | 9.237 | `DATOS` acorta la marca a la principal: «DIA DELICIOUS» pasa a «DIA» en 7.216 casos |
| Nombre comercial | 330 | Por ejemplo, «YOGUR NATURAL NATURAL» pasa a «YOGUR NATURAL» |
| Subcategoría | 33 | Reclasificaciones, como dulce de leche que pasa de «Bebidas vegetales» a «Leche condensada» |
| Energía kcal | 753 | 715 difieren en 1 kcal o menos y 35 en más de 10 |
| Energía kJ | 728 | 690 en 1 kJ o menos y 36 en más de 10 |
| Proteínas | 106 | 35 en más de 10 g |
| Sal | 148 | 13 en más de 10 g |
| Grasas, saturadas, hidratos y azúcares | 32 a 63 cada una | — |

En total, **1.138 EAN tienen alguna diferencia en los nutrientes**.

**Ejemplos que se pueden comprobar con `ver <EAN>`:**

| EAN | Producto | `Tabla1` | `DATOS` | Qué parece |
|---|---|---|---|---|
| 8411276010174 | El Gallo Rojo patata frita | grasa 5,1 · saturadas 44 | grasa 44 · saturadas 5,1 | Columnas intercambiadas en `Tabla1` |
| 8480017233905 | Dia lasaña boloñesa | grasa 92 · proteína 72 | grasa 9,2 · proteína 7,2 | Coma decimal mal puesta en `Tabla1` |
| 8480000849304 | Mercadona bizcocho cacao | 0 kcal | 452 kcal | Valor perdido en `Tabla1` |
| 8413481020504 | Maylink zumo de manzana | sal 25 · azúcares 25 | sal 0,0123 · azúcares 10 | Valores desplazados en `Tabla1` |
| 8480000101990 | (nata Hacendado) | nombre «JUNGLY YOGUR NATURAL», subcategoría *Nata* | nombre «HACENDADO NATA PARA COCINAR» | Nombre asignado a otro EAN en `Tabla1` |

**Lo que se deduce:**

- En `Tabla1` hay 71 filas cuyo nombre comercial no contiene la primera palabra
  de su marca, y **58 de ellas son de la subcategoría *Nata***: yogures de otras
  marcas en EAN que en `DATOS` son natas de esa marca. **Lo supongo**: los
  nombres están desplazados. Es una heurística y no se ha revisado fila a fila.
  En `DATOS` el patrón baja a 6 filas en *Nata*, también con yogures, como
  «ALTEZA YOGUR CON FRUTAS FRESA» con la marca KAIKU.
- De los 202 EAN con diferencias grandes (más de 1 unidad, o un valor frente a un hueco), **`DATOS` cuadra mejor con el cálculo 9·G + 4·HC + 4·P en 69, `Tabla1` en 17, y en 108 da igual**.
- En las diferencias de 1 kcal o menos, `DATOS` lleva decimales: 405 pasa a 405,2 y 3 kJ / 1 kcal pasa a 3,16 kJ / 0,73 kcal.

**Lo supongo:** `DATOS` es la versión revisada y publicada por AESAN, y `Tabla1`
la consulta de origen sin corregir. Lo apoyan cuatro cosas: es la hoja visible,
lleva el título de la base de datos y corrige casi todos los errores evidentes.

**No lo sé:** si eso es oficial. Ni la web ni el informe explican las dos hojas.
Habría que preguntárselo a AESAN.

Pero `DATOS` **no está libre de errores**:

- Tiene 296 casos con una relación kJ/kcal fuera de rango, más que los 279 de `Tabla1`.
- Le faltan columnas que solo están en `Tabla1`: fabricante, fibra, sodio y cuota de mercado.
- Tiene una incoherencia propia: un producto, «EMICELA APERITIVO», tiene la subcategoría «Otros fritos (snacks)» pero el `IdSubcategoria` 16, que corresponde a «Galletas saladas».

### 3.3 Duplicados dentro de cada hoja

- No hay ningún EAN repetido.
- Hay **1.721 grupos en `Tabla1` y 1.719 en `DATOS` con el mismo nombre comercial y la misma marca pero distinto EAN**: 4.344 filas en `Tabla1`.
- De ellos, **392 grupos (945 filas) tienen los 8 valores nutricionales idénticos**. Ejemplos: Caja Roja bombón surtido (7613031474936 y 7613032530761) y Lacasa trufa chocolate.

**Lo supongo:** casi todos son formatos distintos del mismo producto (otro
tamaño o pack), que comercialmente sí tienen EAN distintos. El informe dice que
cada producto seleccionado «recoge la información de los productos equivalentes
a nivel nutricional, es decir, de los diferentes formatos de venta» (p. 16), así
que hubo una agrupación previa que no aparece en el archivo.

**No lo sé:** si son duplicados reales. El archivo no tiene peso ni volumen del
envase para distinguirlos.

**No se ha borrado ni fusionado ningún registro.**

## 4. Campos disponibles

Valores por 100 g o 100 ml. Los porcentajes de huecos son de `Tabla1`; en
`DATOS` son prácticamente iguales.

| Campo | `Tabla1` | `DATOS` | Vacíos (`Tabla1`) |
|---|:-:|:-:|---:|
| IdCategoria / Categoria (20, clasificación OMS adaptada) | ✔ | ✔ | 0 % |
| IdSubcategoria / Subcategoria (94) | ✔ | ✔ | 0 % |
| Año (siempre 2022) y Fuente (siempre Kantar) | ✔ | ✔ | 0 % |
| EAN | ✔ | ✔ | 0 % |
| Nombre comercial | ✔ | ✔ | 1,6 % |
| Marca | ✔ | ✔ | 0 % |
| Fabricante, Submarca | ✔ | ✘ | 0 % |
| Denominación legal | ✔ | ✔ | 0,1 % |
| Ingredientes | ✔ | ✔ | 0,0 % (5 filas) |
| Cuota de mercado sobre el total (%) | ✔ | ✘ | 0 % |
| Tamaño de porción | ✔ | ✘ | **100 %** |
| Energía kJ / kcal | ✔ | ✔ | 5,2 % |
| Grasas / saturadas | ✔ | ✔ | 5,2 % / 5,3 % |
| Hidratos / azúcares | ✔ | ✔ | 5,1 % / 5,3 % |
| Proteínas | ✔ | ✔ | 5,2 % |
| Sal | ✔ | ✔ | 5,4 % |
| Fibra | ✔ | ✘ | 56,3 % |
| Mono y poliinsaturadas | ✔ | ✘ | 95,2 % / 95,3 % |
| Sodio | ✔ | ✘ | 99,5 % |
| Almidón | ✔ | ✘ | 99,8 % |
| Polialcoholes | ✔ | ✘ | 99,3 % |
| Edulcorantes (SI/NO) | ✔ | ✘ | 0 % (1.130 «SI») |

**Campos que no existen en ninguna de las dos hojas:**

- Ración o tamaño de porción con valor.
- Unidad del producto (si es g o ml).
- Peso o volumen del envase.
- Vitaminas y minerales.
- Alérgenos como campo propio (solo están dentro del texto de ingredientes).
- Imagen.
- Supermercado de venta.
- Precio.
- Si el producto sigue a la venta.
- **Si un valor es el de la etiqueta o es imputado** (ver la sección 5).

## 5. Calidad del dato

### 5.1 Los valores no son siempre los de la etiqueta

AESAN depuró los datos para su análisis estadístico (informe, pp. 17–19):

- Un valor «< x» se sustituyó por **x/2**.
- Las trazas o «cantidades insignificantes» pasaron a **0,5 g** en grasas,
  hidratos, azúcares, proteínas, fibra, polialcoholes y almidón; a **0,1 g** en
  saturadas, mono y poliinsaturadas; y a **0,01 g** en sal.
- En 30 casos se calcularon los kJ a partir de las kcal (1 kcal = 4,184 kJ).
- En 45 casos con kJ y kcal incoherentes se corrigió el valor o, cuando no se
  pudo, se dejó vacío (19 casos).

**No lo sé:** si el Excel publicado lleva estos valores depurados. **Lo supongo**,
porque el informe describe la base de datos que analiza. En cualquier caso, **el
archivo no marca qué valores son imputados**. Para Foodex, que exige que «los
nutrientes salgan de un dato verificado» (`AGENTS.md`, sección 3), es una
limitación importante: no se puede saber qué celdas son copia literal de la etiqueta.

### 5.2 Incoherencias internas

Solo se detectan; no se corrige ninguna.

| Comprobación | `Tabla1` | `DATOS` |
|---|---:|---:|
| kcal se desvía más de un 25 % de 9·G + 4·HC + 4·P (si kcal > 20) | 324 | 301 |
| Relación kJ/kcal fuera de 3,9–4,4 | 279 | 296 |
| Grasa + hidratos + proteína > 100 g | 34 | 32 |
| Saturadas > grasa total | 12 | 10 |
| Azúcares > hidratos | 26 | 26 |
| Valores negativos | 0 | 0 |
| Valores no numéricos en columnas de nutrientes | 0 | 0 |

**Lo supongo:** la desviación respecto a Atwater se explica en parte por
nutrientes que la fórmula no tiene en cuenta (fibra, polialcoholes, alcohol), por
lo que no todo es un error. Las otras cuatro filas son errores claros.

### 5.3 Otros detalles

- Algunos números aparecen en el XML con artefactos de coma flotante, como
  `5.0999999999999996` o `1.23E-2`. El script enseña el valor que muestra Excel
  (5.1, 0.0123) y, entre corchetes, el texto exacto del XML.
- Los datos son de 2022. **Lo supongo:** parte de los productos estará reformulada
  o descatalogada en 2026. Para comprobarlo, comparar una muestra con su etiqueta actual.

## 6. Prueba de consulta y filtrado (Fase C)

Requisitos: Python 3.10 o superior, sin dependencias. `RUTA` es la ubicación
local del `.xlsx`, fuera del repo. En el servidor de desarrollo es
`~/datos/foodex/aesan/2022/BasedatosWeb.xlsx` (sección 1). Por defecto el script lee `Tabla1`; para leer
la otra hoja, `--hoja DATOS`. Las búsquedas no distinguen mayúsculas ni tildes,
y todas las palabras tienen que aparecer. Si se pasa un número a `--categoria`
o `--subcategoria`, filtra por el Id exacto.

```bash
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA resumen
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA comparar
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA categorias
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA buscar --nombre "galleta maria"
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA buscar --categoria 10
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA buscar --subcategoria "bebidas energeticas"
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA buscar --marca hacendado
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA buscar --nombre yogur --categoria yogures --marca danone
python3 scripts/spikes/explorar_aesan.py --xlsx RUTA ver 8411276010174
```

Resultados observados el 28/11/2026 en `Tabla1`:

| Consulta | Resultados |
|---|---:|
| `--nombre "galleta maria"` | 158. También busca en la denominación legal, por eso salen chocolates «con galleta maría» |
| `--categoria 10` (Queso) | 1.661 |
| `--categoria queso` (texto) | 3.161. **Ojo:** también coincide con la categoría de yogures, porque su nombre dice «(ej.: queso fresco…)». Para filtrar bien, usar el Id |
| `--subcategoria "bebidas energeticas"` | 74 |
| `--marca hacendado` | 1.325. Incluye submarcas como «HACENDADO DIGESTIVE» |
| `--nombre yogur --categoria yogures --marca danone` | 123 |

## 7. Comprobación manual (sección 7 del ticket)

| Paso | Cómo comprobarlo | Estado |
|---|---|---|
| 1. Fuente y procedencia | Sección 1 | Listo para revisar |
| 2. Columnas reales frente a documentadas | Abrir el `.xlsx` y mostrar la hoja oculta `Tabla1`. Comparar con la sección 4 | Para el responsable |
| 3. Consulta por nombre | `buscar --nombre …` y localizar un EAN en Excel | Para el responsable |
| 4. Filtro de categoría | `buscar --categoria 10`: todos deben ser de Queso | Para el responsable |
| 5. Filtro de marca | `buscar --marca …` | Para el responsable. Ojo: es por contenido, así que «dia» también encuentra «DIA DELICIOUS» y otras marcas que contengan «dia» |
| 6. Valores de un producto | `ver 8411276010174` frente a la fila 6435 de `Tabla1` y la 6347 de `DATOS` | Para el responsable |
| 7. Estadísticas reproducibles | `resumen` y `comparar` (tardan unos 15 s) | Para el responsable |
| 8. Documentación legal | Aviso legal y página de datos abiertos, enlazados en la sección 1 | Para el responsable |
| 9. Cambios en Git | Solo estos dos ficheros nuevos: `docs/investigacion/aesan.md` y `scripts/spikes/explorar_aesan.py` | Para el responsable |

## 8. Limitaciones para incorporarlo a Foodex

1. **Dos versiones distintas en el mismo archivo**, y no se sabe oficialmente cuál es la buena.
2. **No se distinguen los valores imputados** (x/2, trazas) de los de la etiqueta.
3. **No hay ración ni unidad (g o ml)**: la regla de tres por ración necesita un dato que el usuario tendría que aportar.
4. **Datos de 2022 y sin fecha de actualización.**
5. **Faltan frescos**: en fruta y verdura fresca, 1.422 registros no tienen energía.
6. **Formatos repetidos**: casi 1.700 grupos con el mismo nombre y marca, que se verían duplicados en un buscador si no se agrupan.
7. **Condiciones de reutilización**: citar la fuente y la fecha, y no desnaturalizar. Corregir o recalcular valores podría considerarse desnaturalizar (**lo supongo**), así que habría que guardar siempre el valor original de AESAN aparte.
8. **Sin API**: cada actualización sería una descarga manual del Excel.

## 9. Recomendación

### **INVESTIGAR MÁS**

**Por qué no DESCARTAR.** Tiene puntos fuertes muy relevantes para Foodex:

- EAN válido y único en el 100 % de los registros, que es la base del registro
  por código de barras.
- 29.575 productos del mercado español con el 85,7 % de la cuota de mercado.
- 94 % de los registros con la información nutricional obligatoria completa.
- Procedencia documentada.
- Licencia que permite el uso, también comercial, con condiciones sencillas.

**Por qué no USAR todavía.** Quedan tres incertidumbres que afectan directamente
a la norma de que los nutrientes salgan de un dato verificado:

- **No sabemos qué hoja es la autoritativa.**
- **No sabemos qué valores son imputados.**
- **No sabemos si se va a actualizar.**

**Pasos propuestos, cada uno con su propio ticket y aprobación:**

1. Que el responsable pregunte a AESAN por el contacto oficial: cuál de las dos
   hojas es la oficial, si existen marcas de imputación y si hay una edición
   prevista después de 2022.
2. Comparar a mano una muestra pequeña (unos 30 productos de varias categorías)
   con su etiqueta actual, para medir cuántos datos siguen vigentes.
3. Decidir cómo trataría Foodex los valores imputados y las incoherencias:
   marcarlos, excluirlos o pedir confirmación al usuario.

Una recomendación USAR futura no autorizaría la integración: esa decisión
necesita una aprobación aparte.

## 10. Actualización: resolución de AESAN (11/12/2026)

Esta sección se añade después del spike y no reescribe los apartados 1–9, que
quedan como estaban el 28/11/2026.

### 10.1 Qué pasó

| Fecha | Hecho |
|---|---|
| 03/12/2026 | AESAN responde por correo: la reutilización se pide por la sede del Ministerio de Derechos Sociales, Consumo y Agenda 2030, y la única hoja reutilizable es `DATOS` |
| 03/12/2026 | El dueño presenta la solicitud por la sede. Registro REGAGE26e00103330824 |
| 04/12/2026 | La solicitud se admite a trámite |
| 11/12/2026 | Resolución de la Dirección Ejecutiva de AESAN: **autoriza el uso** |

La resolución y los justificantes contienen datos personales del dueño y no se
suben al repositorio (repo público). Se citan por su número de registro.

### 10.2 Lo que dice la resolución

**Lo sé** (resolución de 11/12/2026):

- Los datos son de uso libre. Se autoriza el uso **comercial y no comercial**.
  **No se aplican tarifas.**
- Condiciones:
  1. No alterar el contenido de la información, incluidos sus metadatos.
  2. No desnaturalizar su sentido.
  3. Citar como fuente la Base de datos de alimentos y bebidas comercializados
     en España en 2022.
  4. Mencionar la fecha de la última actualización.
  5. No indicar, sugerir ni insinuar que AESAN participa, patrocina o apoya la
     reutilización.
- Además, hay que dejar claro que:
  - los datos son de productos del mercado español en 2022 y pueden haber
    cambiado desde entonces (composición, marca, nombre comercial, productos
    retirados…);
  - la recogida la hizo una empresa externa, a partir del etiquetado y de sus
    propios archivos en el momento de la recogida.
- **Fórmula de cita**, literal: «Base de datos de composición de alimentos y
  bebidas comercializados en España en 2022. Agencia Española de Seguridad
  Alimentaria y Nutrición (AESAN). Disponible en:
  https://www.aesan.gob.es/datosabiertos/alimentos-y-bebidas». Ministerio de
  Derechos Sociales, Consumo y Agenda 2030.
- **Ningún campo** distingue los valores de la etiqueta de los asignados durante
  la depuración. Los criterios están en el informe metodológico.
- La versión publicada es la más reciente. Las futuras se anunciarán en la web
  de AESAN y **cada una tendrá las condiciones vigentes cuando se publique**.

### 10.3 Cómo cambian las respuestas y las limitaciones

| Antes (28/11/2026) | Ahora |
|---|---|
| P08 · Licencia: aviso legal del portal. **Lo sé** | Resolución de 11/12/2026, con las condiciones de 10.2. **Lo sé** |
| P09 · ¿TFG y app pública?: **lo supongo** | Autorizado el uso comercial y no comercial. **Lo sé** |
| Limitación 1 · No se sabe qué hoja es la oficial | Resuelta: `DATOS` (29.573 productos). `Tabla1` se descarta |
| Limitación 2 · Valores imputados sin distinguir | Confirmada: no hay campo. Foodex aplica solo el criterio 1 de HU-12 a AESAN |
| Limitación 4 · Datos de 2022 sin fecha de actualización | Sigue. La app tiene que avisar de que son de 2022 (HU-11) |
| Limitación 7 · Condiciones de reutilización | Fijadas por la resolución (10.2) |

### 10.4 Recomendación

Las tres incertidumbres del apartado 9 están resueltas: la hoja oficial es
`DATOS`, los valores imputados no se pueden distinguir y cada versión nueva
tendrá sus propias condiciones. El paso 3 del apartado 9 también está decidido
(HU-12: en AESAN solo se marca lo desconocido).

**Sigue INVESTIGAR MÁS** solo por el paso 2: comparar unos 30 productos con su
etiqueta actual para medir cuántos datos siguen vigentes. La licencia ya no es
un obstáculo. La integración necesita, como antes, una aprobación aparte.

### 10.5 Pendiente

- **Fecha de la última actualización** que hay que mostrar: el servidor da
  `Last-Modified` 27/11/2025 y los metadatos del Excel, 29/07/2025 (apartado 1).
  **No lo sé**; se puede preguntar a AESAN.
- **URL de la fórmula de cita:** dice `datosabiertos`, sin guion, y la página
  usada en el spike es `datos-abiertos`. **No lo sé** si la primera funciona;
  hay que comprobarlo antes de usarla.
