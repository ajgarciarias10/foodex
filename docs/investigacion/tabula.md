# Spike #4 · TABULA 3.0 como fuente de alimentos para Foodex

| | |
|---|---|
| Issue | #4 `spike(datos): evaluar TABULA 3.0 como fuente de alimentos para Foodex` |
| Rama | `feature/4-spike-tabula` |
| Fecha de la investigación | 28/11/2026 |
| Alcance | Solo viabilidad. No autoriza integrar TABULA ni importar sus datos |
| Antecedentes | [AESAN 2022](aesan.md) (#1) y la comparación de 3 productos (#3) |

Certeza de cada respuesta (norma A2): **Lo sé** (comprobado, con fuente), **Lo
supongo** (deducción) o **No lo sé**.

---

## 1. La fuente

| | |
|---|---|
| Nombre | Tablas de Composición de Alimentos y Bebidas de España TABULA® (v3.0, 2025) |
| Responsable | Instituto Universitario CEU Alimentación y Sociedad (IuAyS-CEU), Universidad San Pablo CEU |
| Presentación | <https://ias.ceu.es/tabula-bbdd/presentacion/> |
| Buscador | <https://ias.ceu.es/tabula-bbdd/buscador-alimentos/> |
| Ficha de un producto | `https://ias.ceu.es/alimento/a-<código>/` |
| Metodología (PDF) | <https://ias.ceu.es/wp-content/uploads/Tabula_Metodologia_ESP.pdf> (`Last-Modified`: 14/05/2024; describe la v2, ver P12) |
| Nota técnica de la v3.0 | EuroFIR, «TABULA™ 3.0»: <https://www.eurofir.org/17804-2/> (periodo de recogida y número de productos; ver P12) |
| Aviso legal | <https://ias.ceu.es/aviso-legal/> |
| Artículo científico | «An updated picture of the food supply in Spain using the branded food composition database TABULA™», *Journal of Food Composition and Analysis* (citado en la presentación; no lo he leído) |

**Procedencia** (presentación y metodología):

- Los datos salen de la información de etiquetado que publican **las webs de las
  marcas y de las cadenas de distribución**, no de etiquetas físicas.
- La web afirma que representa «aproximadamente un 80 % del mercado español»,
  pero no explica cómo lo calcula.
- Clasifica cada producto con dos sistemas: EuroFIR y el perfil de nutrientes de
  la OMS Europa (NPM 2023).
- Excluye los productos sin información nutricional en internet, los frescos, el
  agua mineral, las bebidas con más de 1,2 % de alcohol, los complementos
  alimenticios y los alimentos infantiles o para usos médicos.

**Qué se ha consultado y cómo** (28/11/2026):

1. Las páginas de presentación, recursos, aviso legal y `robots.txt`, y el PDF de metodología.
2. La lista de fichas publicada en el `sitemap` (6 ficheros), que la web anuncia en
   su `robots.txt` para los buscadores. De ahí salen los códigos de todas las fichas.
3. Una **muestra aleatoria de 200 fichas** (semilla 20261128), descargadas a 1
   petición por segundo.

No se ha descargado la base de datos completa. Las copias locales están fuera del
repositorio, en `~/datos/foodex/tabula/2026-11-28/`: el sitemap, las 200 fichas y
`muestra.csv`. La herramienta de muestreo fue temporal y no forma parte del repo.

## 2. Respuestas

Las cifras de la muestra son estimaciones. Con n = 200, el margen de error es de
unos ±7 puntos para porcentajes en torno al 50 % y menor en los extremos.

| ID | Pregunta | Respuesta | Certeza y fuente |
|---|---|---|---|
| P01 | ¿Cuántos productos? | **10.013 fichas**: las mismas en el sitemap y en el recuento de WordPress (`x-wp-total`). La presentación dice «más de 10.000» | **Lo sé** |
| P02 | ¿Nombre y marca? | Sí: denominación, nombre comercial y marca. En la muestra, 0 fichas sin marca | **Lo sé**: muestra |
| P03 | ¿EAN/GTIN? | El código de la ficha hace de identificador, pero **solo el 75 % es un GTIN válido**: 7.509 de 10.005 códigos distintos. Hay **1.084 códigos de 1 a 5 dígitos**, que no son EAN. De los 1.959 de 14 dígitos, 1.733 empiezan por `88411700…` y no son válidos ni quitándoles el primer 8 (solo 175 sí). En los ejemplos vistos son de Hacendado y Alteza | Recuentos: **lo sé** (sitemap). Que sean códigos internos de las cadenas: **lo supongo** |
| P04 | ¿Qué nutrientes? | Los 8 obligatorios (kJ, kcal, grasas, saturadas, hidratos, azúcares, proteínas, sal) más fibra, mono y poliinsaturadas, almidón, polialcoholes, **27 vitaminas y minerales** (14 minerales y 13 vitaminas), presencia de gluten y lactosa, ingredientes (con alérgenos en mayúsculas) y declaraciones nutricionales (Reglamento 1924/2006) | **Lo sé**: fichas |
| P05 | ¿Por 100 g, 100 ml o ración? | **La ficha no lo indica.** No hay campo de unidad ni de ración. Los valores coinciden con los «por 100 g o 100 ml» de AESAN | **Lo supongo**: por 100 g/ml, porque es lo que exige el Reglamento 1169/2011 y lo que confirma la comparación con AESAN |
| P06 | ¿Formato? | Solo páginas web, una por producto. **No hay descarga** de la base de datos: la página de recursos solo ofrece PDF de resúmenes por grupo | **Lo sé** |
| P07 | ¿Hay API? | No hay una API oficial. La consulta pública de WordPress (`/wp-json/wp/v2/alimento`) devuelve el código, el nombre, la marca y la fecha de carga, **pero no los nutrientes** | **Lo sé**: comprobado con una consulta |
| P08 | ¿Licencia? | Las fichas dicen que no se puede reproducir sin citar la fuente y que **no se puede modificar ni alterar el significado** de los datos. «La reproducción, traducción o cualquier uso que no sea personal, educacional o no comercial, de los datos en formato electrónico, estará sujeto a la autorización expresa de los responsables de TABULA®». El aviso legal (apartado 8) prohíbe la reproducción y la comunicación pública **con fines comerciales** sin autorización | **Lo sé**: texto de copyright de las fichas y aviso legal |
| P09 | ¿TFG? ¿App pública? | TFG: sí, como uso educativo y citando la fuente. App pública: **requiere autorización si no es «personal, educacional o no comercial»**. Si una app gratuita del TFG encaja ahí lo tienen que decir ellos. **Pendiente por decisión del jefe de proyecto:** pedir la autorización de uso comercial más adelante | TFG: **lo supongo**, con bastante confianza. App: **no lo sé** |
| P10 | ¿Completitud? | **100 % de la muestra (200 de 200) con los 8 valores**, lo que en el conjunto sería al menos el ~98,5 % (regla del tres). Fibra en el 55,5 %; mono, poli y polialcoholes en un 2–3 %; almidón en el 0 %. Alguna vitamina o mineral en el 9 % (18 fichas) | **Lo sé** en la muestra. **Lo supongo** en el conjunto. Probablemente es efecto de su criterio de exclusión |
| P11 | ¿Duplicados o incoherencias? | **8 códigos duplicados** (16 fichas). 283 fichas tienen un sufijo `-2` en la dirección, pero en 275 no existe la ficha sin sufijo: **no son duplicados**. Incoherencias en la muestra: **3 fichas de 200 (1,5 %)**, con 4 avisos: 2 con kcal muy alejadas del cálculo de Atwater, 1 con grasa + hidratos + proteína > 100 g y 1 con la relación kJ/kcal fuera de rango | Recuentos: **lo sé**. Origen del sufijo: **lo supongo** (fichas antiguas borradas o sin publicar en WordPress) |
| P12 | ¿Fecha de los datos? | La v3.0 se publicó en septiembre de 2025 y **recoge datos de enero de 2024 a julio de 2025** (10.013 productos), según la nota técnica de EuroFIR. La v2 (metodología en PDF) los recogió de enero de 2022 a octubre de 2023, con 6.500 productos. **La ficha no indica la fecha de cada dato**; WordPress da la fecha de carga (p. ej., 29/08/2025), que no es la de la etiqueta. Prometen «actualización periódica» | **Lo sé**: presentación, metodología de la v2 y nota de EuroFIR. Fecha de cada ficha concreta: **no lo sé** |
| P13 | ¿Supermercados y marcas? | En la muestra, marcas de distribuidor y de fabricante: Carrefour 46 (23 %), Auchan 15, Hacendado 14, El Corte Inglés 10, Knorr 5, Dia 4, Findus 4, Alteza 4, Nestlé 3… No hay ningún campo con el supermercado de venta | **Lo sé** en la muestra |
| P14 | ¿Coincidencia con AESAN? | **3.395 códigos coinciden**: el 33,9 % de TABULA y el 11,5 % de AESAN. En la muestra, 62 de 200 (31 %) | **Lo sé**: sitemap cruzado con los EAN de AESAN |

## 3. Comparación AESAN frente a TABULA

### 3.1 Valores en los productos comunes

De las 62 fichas de la muestra que también están en AESAN (hoja `DATOS`), con
una tolerancia de redondeo del 1 % o 0,05 g:

- **32 (52 %) tienen los 8 valores iguales.**
- **30 (48 %) tienen al menos un valor distinto.** Hay 27 diferencias de más del
  20 % en un campo. Ejemplos: TUC, saturadas 8,9 → 1,9; Schär (EAN
  8008698006733), 108 → 145 kcal; Reina (8420756004466), 95 → 115 kcal.

**Lo supongo:** gran parte se debe a reformulaciones, porque se comparan
etiquetas de 2022 (AESAN) con etiquetas de 2024–2025 (TABULA v3.0), con más
de un año de diferencia (de 11/2022 a 01/2024 como mínimo). **No lo sé** con certeza: ninguna de las dos
fuentes fecha cada valor, así que no se puede distinguir una reformulación de un
error de transcripción. En el spike #3 coincidieron los 5 pares revisados.

### 3.2 Tabla comparativa

| Aspecto | AESAN 2022 (#1) | TABULA 3.0 (#4) |
|---|---|---|
| Productos | 29.575 | 10.013 |
| Fecha de los datos | 08–11/2022 | 01/2024–07/2025 (v2: 01/2022–10/2023) |
| Procedencia | Etiquetas recogidas por Kantar | Webs de marcas y cadenas |
| EAN válido | 100 % | ~75 % |
| 8 valores completos | 94,4 % | ~100 % (muestra) |
| Fibra | 44 % (solo en `Tabla1`) | ~55 % |
| Vitaminas y minerales | No | 27 campos, rellenos en pocas fichas (~9 %) |
| Gluten, lactosa, declaraciones | No | Sí |
| Valores imputados («< x» → x/2) | Sí, sin marcar | No consta en la información disponible |
| Ración, unidad g/ml | No | No |
| Descarga completa | Sí (Excel) | **No** |
| API | No | No (WordPress sin nutrientes) |
| Uso comercial | Permitido citando fuente y fecha | **Requiere autorización** |
| Registros con alguna incoherencia | 2,2 % | ~1,5 % (muestra) |

## 4. Limitaciones para Foodex

1. **Acceso:** no hay descarga ni API con nutrientes. Usarla entera exigiría leer
   10.013 páginas, y eso necesita permiso de sus responsables.
2. **Licencia:** el uso en una app pública no está claro. Hay que pedir
   autorización (pendiente, por decisión del jefe de proyecto).
3. **Identificadores:** un 25 % de los códigos no son EAN válidos, así que el
   registro por código de barras no funcionaría con esas fichas.
4. **Sin fecha por dato:** no se puede saber si un valor está vigente.
5. **Sin unidad ni ración:** igual que AESAN.
6. **Solapamiento parcial con AESAN:** un tercio de TABULA está en AESAN, y en
   esos productos los valores difieren casi en la mitad de los casos.
7. **«No modificar ni alterar el significado»:** normalizar o recalcular los
   datos podría chocar con esta condición (**lo supongo**). Habría que guardar
   siempre el valor original.

## 5. Recomendación

### **INVESTIGAR MÁS**

**A favor:**
- Más reciente que AESAN.
- Información nutricional obligatoria prácticamente completa.
- Más campos: vitaminas, minerales, gluten, lactosa y declaraciones.
- Pocas incoherencias.
- Procedencia documentada por un grupo universitario.

**Lo que impide decidir:**
1. La **autorización de uso** para una app (pendiente, decidido aplazarla).
2. La **falta de acceso masivo**: sin descarga ni API, no se puede integrar sin
   permiso.
3. Las **diferencias con AESAN** en la mitad de los productos comunes: no sabemos
   si es reformulación o error.

**Lo supongo:** ninguna de las dos fuentes basta por sí sola, y la combinación
(AESAN por cobertura y EAN, TABULA por actualidad y campos) es lo que más
encaja con Foodex. Para decidirlo haría falta un ticket propio.

**Pasos propuestos, cada uno con su ticket y aprobación:**
1. Cuando el jefe de proyecto lo decida, escribir a TABULA para pedir la
   autorización de uso, preguntar si existe una descarga y la fecha de recogida
   de la v3.0.
2. Comprobar con etiquetas actuales una muestra pequeña de los productos en los
   que AESAN y TABULA no coinciden, para saber cuál está vigente.

Una recomendación USAR futura no autorizaría la integración: esa decisión
requiere una aprobación aparte.
