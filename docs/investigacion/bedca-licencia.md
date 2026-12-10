# Spike #15 · Régimen de reutilización y versión de BEDCA

| | |
|---|---|
| Issue | #15 `spike(datos): investigar el régimen de reutilización y la versión de BEDCA` |
| Rama | `feature/15-spike-bedca-licencia` |
| Fecha de la investigación | 10/12/2026 |
| Alcance | Solo viabilidad. No autoriza integrar BEDCA ni importar sus datos |
| Antecedentes | [BEDCA y raciones](bedca.md) (#12) y la consulta a AESAN/BEDCA (#14) |

Certeza de cada respuesta (norma A2): **Lo sé** (comprobado, con fuente), **Lo
supongo** (deducción) o **No lo sé**.

> **Esto no es un dictamen jurídico.** Las conclusiones sobre cómo se aplica la
> ley a BEDCA son **lo supongo**. Solo AESAN, o un jurista, puede confirmarlas.

---

## 1. Qué se ha consultado

| Fuente | Enlace |
|---|---|
| Ley 37/2007, de reutilización de la información del sector público (texto consolidado, última actualización publicada el 09/05/2023) | <https://www.boe.es/buscar/act.php?id=BOE-A-2007-19814> |
| Aviso legal de AESAN | <https://www.aesan.gob.es/aviso-legal> |
| Solicitud de datos «Base de datos BEDCA» en datos.gob.es | <https://datos.gob.es/es/solicitud-de-datos/base-de-datos-bedca> |
| Noticias de bedca.net (servicio `getnewshead2.php` que usa la portada) | <https://www.bedca.net/> |
| Condiciones de uso de BEDCA (ya revisadas en #12) | <https://www.bedca.net/bdpub/UsoBD.pdf> |

Copias locales, fuera del repositorio, en
`~/datos/foodex/bedca-licencia/2026-12-10/`, con su `SHA256SUMS`.

**Lo que no se ha leído:** el RD 1495/2011, que desarrolla la ley para el
sector público estatal. Tampoco el póster de EuroFIR de 2018 citado en P23: su
enlace devuelve un error 404.

## 2. Respuestas

| ID | Pregunta | Respuesta | Certeza y fuente |
|---|---|---|---|
| P20 | ¿Se aplica la Ley 37/2007 a BEDCA? | La ley se aplica a los documentos de la Administración General del Estado y de los «organismos y entidades del sector público institucional creados para satisfacer necesidades de interés general» (art. 2). La reutilización puede ser «con fines comerciales o no comerciales» (art. 3.1). AESAN es un organismo público estatal, así que **en principio sí**. Pero hay dos exclusiones que podrían dejar fuera todo BEDCA o una parte (art. 3.3): **e)** «documentos sobre los que existan derechos de propiedad intelectual o industrial por parte de terceros»; **m)** «estudios realizados por entidades del sector público en colaboración con el sector privado, mediante convenios». BEDCA toma muchos valores de tablas publicadas por terceros (CESNID, Ortega, Moreiras, Feinberg…; #12, P12), y en la Red BEDCA participan FIAB y la Fundación Triptolemos | Texto de la ley: **lo sé** (BOE). Que AESAN entre en el art. 2: **lo supongo**, con bastante confianza. Que se aplique la exclusión e) o la m): **no lo sé**; es justo lo que AESAN tendría que resolver |
| P21 | ¿Prevalece la ley sobre las condiciones de 2010? | Si BEDCA está dentro de la ley: las condiciones deben ser «objetivas, proporcionadas, no discriminatorias» y estar «justificadas por un objetivo de interés público», y «no deberán restringir las posibilidades de reutilización» (art. 4.2 y 4.3). El organismo **no puede usar el derecho del fabricante de una base de datos para impedir la reutilización** (art. 4.4). Una restricción general a usos no comerciales, como la de 2010, encaja mal con eso. Además, el aviso legal de AESAN dice que la información de su web «es susceptible de reutilización […] para usos comerciales y no comerciales», con tres condiciones: no desnaturalizar el contenido, citar la fuente y mencionar la fecha de la última actualización. Pero eso vale «salvo indicación expresa en contrario», y BEDCA está en otro dominio (bedca.net), con unas condiciones propias que dicen lo contrario | Textos: **lo sé** (BOE y aviso legal de AESAN). Que la ley prevalezca sobre las condiciones de 2010: **lo supongo**, y solo si no se aplican las exclusiones de P20. Que el aviso legal de AESAN no cubra bedca.net: **lo supongo** |
| P22 | ¿Está BEDCA en un catálogo abierto? | **No.** En datos.gob.es solo hay una **solicitud de datos** para que se publique, no un conjunto de datos. Se presentó el 14/04/2026, tenía **77 solicitantes** el 10/12/2026 y está «Asignado» a AESAN. El portal respondió el 01/12/2026: la solicitud se asignó a AESAN, «el organismo será el responsable último de dar respuesta», y «en ningún caso el Canal de Disponibilidad de datos sustituye al procedimiento de tramitación de solicitudes de reutilización previsto en el artículo 10 de la Ley 37/2007», que se tramita en la sede electrónica de cada organismo. No he revisado EuroFIR FoodEXplorer | Solicitud y respuesta: **lo sé** (datos.gob.es). EuroFIR: **no lo sé** |
| P23 | ¿Hay una versión posterior a la v1.0 (2010)? | **No se ha publicado ninguna con fecha.** La noticia más reciente de bedca.net es «Correcciones y mejoras en BEDCA», del **26/08/2010**. Aun así, el índice tiene dos orígenes, `BEDCA` (431) y `BEDCA2` (538) (#12, P01). Según un buscador, un póster de EuroFIR de 2018 cita las versiones 2.1, 2.2 y 2.3 y una adaptación a FoodEx2 de EFSA | Noticias e índice: **lo sé**. Versiones 2.x: **lo supongo**; no he podido descargar el póster |
| P24 | ¿Qué preguntas de #14 quedan respondidas? | Ver apartado 3 | — |

## 3. Las preguntas de #14

| # | Pregunta de #14 | Estado tras este spike |
|---|---|---|
| 1 | ¿Se puede usar en el TFG? | **Respondida:** sí, ya lo permiten las condiciones de 2010 («educacional»), citando la fuente (#12, P09) |
| 2 | ¿Y en una app pública? | **Abierta.** La ley da un marco favorable si BEDCA está dentro de ella (P21), pero las exclusiones de P20 pueden dejarla fuera. Solo AESAN puede decidirlo |
| 3 | ¿Descarga o servicio autorizado? | **Respondida en parte:** no hay descarga oficial ni conjunto de datos en datos.gob.es (P22). Si existe un servicio autorizado sigue abierto |
| 4 | ¿Versión más reciente? | **Respondida en parte:** no hay ninguna publicada con fecha; las versiones 2.x son una suposición (P23). La fecha de la última actualización sigue abierta |
| 5 | ¿Pasar de kJ a kcal es «alterar» el dato? | **Abierta.** El aviso legal de AESAN solo prohíbe la «desnaturalización del contenido». **Lo supongo:** una conversión de unidades, guardando el original, no desnaturaliza |

## 4. Hallazgo para #14: la vía formal es la solicitud del artículo 10

La propia datos.gob.es dice que su canal **no sustituye** al procedimiento del
artículo 10 de la Ley 37/2007. Ese artículo dice:

- La solicitud se presenta al órgano que tiene los documentos (AESAN), con el
  contenido del art. 66.1 de la Ley 39/2015. Tiene que identificar los
  documentos y decir si los fines son **comerciales o no comerciales** (art.
  10.1 y 10.2).
- AESAN tiene **20 días** para resolver, ampliables a otros 20 (art. 10.3).
- Si deniega por derechos de terceros, tiene que decir **quién los tiene**
  (art. 10.6). Esa respuesta diría qué valores se pueden usar y cuáles no.
- **Si no responde en plazo, la solicitud se entiende denegada** (art. 10.8).

Esto encaja con lo que AESAN respondió para su base de 2022 (#10): la
reutilización se pide con el procedimiento «Reutilización de la información del
sector público» de la sede electrónica del Ministerio de Derechos Sociales,
Consumo y Agenda 2030
(<https://dsca.sede.gob.es/procedimiento/portada?idProc=100671>).

**Lo sé**, por la memoria del TFG (#10): el **03/12/2026** el dueño presentó por
esa vía una solicitud para reutilizar la hoja `DATOS` de **AESAN 2022**, con
fines comerciales y no comerciales. **Esa solicitud no menciona BEDCA.**

**Lo supongo:**
- El plazo de 20 días cuenta en días hábiles (Ley 39/2015). Para la solicitud
  del 03/12/2026, vencería hacia principios de enero de 2027, o 20 días hábiles
  más si AESAN lo amplía. Si no hay respuesta en plazo, se entiende denegada
  (art. 10.8).
- El correo de #14 a `bedca.adm@gmail.com` sirve para preguntar dudas técnicas,
  pero no inicia el procedimiento de la ley. Para BEDCA haría falta una
  solicitud propia por la misma vía.

## 5. Otras observaciones

- **Copias no oficiales.** En los comentarios de la solicitud de datos.gob.es
  un particular anuncia un repositorio público con «la totalidad de los datos
  exportados» de BEDCA. **No lo he revisado y no se recomienda usarlo:** no es
  una fuente oficial (AGENTS.md §3) y su redistribución depende de las mismas
  condiciones de BEDCA, que no sabemos si permiten.
- **Otras fuentes.** En esos mismos comentarios se citan USDA FoodData Central
  (CC0) y CIQUAL (Licence Ouverte) como fuentes con licencia clara. Son
  afirmaciones de terceros **sin comprobar**: van al spike de fuentes extranjeras
  abiertas.

## 6. Conclusión

**¿Cambia la recomendación de #12 para la licencia? No se sabe.**

- **A favor de que se pueda:** AESAN es un organismo público, la ley pide que
  las condiciones de reutilización sean proporcionadas y le impide usar el
  derecho sobre la base de datos para bloquear la reutilización (P20, P21).
- **En contra:** las exclusiones por derechos de terceros y por colaboración
  con el sector privado (P20) podrían dejar fuera todo BEDCA o una parte. No hay
  ninguna licencia publicada, y el aviso legal de AESAN no cubre bedca.net de
  forma clara.
- **Lo que lo decide:** una resolución de AESAN a una solicitud del artículo 10.

**Pasos propuestos, cada uno con su ticket o en el que ya existe y con
aprobación:**

1. **Ampliar #14:** además del correo, presentar una **solicitud de
   reutilización del artículo 10 para BEDCA**, por el mismo procedimiento que la
   de AESAN 2022 del 03/12/2026. Debe identificar BEDCA como documento, decir que
   los fines son de una app de nutrición (primero académica y después pública) y
   preguntar qué valores tienen derechos de terceros.
2. **Vigilar el plazo** de la solicitud de AESAN 2022 (apartado 4): si vence sin
   respuesta, decidir si se reclama o se recurre.
3. **Spike aparte:** fuentes oficiales extranjeras con licencia abierta para los
   frescos (CIQUAL, USDA), como alternativa si AESAN deniega o no responde.
