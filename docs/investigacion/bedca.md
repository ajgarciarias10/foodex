# Spike #12 · BEDCA y fuentes oficiales de raciones

| | |
|---|---|
| Issue | #12 `spike(datos): evaluar BEDCA y fuentes oficiales de raciones` |
| Rama | `feature/12-spike-bedca` |
| Fecha de la investigación | 10/12/2026 |
| Alcance | Solo viabilidad. No autoriza integrar BEDCA ni importar sus datos |
| Antecedentes | [AESAN 2022](aesan.md) (#1) y [TABULA 3.0](tabula.md) (#4) |

Certeza de cada respuesta (norma A2): **Lo sé** (comprobado, con fuente), **Lo
supongo** (deducción) o **No lo sé**.

---

## 1. La fuente

| | |
|---|---|
| Nombre | Base de Datos Española de Composición de Alimentos (BEDCA), «AESAN/BEDCA v1.0 (2010)» según sus condiciones de uso |
| Responsable | Red BEDCA, coordinada por AESAN. Miembros: AESAN, CESNID, FIAB, Fundación Triptolemos, Hospital Puerta de Hierro, Instituto de la Grasa (CSIC), Instituto del Frío (CSIC) y las universidades Complutense, Barcelona, Córdoba, Granada y Murcia |
| Financiación | Ayuda para acciones complementarias del MICINN y AESAN, con apoyo de EuroFIR (VI Programa Marco de la UE) |
| Web | <https://www.bedca.net/> (presentación, miembros y financiación) |
| Consulta | <https://www.bedca.net/bdpub/> |
| Condiciones de uso (PDF) | <https://www.bedca.net/bdpub/UsoBD.pdf> |
| Metodología | Datos documentados según las especificaciones de EuroFIR (junio de 2009), según las condiciones de uso. No he encontrado un documento de metodología propio: la sección «Documentos» de la web está vacía |
| Contacto | `bedca.adm@gmail.com` (en las condiciones de uso) |

**Qué se ha consultado y cómo** (10/12/2026):

1. Las páginas de presentación, miembros, financiación y enlaces de bedca.net, y
   el PDF de condiciones de uso.
2. El **índice de alimentos** (identificador y nombre, sin nutrientes): la misma
   lista que muestra la web en su lista alfabética.
3. Una **muestra de 30 alimentos frescos** de AESAN sin energía (apartado 3) y la
   **ficha de nutrientes** de los 22 alimentos de BEDCA que les corresponden.

Las consultas son las mismas que hace la web pública: peticiones XML al
servicio `bdpub/procquery.php`, con 2 segundos entre una y otra. **No se ha
descargado la base de datos completa** con sus nutrientes.

## 2. Datos y cómo reproducirlos

Copias locales, fuera del repositorio (AGENTS.md §5.6), en
`~/datos/foodex/bedca/2026-12-10/`:

| Fichero | Contenido |
|---|---|
| `muestra_aesan.tsv` | Muestra de frescos de AESAN (salida de `muestra_frescos_aesan.py`) |
| `indice_bedca.xml` | Índice de BEDCA: 969 alimentos |
| `fichas/<id>.xml` | Fichas de los 22 alimentos de BEDCA de la muestra, tal cual las devuelve el servicio |
| `busqueda_bedca.tsv` | Emparejamiento automático AESAN → BEDCA con los nutrientes principales |
| `citas.txt` | Recuento de las referencias bibliográficas de cada valor |
| `documentos/bedca_condiciones_uso.pdf` | Condiciones de uso de BEDCA (SHA-256 `b4695e51…0250`) |
| `documentos/sanidad_pesos_raciones.pdf` | Pesos de raciones del Ministerio de Sanidad (SHA-256 `3fa53080…f176`) |
| `SHA256SUMS` | Huellas de los 27 ficheros (`sha256sum -c SHA256SUMS`) |

Pasos, desde la raíz del repo:

```bash
D=~/datos/foodex/bedca/2026-12-10
X=~/datos/foodex/aesan/2022/BasedatosWeb.xlsx
python3 scripts/spikes/muestra_frescos_aesan.py --xlsx "$X" resumen
python3 scripts/spikes/muestra_frescos_aesan.py --xlsx "$X" muestra > "$D/muestra_aesan.tsv"
python3 scripts/spikes/consultar_bedca.py --dir "$D" indice
python3 scripts/spikes/consultar_bedca.py --dir "$D" buscar --muestra "$D/muestra_aesan.tsv"
python3 scripts/spikes/consultar_bedca.py --dir "$D" citas > "$D/citas.txt"
```

La muestra de AESAN se repite igual siempre. El índice y las fichas de BEDCA
pueden cambiar si BEDCA actualiza su base: en ese caso valen las copias con
huella.

## 3. La muestra de frescos

`muestra_frescos_aesan.py` toma la hoja `DATOS` de AESAN, que es la oficial
según la respuesta de AESAN del 03/12/2026 (#10). Se queda con los registros
**sin energía** de las subcategorías 78 (fruta fresca), 79 (legumbres secas) y
80 (verduras y hortalizas):

| Subcategoría | Registros sin energía | Alimentos distintos |
|---|---:|---:|
| 78 Fruta fresca | 445 | 34 |
| 79 Legumbres secas | 13 | 12 |
| 80 Verduras y hortalizas | 964 | 76 |
| **Total** | **1.422** | **122** |

Cuadra con la cifra de #1. Para pasar de registros a alimentos, el script
quita la marca y las submarcas del nombre («natur brocoli» → «brocoli») y agrupa
los nombres iguales. La agrupación es aproximada: en la cola quedan nombres con
variedad o marca, como «garbanzo mejicano extra».

La muestra son los **20 alimentos más frecuentes**, que suman **955 de los 1.422
registros (67,2 %)**, más **10 al azar** entre el resto (semilla 20261210).

### 3.1 Resultado del emparejamiento

`consultar_bedca.py` busca en el índice de BEDCA los nombres que empiezan por
el del alimento y propone el que parece crudo y sin preparar. La revisión de
abajo comprueba esa propuesta y busca sinónimos en el índice. Es una **propuesta
pendiente de que el dueño la confirme**.

- **Sí:** el alimento está en BEDCA en estado crudo o fresco.
- **Parcial:** está, pero en otra variedad o en otro estado (por ejemplo,
  congelado).
- **No:** no está.

| # | Alimento (AESAN) | Registros | BEDCA (id) | Resultado |
|---:|---|---:|---|---|
| 1 | tomate | 98 | Tomate (2421) | Sí |
| 2 | cebolla | 97 | Cebolla (2381) | Sí |
| 3 | lechuga | 82 | Lechuga (2399) | Sí |
| 4 | patata | 68 | Patata, cruda (2403) | Sí |
| 5 | ajo | 65 | Ajo (2361) | Sí |
| 6 | champiñón | 51 | Champiñon (2384) | Sí |
| 7 | naranja | 50 | Naranja (2235) | Sí |
| 8 | zanahoria | 50 | Zanahoria, cruda (2424) | Sí |
| 9 | pimiento | 46 | Pimiento rojo, crudo (2409) | Parcial: solo el rojo |
| 10 | manzana | 42 | Manzana (2231) | Sí |
| 11 | arándano | 38 | Arandano (2368) | Parcial: es *Vaccinium myrtillus* (arándano europeo); lo que se vende suele ser el americano (**lo supongo**) |
| 12 | cogollo | 38 | Lechuga (2399) | Parcial: el cogollo es una lechuga; el script no lo encontró (sinónimo) |
| 13 | mandarina | 33 | Mandarina (2229) | Sí |
| 14 | limón | 31 | — | No: solo «Zumo de limón, fresco» (937) |
| 15 | aguacate | 30 | Aguacate (2216) | Sí |
| 16 | puerro | 30 | Puerro, crudo y congelado (2411) | Parcial |
| 17 | uva | 28 | Uva negra, cruda (1017) | Sí (hay también Uva blanca, 2249) |
| 18 | fresa | 27 | Fresa (2225) | Sí |
| 19 | brócoli | 26 | Brécol, crudo (1177) | Sí; el script no lo encontró (sinónimo) |
| 20 | pera | 25 | Pera (2241) | Sí |
| 21 | espinaca | 6 | Espinaca, picada, congelada, cruda (861) | Parcial: no hay espinaca fresca |
| 22 | ajo sprint blanco | 1 | Ajo (2361) | Sí |
| 23 | menestra congelada | 1 | Menestra de verduras, congelada (2401) | Sí |
| 24 | coliflor | 5 | Coliflor, congelada, cruda (859) | Parcial: no hay coliflor fresca |
| 25 | garbanzo mejicano extra | 1 | Garbanzo, seco, crudo (1020) | Sí |
| 26 | pak choi | 2 | — | No |
| 27 | mora | 8 | — | No: solo «Mermelada de mora» (774) |
| 28 | cebolleta | 15 | — | No |
| 29 | albahaca | 6 | Albahaca (2473) | Parcial: 740,6 kJ y 14,4 g de proteína por 100 g parecen de albahaca seca, no fresca (**lo supongo**) |
| 30 | garbanzo pedrosillano | 1 | Garbanzo, seco, crudo (1020) | Sí |

**Resumen:**

| | Sí | Parcial | No |
|---|---:|---:|---:|
| 20 más frecuentes (alimentos) | 15 | 4 | 1 |
| 20 más frecuentes (registros de AESAN) | 772 (80,8 %) | 152 (15,9 %) | 31 (3,2 %) |
| 10 al azar (alimentos) | 4 | 3 | 3 |

Sobre el total de 1.422 registros sin energía, los 20 más frecuentes ya cubren
con «sí» **772 (54,3 %)**, y con «sí» o «parcial» **924 (65,0 %)**.

## 4. Respuestas

| ID | Pregunta | Respuesta | Certeza y fuente |
|---|---|---|---|
| P01 | ¿Cuántos alimentos? | **969** en el índice (431 con origen `BEDCA` y 538 con `BEDCA2`) | **Lo sé**: `indice_bedca.xml`. Qué distingue `BEDCA` de `BEDCA2`: **no lo sé** (**lo supongo**: dos fases de carga) |
| P02 | ¿Nombre y marca? | Nombre en español y en inglés; nombre científico en la mayoría de los frescos. **Sin marca**: son alimentos genéricos | **Lo sé**: índice y fichas |
| P03 | ¿Identificadores? | Un número propio (`f_id`, de 680 a 2714), único en el índice. **No hay EAN.** Cada alimento lleva códigos **LanguaL**, el tesauro de descripción de alimentos que usa EuroFIR | **Lo sé**: índice y fichas |
| P04 | ¿Qué nutrientes? | En la muestra, **30 a 43 componentes por alimento**, 44 distintos en total: energía, proteína, hidratos, grasa total, ácidos grasos (saturados, mono, poli y algunos individuales), fibra, agua, alcohol, colesterol, vitaminas (A, D, E, B1, B2, B6, B12, C, folato, niacina) y minerales (calcio, hierro, potasio, magnesio, sodio, fósforo, yodo, selenio, cinc) | **Lo sé**: fichas |
| P05 | ¿Unidad? | **Todos** los valores de la muestra (706 de 706) van «por 100 g de porción comestible». La energía viene **en kJ, no en kcal** (por ejemplo, tomate: 78,5 kJ ≈ 18,8 kcal, dividiendo entre 4,184) | **Lo sé**: fichas |
| P06 | ¿Formato? | Consulta web. **No hay descarga** de la base completa en la web | **Lo sé**: bedca.net |
| P07 | ¿Hay API? | No hay una API documentada. La web usa un servicio XML (`bdpub/procquery.php`) que se puede llamar con las mismas peticiones. Funciona, pero **no está publicado como API ni tiene condiciones propias** | **Lo sé**: comprobado con las consultas de este spike |
| P08 | ¿Licencia? | «No puede ser reproducida sin clara indicación de la fuente original […] y no podrán ser modificados ni alterado su significado original». «La reproducción, traducción o cualquier uso que no sea personal, educacional o no comercial, de los datos en formato electrónico, estará sujeto a la autorización expresa de AESAN/BEDCA». El pie de la consulta dice «Copyright © 2007 […] todos los derechos reservados» | **Lo sé**: `UsoBD.pdf` y bdpub |
| P09 | ¿TFG? ¿App pública? | TFG: sí, como uso educacional y citando la fuente. App pública: necesita **autorización expresa** salvo que la consideren «no comercial», y eso lo tienen que decir ellos. Una app que guarde los valores en su base es «reproducción en formato electrónico» | TFG: **lo supongo**, con bastante confianza. App: **no lo sé** |
| P10 | ¿Completitud? | En las 22 fichas, **32 de 706 valores vacíos (4,5 %)**. Faltan sobre todo grasa total y saturadas en frutas (cebolla, naranja, manzana, mandarina y pera no traen grasa total) | **Lo sé**: fichas |
| P11 | ¿Duplicados? | **0 nombres repetidos** en el índice (normalizando mayúsculas y tildes) y 969 identificadores distintos. Un mismo alimento aparece en varios estados (crudo, hervido, congelado…), pero cada uno es un registro distinto | **Lo sé**: índice |
| P12 | ¿Fecha de los datos? | La versión publicada es la **v1.0 (2010)**, según las condiciones de uso. La ficha no da la fecha de cada valor, pero cita su referencia: de los 706 valores, 225 vienen de CESNID (2004), 78 de Ortega y otros (2004), 43 de Feinberg y otros (*Répertoire Général des Aliments*), 22 de la propia BEDCA, 11 de Moreiras (2001), 11 de USDA y otras; **262 (37 %) no llevan cita** | Versión y citas: **lo sé** (`UsoBD.pdf`, `citas.txt`). Fecha de la última actualización: **no lo sé** |
| P13 | ¿Supermercados y marcas? | No aplica: BEDCA no tiene productos de marca | **Lo sé** |
| P14 | ¿Coincidencia con AESAN? | No hay identificador común, así que no se puede cruzar por código. Por nombre: ver P15 | **Lo sé** |
| P15 | ¿Qué parte de los frescos que faltan cubre BEDCA? | De los 20 más frecuentes, **15 sí, 4 parcial y 1 no**: el 80,8 % de sus registros tiene un equivalente crudo en BEDCA y el 96,8 % lo tiene al menos parcial. En los 10 al azar, **4 sí, 3 parcial y 3 no**. Sobre los 1.422 registros, los 20 más frecuentes ya cubren el 54,3 % con «sí». Faltan limón, mora, cebolleta y pak choi, y de espinaca y coliflor no hay versión fresca | Recuentos: **lo sé** (apartado 3.1, revisión pendiente de confirmar). Que la cola de 102 alimentos tenga peor cobertura que los frecuentes: **lo supongo**, por los 10 al azar |
| P16 | ¿Es fuente oficial? | **Responsable:** sí, red coordinada y financiada por AESAN, con centros públicos de investigación. **Metodología:** estándares EuroFIR, pero sin documento propio publicado. **Licencia:** clara para uso educativo; para una app, autorización expresa. **Fecha:** v1.0 de 2010, con valores tomados en gran parte de tablas de 2001–2004 y un 37 % sin cita. Cumple en responsable y en procedencia trazable, y **falla en actualidad** | **Lo sé** por las fuentes de P08 y P12. El juicio de conjunto: **lo supongo** |
| P17 | ¿Trae porciones o raciones? | **No.** Todos los valores son por 100 g de porción comestible. Solo da el **factor de porción comestible** (la parte que se come): tomate 0,95, naranja 0,73, aguacate 0,60, puerro 0,35. Sirve para pasar de peso bruto a neto, no como ración. El ajo da **0,01**, que parece un error (**lo supongo**) | **Lo sé**: fichas |
| P18 | ¿Otra fuente oficial de raciones? | El Ministerio de Sanidad (Estrategia de Promoción de la Salud y Prevención en el SNS) publica una tabla de **pesos de ración por grupo**, en crudo y neto, con medidas caseras: verduras 150–200 g («1 plato de ensalada variada», «1 tomate grande, 2 zanahorias»), fruta 120–200 g («1 pieza mediana»), legumbres 60–80 g, pescado 125–150 g, aceite 10 ml («1 cucharada sopera»). **Es por grupo y en rangos, no por alimento**, y su origen es la **SENC (2004)**, una sociedad científica. Hay tablas más detalladas de la Universidad Complutense (raciones estándar y medidas caseras), que no son oficiales y que la propia tabla de raciones estándar llama «orientativas» | Contenido de la tabla: **lo sé** (`sanidad_pesos_raciones.pdf`). Licencia de reutilización: **no lo sé** (habría que leer el aviso legal de sanidad.gob.es). Tablas de la UCM: **lo sé** que existen; no las he revisado a fondo |
| P19 | ¿Cómo detectar un duplicado entre fuentes? | Ver apartado 5 | **Lo supongo**: es una propuesta |

## 5. Duplicados entre fuentes (P19)

Sin un código común, se propone tratar como posible duplicado una pareja de
alimentos de dos fuentes que cumpla todo lo siguiente:

1. **Mismo nombre base**, normalizado (sin tildes, marcas ni submarcas, y en
   singular) y pasado por una **tabla de sinónimos** (brócoli = brécol, cogollo →
   lechuga).
2. **Mismo grupo de alimento** (por ejemplo, la subcategoría de AESAN frente al
   grupo de BEDCA).
3. **Mismo estado**: crudo, cocido, congelado, en conserva…
4. **Nutrientes compatibles**, cuando las dos fuentes los tengan: energía,
   proteína, hidratos y grasa dentro de un margen.

Lo que ha mostrado la muestra:

- La regla 1 sin sinónimos encontró 24 de los 30 alimentos, y dos de los fallos
  eran sinónimos (brócoli, cogollo). **La tabla de sinónimos es imprescindible**
  y hay que mantenerla a mano.
- La regla 3 es la que más falla al elegir automáticamente: sin ella salían
  «Patata, asada» o «Espinaca, hervida».
- La regla 4 **no se puede usar entre AESAN y BEDCA en los frescos**, porque
  esos registros de AESAN no tienen nutrientes, que es justo el hueco que se
  quiere cubrir.
- **Lo supongo:** los códigos LanguaL de BEDCA (P03) podrían servir de clave con
  otras fuentes EuroFIR, pero no con AESAN, que no los tiene.

En cualquier caso, un posible duplicado debería revisarlo una persona antes de
fusionarlo. Así no se mezclan datos distintos (P6).

## 6. Limitaciones para Foodex

1. **Licencia:** una app pública necesita autorización expresa.
2. **Antigüedad:** v1.0 de 2010, con valores de tablas de 2001–2004 y un 37 %
   de valores sin cita.
3. **Huecos en frescos habituales:** limón, mora, cebolleta, pak choi; espinaca y
   coliflor solo congeladas.
4. **«No modificar ni alterar el significado»:** pasar de kJ a kcal es solo
   aritmética (AGENTS.md §3), pero conviene confirmarlo con BEDCA. Habría que
   guardar siempre el valor original en kJ.
5. **Sin acceso masivo documentado:** el servicio XML funciona, pero no está
   publicado como API. Usarlo para importar la base necesita permiso.
6. **Datos dudosos aislados:** porción comestible del ajo (0,01) y valores de la
   albahaca que parecen de la seca.

## 7. Recomendación

### Frescos: **INVESTIGAR MÁS**

> Régimen de reutilización y versión: ver [bedca-licencia.md](bedca-licencia.md) (#15).

**A favor:**
- Cubre la mayor parte de los frescos más registrados en AESAN: 15 de 20 en
  crudo y el 80,8 % de sus registros.
- Responsable público, estándar EuroFIR y referencia trazable de cada valor.
- Más nutrientes que AESAN.

**Lo que impide decidir:**
1. La **autorización de uso** en una app.
2. La **antigüedad** de los datos.
3. Los **huecos** en frescos habituales.

**Lo supongo:** para el prototipo del TFG, BEDCA es la mejor opción encontrada
para los frescos, junto con AESAN para los productos envasados.

**Pasos propuestos, cada uno con su ticket y aprobación:**

1. **Consulta formal a AESAN/BEDCA** (`bedca.adm@gmail.com`). **No lo sé:** si, como pasó con
   AESAN en #10, la reutilización hay que pedirla también por sede electrónica. Preguntas:
   - ¿Se puede usar en una app gratuita del TFG?
   - ¿Y en una app pública?
   - ¿Hay descarga completa o una API autorizada?
   - ¿Hay una versión más reciente que la v1.0 (2010)?
   - ¿Convertir kJ a kcal cuenta como «alterar su significado»?
2. Buscar otra fuente para los alimentos que faltan, solo si después hace falta.

### Raciones: **INVESTIGAR MÁS**, con plan B para decidir

**Lo sé:** no hay una fuente oficial española de raciones **por alimento**.
- BEDCA no trae raciones.
- La tabla del Ministerio de Sanidad solo da **rangos por grupo**, tomados de la
  SENC (2004).

**Opción A, tabla del Ministerio como valor por defecto:** mostrar una ración
orientativa por grupo («1 pieza mediana de fruta, 120–200 g»).
- Solo serviría si se aclara su licencia.
- Siempre indicando que es un rango, no un peso exacto (P6).

**Plan B, raciones del usuario en gramos:** el usuario registra la cantidad en
gramos y puede guardar sus propias raciones («mi tazón de cereales = 45 g»).
Los nutrientes salen con una regla de tres a partir de los valores por 100 g del
catálogo.
- No inventa datos y no depende de ninguna licencia.
- A cambio, el registro es menos cómodo.

**Lo supongo:** lo más prudente para el MVP es el **plan B como base**, con la
opción A como ayuda si su licencia se aclara. **Decisión pendiente del dueño.**

Una recomendación USAR futura no autorizaría la integración: esa decisión
requiere una aprobación aparte.
