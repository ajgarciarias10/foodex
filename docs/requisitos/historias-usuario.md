# Historias de usuario de Foodex

Fuente única de las historias de usuario (P8). La memoria del TFG y las issues
enlazan a este fichero; no lo copian. Los requisitos no funcionales están en
[requisitos-no-funcionales.md](requisitos-no-funcionales.md).

| | |
|---|---|
| Decididas por | El dueño, el 08/12 y el 10/12/2026 |
| Estado | Criterios de aceptación redactados; **pendientes de revisión del dueño** |
| Issue | #17 |

## 1. Cómo se lee

- **Forma:** «Como [rol], quiero [acción], para [beneficio]».
- **Prioridad MoSCoW:**
  - **Must:** sin ella no hay MVP.
  - **Should:** importante, pero el MVP funciona sin ella.
  - **Could:** si sobra tiempo.
  - **Won't (esta vez):** fuera del MVP.
- **Origen:** de dónde sale la historia (claves del apartado 2).
- **Criterios de aceptación:** comprobaciones con la forma «Dado… cuando…
  entonces…», escritas para poder convertirlas en pruebas (P5, P9).
- **Bloqueada por:** la historia, o uno de sus criterios, depende de algo
  externo o de una decisión pendiente. Mientras siga bloqueada, no se implementa
  esa parte.
- **IDs:** fijos. No se renumeran aunque no vayan seguidos ni se reordenen.

## 2. Claves de origen

| Clave | Qué es | Fuente |
|---|---|---|
| C1 | Los productos españoles son difíciles de encontrar en la competencia | Memoria del TFG (Overleaf, véase el [README](../../README.md#memoria-del-tfg)), «Evaluación de la competencia» |
| C2 | Configuraciones iniciales largas: Yazio 75 pantallas, MyFitnessPal 16, Cronometer 7 | Ídem |
| C3 | Interfaz compacta para lo habitual: buscar, elegir cantidad y modificar | Ídem, «Conclusiones del análisis competitivo» |
| F1 | AESAN 2022: EAN en el 100 % de los registros, pero faltan los frescos | [aesan.md](../investigacion/aesan.md) (#1) |
| F2 | AESAN 2022: valores «< x» imputados durante la depuración y sin marcar | [aesan.md](../investigacion/aesan.md), apartado 5.1 |
| F3 | Ninguna fuente oficial da raciones por alimento | [tabula.md](../investigacion/tabula.md) (#4) y [bedca.md](../investigacion/bedca.md), P17–P18 (#12) |
| L1 | Condiciones de reutilización: citar la fuente y la fecha, no desnaturalizar el dato y no insinuar aval | [bedca-licencia.md](../investigacion/bedca-licencia.md) (#15); aviso legal de AESAN |
| N1 | Prohibición P6: no inventar datos nutricionales | [AGENTS.md](../../AGENTS.md), §4 |
| D1 | Decisiones del dueño del 08/12 y del 10/12/2026 | Esta lista |

## 3. Resumen del MVP

| ID | Historia | MoSCoW | Origen | Estado |
|---|---|---|---|---|
| HU-01 | Calcular calorías y macros a partir de mis datos | Must | C2, D1 | Lista |
| HU-02 | Cambiar los objetivos calculados | Must | D1 | Lista |
| HU-03 | Buscar un producto por nombre y marca | Must | C1, C3 | Caso de prueba por confirmar |
| HU-04 | Escanear el código de barras | Must | F1, D1 | Lista |
| HU-05 | Encontrar alimentos frescos | Must | F1, D1 | **Bloqueada** |
| HU-06 | Indicar la cantidad en g, ml o raciones | Must | C3, F3, D1 | Raciones **bloqueadas** (licencia) |
| HU-07 | Organizar los registros en comidas | Should | D1 | Lista |
| HU-08 | Modificar o eliminar un registro | Must | C3 | Lista |
| HU-09 | Ver lo consumido frente al objetivo | Must | — | Lista |
| HU-10 | Consultar días pasados | Should | — | Lista |
| HU-11 | Ver la fuente y la fecha de cada dato | Must | L1, N1 | Lista |
| HU-12 | Distinguir un valor que falta o es estimado | Should | F2, N1 | Lista |
| HU-13 | Tener una cuenta | Must | D1 | Lista |
| HU-17 | Importar una fuente oficial con su referencia | Must | L1 | Lista |
| HU-18 | Detectar duplicados al importar | Must | D1 | Lista |

## 4. Historias del MVP

### HU-01 · Calcular calorías y macros

**Como** usuario, **quiero** que la app calcule mis calorías y macros a partir de
mis datos, **para** empezar sin saber de nutrición.

**Prioridad:** Must · **Origen:** C2, D1

**Criterios de aceptación:**

1. Dado un usuario de 18 años o más que indica sexo, edad, peso, altura y nivel
   de actividad, cuando termina la configuración, entonces la app muestra un
   objetivo de energía = gasto en reposo × factor de su nivel de actividad.
   Los factores son los niveles de actividad física (PAL) de EFSA (2013):

   | Nivel | PAL |
   |---|---|
   | Poco activo (sedentario) | 1,4 |
   | Moderadamente activo | 1,6 |
   | Activo | 1,8 |
   | Muy activo | 2,0 |
2. El gasto en reposo se calcula con la ecuación de Mifflin-St Jeor (1990):
   10 × peso (kg) + 6,25 × altura (cm) − 5 × edad (años), más 5 en hombres y
   menos 161 en mujeres. **Casos calculados a mano:**
   - Hombre de 30 años, 80 kg y 180 cm → 1.780 kcal/día.
   - Mujer de 30 años, 60 kg y 165 cm → 1.320,25 kcal/día.

   Con el factor de actividad (criterio 1):
   - El hombre anterior, moderadamente activo → 1.780 × 1,6 = 2.848 kcal/día.
   - La mujer anterior, poco activa → 1.320,25 × 1,4 = 1.848,35 kcal/día.
3. Dado el objetivo de energía, entonces el reparto por defecto es 50 % de
   hidratos, 30 % de grasas y 20 % de proteína (D1). Queda dentro de los
   intervalos de EFSA (2010): hidratos entre el 45 y el 60 % de la energía y
   grasas entre el 20 y el 35 %. Los gramos se calculan con 4 kcal/g para
   hidratos y proteína y 9 kcal/g para grasas (Reglamento (UE) 1169/2011,
   anexo XIV). **Casos calculados a mano:**
   - Hombre del criterio 2, 2.848 kcal/día → 356 g de hidratos, 94,9 g de
     grasas y 142,4 g de proteína.
   - Mujer del criterio 2, 1.848,35 kcal/día → 231 g de hidratos, 61,6 g de
     grasas y 92,4 g de proteína.
4. Dado el peso del usuario, entonces el objetivo de proteína por defecto no
   baja de la ingesta de referencia de EFSA (2012) para adultos: 0,83 g por kg
   de peso y día. **Casos:** el hombre de 80 kg necesita al menos 66,4 g y la
   mujer de 60 kg, 49,8 g; los dos repartos del criterio 3 lo cumplen.
5. Dado un usuario menor de 18 años, cuando introduce su edad, entonces la app
   no calcula objetivos y le explica por qué.
6. La pantalla de resultados avisa de que el cálculo es orientativo y no
   sustituye el consejo de un profesional.

**Por qué Mifflin-St Jeor y no Henry (2005) (D1):** EFSA (2013) considera
igual de válidas para adultos sanos en Europa cinco ecuaciones, entre ellas
Mifflin et al. (1990) y Henry (2005), y aplica sus factores a todas ellas. Para
sus tablas eligió Henry (2005) «por razones prácticas». Por tanto, usar los
factores de EFSA con Mifflin-St Jeor es válido.

**Limitación conocida:** en la comparación de EFSA con adultos de 60 a 96 años,
Mifflin-St Jeor acierta dentro de ±10 % en el 33 % de las mujeres y el 57 % de
los hombres, frente al 73 % y el 71 % de Henry (2005). En mayores de 60 años el
objetivo puede quedar bajo. Si eso importa, se cambia a Henry (2005).

**Notas:**
- EFSA 2013: energía, *EFSA Journal* 2013;11(1):3005
  (<https://www.efsa.europa.eu/en/efsajournal/pub/3005>). Los nombres de los
  niveles salen del resumen y del apartado 6.1.2; la validez de las cinco
  ecuaciones, de la tabla 6 y el apéndice 14A; la comparación en mayores, del
  apéndice 10. Datos tomados del cuaderno de fuentes del dueño, sin cotejar
  aún página a página con el PDF.
- EFSA 2010: carbohidratos y grasas
  (<https://www.efsa.europa.eu/en/press/news/nda100326>).
- EFSA 2012: proteína, *EFSA Journal* 2012;10(2):2557
  (<https://www.efsa.europa.eu/en/press/news/120209>).
- Mifflin MD, St Jeor ST y otros, *Am J Clin Nutr* 1990;51(2):241-247.
  Se ajustó con adultos de 19 a 78 años.
- El corte en 18 años del criterio 5 coincide con EFSA (2013), que trata como
  adultos a partir de los 18 años.

### HU-02 · Cambiar los objetivos

**Como** usuario, **quiero** cambiar los objetivos calculados, **para**
adaptarlos a lo que me diga un profesional.

**Prioridad:** Must · **Origen:** D1

**Criterios de aceptación:**

1. Dados unos objetivos calculados, cuando el usuario cambia la energía o
   cualquiera de los macros, entonces la app guarda y usa los valores nuevos.
2. Dado un objetivo cambiado a mano, entonces la app indica que es un valor del
   usuario y no el calculado.
3. Dado un objetivo cambiado, cuando el usuario elige volver al cálculo,
   entonces se recuperan los valores de HU-01.
4. Dado un valor imposible (negativo, cero o macros cuya energía supera el
   total), entonces la app no lo guarda y explica el motivo.

### HU-03 · Buscar por nombre y marca

**Como** usuario, **quiero** buscar un producto por su nombre y su marca,
**para** encontrar exactamente el que he comprado.

**Prioridad:** Must · **Origen:** C1, C3

**Criterios de aceptación:**

1. Dado el catálogo, cuando el usuario escribe palabras del nombre y de la
   marca, entonces aparecen los productos que contienen todas esas palabras.
   No distingue mayúsculas ni tildes.
2. Cada resultado muestra el nombre, la marca y la energía por 100 g o 100 ml.
3. **Caso de prueba:** los 4 productos del desayuno del análisis competitivo
   aparecen en los primeros resultados de su búsqueda:

   | Producto | Búsqueda | Registro en AESAN 2022 (hoja `DATOS`) |
   |---|---|---|
   | Tomate rallado de Mercadona | «tomate rallado hacendado» | `8480000160041` HACENDADO TUMACA TOMATE ACEITE DE OLV |
   | Pan Bimbo Natural 100 % | «bimbo natural 100» | `8412600009345` BIMBO NATURAL 100% PAN DE MOLDE BLANCO, y otras variedades |
   | Pechuga de pavo Campofrío | «pechuga pavo campofrio» | `8410320002585` CAMPOFRIO PAVOFRIO ENTERO FIAMBRE PECHUGA DE PAVO, y otras |
   | Mantequilla de cacahuete Prozis | «cacahuete prozis» | `5600826202982` PROZIS CACAHUETE |

4. Dada una búsqueda sin resultados, entonces la app lo dice y no inventa un
   producto (P6).

**Notas:**
- **Lo sé** (comprobado el 10/12/2026 con `explorar_aesan.py buscar`): los 4
  productos están en AESAN 2022.
- **Pero buscar «tomate rallado» no encuentra el de Mercadona**, porque AESAN lo
  llama «tumaca». Para cumplir el caso 3 hacen falta **sinónimos de búsqueda**
  (tomate rallado ↔ tumaca), como los de P19 en #12.
- **Lo supongo:** el registro elegido es el producto exacto del análisis
  competitivo. Hay que confirmarlo con el EAN del envase. **Pendiente** de una
  respuesta externa que espera el dueño (10/12/2026).

### HU-04 · Escanear el código de barras

**Como** usuario, **quiero** escanear el código de barras del envase, **para**
registrar sin escribir.

**Prioridad:** Must · **Origen:** F1, D1

**Criterios de aceptación:**

1. Dado un EAN que está en el catálogo, cuando el usuario lo escanea, entonces
   la app abre la ficha de ese producto.
2. Dado un EAN que no está en el catálogo, cuando el usuario lo escanea,
   entonces la app dice que no lo tiene y **no ofrece crearlo** (regla RC-03, apartado 7).
3. Dado un código que no es un EAN válido (dígito de control incorrecto),
   entonces la app lo indica en lugar de buscarlo.
4. **Caso de prueba:** los EAN del caso 3 de HU-03 abren su producto.

### HU-05 · Encontrar alimentos frescos

**Como** usuario, **quiero** encontrar alimentos frescos, **para** registrar
todo lo que como y no solo lo envasado.

**Prioridad:** Must · **Origen:** F1, D1

**Bloqueada por:** la autorización de reutilización de BEDCA. La solicitud está
por presentar, porque la sede electrónica estaba en mantenimiento el 10/12/2026
(#14, #15).

**Criterios de aceptación:**

1. Dado el catálogo con una fuente de frescos autorizada, cuando el usuario
   busca un fresco por su nombre común, entonces aparece en estado crudo o
   fresco, con su fuente (HU-11).
2. **Caso de prueba:** los 15 frescos con resultado «sí» de la muestra de #12
   (`bedca.md`, apartado 3.1) aparecen al buscarlos por su nombre común,
   incluido «brócoli», que BEDCA llama «brécol».
3. Dado un fresco que ninguna fuente autorizada tiene, entonces la app no lo
   muestra con valores inventados (P6).

**Notas:** BEDCA cubre 15 de los 20 frescos más frecuentes en AESAN (#12). De los
otros 5, cuatro solo están en parte y el limón no está. Quedan como limitación
documentada o para el spike de fuentes extranjeras abiertas (CIQUAL, USDA).

### HU-06 · Indicar la cantidad

**Como** usuario, **quiero** indicar la cantidad en gramos, mililitros o
raciones, **para** que las cifras sean las mías.

**Prioridad:** Must · **Origen:** C3, F3, D1

**Decisión (D1):** las raciones salen de la tabla del Ministerio de Sanidad
(`bedca.md`, apartado 7, opción A).

**Bloqueada por (solo las raciones):** aclarar la licencia de esa tabla. **No lo
sé:** si se puede reutilizar en la app; `bedca.md` lo deja como condición. No
se abre ticket hasta recibir respuesta (D1).

**Criterios de aceptación:**

1. Dado un alimento con valores por 100 g, cuando el usuario indica una cantidad
   en gramos, entonces cada nutriente = valor por 100 g × cantidad ÷ 100 (regla
   de tres, AGENTS.md §3). **Caso:** 150 g de un alimento con 18 kcal/100 g →
   27 kcal.
2. Ídem con mililitros para los alimentos con valores por 100 ml.
3. Dado un alimento con valores por 100 g, entonces la app no ofrece mililitros,
   y al revés. No hay conversión entre masa y volumen sin densidad de una fuente.
4. Los cálculos no modifican el valor original guardado del catálogo (L1).
5. *(Bloqueado)* Dado un alimento de un grupo de la tabla del Ministerio,
   cuando el usuario elige «ración», entonces la app muestra la ración
   orientativa de su grupo con su rango en gramos y la fuente, y el usuario
   confirma los gramos antes de registrar. La tabla da rangos por grupo, no un
   valor por alimento, así que la app no elige un número dentro del rango por
   su cuenta (P6).
6. *(Bloqueado)* Dado un alimento sin grupo en la tabla, entonces la app no
   ofrece raciones, solo gramos o mililitros.

### HU-07 · Organizar en comidas

**Como** usuario, **quiero** organizar mis registros en comidas, fijas o
configuradas por mí, **para** revisar mi día a mi manera.

**Prioridad:** Should · **Origen:** D1

**Criterios de aceptación:**

1. Dado un usuario nuevo, entonces su día tiene cuatro comidas por defecto:
   desayuno, comida, cena y picoteo.
2. Dado un registro nuevo, cuando el usuario lo añade, entonces elige la comida
   a la que pertenece.
3. *(Opcional)* Cuando el usuario añade, renombra o quita una comida, entonces
   los cambios valen para los días siguientes.

4. Dada una comida con registros, cuando el usuario la borra, entonces la app
   avisa antes de cuántos registros se van a borrar y, si confirma, se borran
   con ella (D1). Si cancela, no cambia nada.

### HU-08 · Modificar o eliminar un registro

**Como** usuario, **quiero** modificar o eliminar un registro, **para** arreglar
errores sin rehacerlo.

**Prioridad:** Must · **Origen:** C3

**Criterios de aceptación:**

1. Dado un registro, cuando el usuario cambia la cantidad, la unidad o la
   comida, entonces los totales del día se recalculan.
2. Dado un registro, cuando el usuario lo elimina, entonces desaparece y los
   totales se recalculan.
3. Dada una eliminación, entonces la app pide confirmación o permite deshacerla.
4. Cambiar un registro no cambia el alimento del catálogo.

### HU-09 · Ver lo consumido frente al objetivo

**Como** usuario, **quiero** ver lo consumido frente a mi objetivo, **para**
decidir qué como después.

**Prioridad:** Must · **Origen:** —

**Criterios de aceptación:**

1. Dado un día con registros, entonces la app muestra la energía, los hidratos,
   las grasas y la proteína consumidos, el objetivo y lo que falta o sobra.
2. Los totales son la suma exacta de los registros del día (comprobable a mano).
3. Dado un registro con un nutriente desconocido, entonces el total indica que
   está incompleto, en lugar de contarlo como cero (HU-12, P6).

### HU-10 · Consultar días pasados

**Como** usuario, **quiero** consultar días pasados, **para** ver si mantengo el
hábito.

**Prioridad:** Should · **Origen:** —

**Criterios de aceptación:**

1. Dado un día anterior con registros, cuando el usuario lo elige, entonces ve
   sus registros y sus totales frente al objetivo que tenía ese día.
2. Dado un día sin registros, entonces la app lo indica.
3. Cambiar hoy el objetivo no cambia el objetivo guardado de los días pasados.

### HU-11 · Ver la fuente y la fecha de cada dato

**Como** usuario, **quiero** ver de qué fuente y fecha es cada dato, **para**
saber de dónde sale lo que registro.

**Prioridad:** Must · **Origen:** L1, N1

**Criterios de aceptación:**

1. Dado cualquier alimento, entonces su ficha muestra el nombre de la fuente y
   la fecha de sus datos o de su última actualización.
2. Con varias fuentes en el catálogo, cada alimento muestra la suya, no una
   general.
3. Los textos usan «fuente oficial» y nunca «certificado», «avalado» ni nada que
   insinúe que el organismo respalda la app (L1).
4. **Caso:** un producto de AESAN 2022 cita AESAN y 2022, y la ficha avisa de
   que los datos son de productos del mercado español en 2022 y pueden haber
   cambiado desde entonces (composición, marca o nombre, o retirada del
   mercado). Lo exige la resolución de AESAN del 11/12/2026.

### HU-12 · Distinguir un valor que falta o es estimado

**Como** usuario, **quiero** distinguir un valor que falta o es estimado,
**para** no tomar como cierto lo que no lo es.

**Prioridad:** Should · **Origen:** F2, N1

**Criterios de aceptación:**

1. Dado un nutriente sin valor en la fuente, entonces la ficha lo muestra como
   «desconocido», nunca como 0 (P6).
2. Dado un valor que la fuente marca como estimado o imputado, entonces la
   ficha lo distingue del medido. Solo se aplica a las fuentes que lo marcan.

**AESAN 2022:** solo se aplica el criterio 1. La resolución de AESAN del
11/12/2026 confirma que ningún campo de su base de datos distingue los valores
de la etiqueta de los asignados durante la depuración; los criterios de
depuración están en el informe metodológico de AESAN (2025).

### HU-13 · Tener una cuenta

**Como** usuario, **quiero** tener una cuenta, **para** no perder mis registros
si cambio de móvil.

**Prioridad:** Must · **Origen:** D1

**Criterios de aceptación:**

1. Dado un usuario con cuenta, cuando inicia sesión en otro móvil, entonces
   recupera sus objetivos y sus registros.
2. Las cuentas son propias del proyecto, sin Firebase (AGENTS.md §2).
3. Dado un usuario que borra su cuenta, entonces se borran sus datos personales
   (RNF-05).

4. Dado un usuario sin cuenta, cuando abre la app por primera vez, entonces
   tiene que crear una cuenta o iniciar sesión antes de registrar nada. La
   cuenta es obligatoria (D1).

**Consecuencias:**
- Las pantallas de la cuenta cuentan en el límite de la configuración inicial
  (RNF-02).
- El alta y el primer inicio de sesión necesitan conexión. Después se aplica
  RNF-01.

### HU-17 · Importar una fuente oficial

**Como** mantenedor, **quiero** importar una fuente oficial conservando los
valores originales y su referencia, **para** poder rastrear cada dato.

**Prioridad:** Must · **Origen:** L1

**Criterios de aceptación:**

1. Solo se importa una fuente que cumpla las cuatro condiciones (RC-03,
   apartado 7):
   - un responsable oficial o científico;
   - una metodología publicada;
   - una licencia o autorización para el uso previsto;
   - una fecha de los datos conocida.
   La importación registra cómo se comprobó cada una.
2. Dado un fichero de la fuente, cuando se importa, entonces cada valor guarda
   el original sin cambios, su unidad original, la fuente, la fecha y el
   identificador del registro de origen.
3. Dada la misma importación hecha dos veces, entonces el catálogo queda igual
   (no duplica).
4. Dado el fichero de origen, entonces se puede comprobar con su huella SHA-256
   (AGENTS.md §5.6).

### HU-18 · Detectar duplicados al importar

**Como** mantenedor, **quiero** que la importación detecte duplicados, **para**
que no haya dos fichas del mismo producto.

**Prioridad:** Must · **Origen:** D1

**Criterios de aceptación:**

1. Dentro de una fuente: dos registros con el mismo EAN se marcan como
   duplicado y no se crean dos fichas. **Caso:** un fichero de prueba con un EAN
   repetido. La hoja `DATOS` de AESAN no tiene ninguno (`aesan.md`, apartado
   3.3).
2. Dados registros con el mismo nombre y la misma marca pero distinto EAN,
   entonces se señalan como posible duplicado, pero no se fusionan: pueden ser
   formatos distintos del mismo producto. **Caso:** los 1.719 grupos de la hoja
   `DATOS` (`aesan.md`, apartado 3.3).
3. Dado un posible duplicado, entonces lo revisa una persona antes de
   fusionarlo. No se mezclan valores automáticamente (P6).
4. Entre fuentes sin EAN común (por ejemplo, AESAN y BEDCA): se señala como
   posible duplicado la pareja que cumple las cuatro reglas de P19
   (`bedca.md`, apartado 5): mismo nombre base normalizado y pasado por la
   tabla de sinónimos, mismo grupo, mismo estado y nutrientes compatibles
   cuando las dos fuentes los tienen. Lo revisa una persona (criterio 3).
   **Caso:** «brócoli» de AESAN y «brécol» de BEDCA salen como posible
   duplicado. Regla aceptada por el dueño (D1).

## 5. Después del MVP

| ID | Historia | MoSCoW |
|---|---|---|
| HU-14 | Como usuario, quiero registrar con una foto del plato, para registrar más rápido | Won't (esta vez) |
| HU-15 | Como usuario, quiero repetir una comida de otro día, para no registrarla otra vez | Won't (esta vez) |
| HU-16 | Como usuario, quiero ver gráficas de mi evolución semanal, para ver mi progreso | Won't (esta vez) |
| — | Planificación de comidas | Won't (esta vez) |

La forma «Como… quiero… para…» de HU-14, HU-15 y HU-16 la he redactado a partir
de su título; hay que revisarla.

## 6. Dudas abiertas

Las dos esperan a terceros.

| # | Historia | Duda |
|---|---|---|
| 1 | HU-06 | Licencia de la tabla de raciones del Ministerio |
| 2 | HU-03 | Confirmar con el EAN del envase que los registros del caso de prueba son los productos exactos |

## 7. Reglas del catálogo

| ID | Regla | Cómo se comprueba | Historias | Origen |
|---|---|---|---|---|
| RC-01 | Los nutrientes salen siempre de una fuente. La app solo calcula aritmética (cantidad y ración, regla de tres) y las fórmulas citadas de HU-01 | Pruebas del dominio: cada nutriente mostrado es el valor de la fuente o el resultado de la regla de tres (HU-06, criterios 1 y 4); revisión de que no hay valores fijos en el código | HU-01, HU-06, HU-09 | N1; AGENTS.md §3 |
| RC-02 | Se citan la fuente y la fecha de cada dato; no se desnaturaliza el dato ni se insinúa el aval del organismo. En AESAN 2022, además, la ficha avisa de que los datos son de 2022 y pueden haber cambiado, y de que la recogida la hizo una empresa externa a partir del etiquetado | HU-11, criterios 1 a 4; revisión de los textos de la app | HU-11, HU-17 | L1; resolución de AESAN del 11/12/2026 ([aesan.md](../investigacion/aesan.md), apartado 10) |
| RC-03 | El catálogo solo tiene alimentos que vienen de una fuente oficial. El usuario no puede añadir productos por su cuenta | Revisar que ninguna pantalla permite crear un alimento; prueba: un EAN que no está en el catálogo no ofrece crearlo (HU-04, criterio 2); toda ficha tiene fuente (HU-11) | HU-04, HU-11, HU-17 | D1 |
| RC-04 | Los datos descargados de terceros no se guardan en el repositorio | Revisión humana del diff; más adelante, un check de CI que rechace `.xlsx`, `.pdf` y `.csv` (AGENTS.md §5.6) | HU-17 | AGENTS.md §5.6 |
