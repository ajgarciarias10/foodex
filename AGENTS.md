# Foodex · cómo se construye

Documento único del proyecto: lo leen el dueño, Claude Code y el motor. Si una
norma no está aquí, no es norma. Si otro documento contradice a este, gana este.

Cada apartado lleva su estado:

- **Decidido**: es norma.
- **Propuesto**: borrador pendiente de hablar; aún no obliga.
- **Abierto**: falta una decisión del dueño.

Cada norma dice también **quién la comprueba**: una máquina (CI, hook o ajuste
de GitHub) o una persona. Lección de CleverTracker: de 15 normas solo 4 las
comprobaba una máquina, y las otras 11 se incumplieron.

---

## 1. Qué es el proyecto · Propuesto

Foodex es una app móvil de gestión personal de la nutrición para el mercado
español. Es el Trabajo Fin de Grado del dueño: analizar, diseñar, implementar y
evaluar un prototipo aplicando Ingeniería del Software.

Tiene tres capacidades:

1. **Catálogo de alimentos con procedencia verificable.** Los alimentos están
   normalizados y validados, y no hay duplicados.
2. **Seguimiento nutricional.** Calorías, macros, progreso y planificación.
3. **Registro simplificado.** Identificación automática del alimento.

Se diferencia por **la calidad del dato y la facilidad de registro**, no por el
tamaño del catálogo.

Fuera de alcance: entrenamientos, rutinas y salud general.

Base de negocio heredada: `~/projects/clevertracker-planes-2026-11-25.md`
(secciones 1–3 y 13).

> Pendiente de hablar: usuarios objetivo, alcance mínimo del prototipo y
> calendario del TFG.

## 2. Stack · Abierto

Nada decidido. La tabla es un punto de partida para discutir.

| Pieza | Propuesta | Por qué | Alternativa |
|---|---|---|---|
| App | Flutter + Riverpod | Ya conocido, y Android, iOS y web con un solo código | Kotlin Multiplatform, React Native |
| Datos en el móvil | Base local (Drift o Hive) | Funciona sin conexión | — |
| Servidor | Postgres 18 + una API | Postgres estándar evita quedar atado a un proveedor | Supabase autoalojado |
| Cuentas | Propias, sin Firebase | Decisión ya tomada en CleverTracker | — |
| Infraestructura | Docker Compose en el servidor actual, con copias cifradas fuera desde el primer día (nivel N1) | Coste ~0 € y no se pierden datos | — |
| Desarrollo con IA | `motor` + LangGraph (sección 5.3) | Ya funciona en el servidor | — |

Regla para cuando se decida: cada pieza se anota con su versión exacta y un ADR
corto en `docs/adr/`.

## 3. Patrones · Propuesto

- **Arquitectura por capas.** Cada funcionalidad tiene `domain` (reglas puras,
  sin dependencias), `data` (repositorios y fuentes) y `presentation`
  (pantallas y estado). `domain` no importa nada de las otras dos.
- **Puertos y adaptadores en los bordes.** Todo lo externo entra por una
  interfaz del dominio: identidad, fuentes de alimentos y modelo de
  reconocimiento. Cambiar de proveedor es escribir un adaptador.
- **La app solo habla con nuestro servidor.** Las claves y los límites de
  terceros viven en el servidor.
- **Sin conexión primero.** Lo que ya está en el móvil no espera a la red.
- **Los nutrientes salen de un dato verificado,** siempre de una fila del
  catálogo con su fuente. Solo se calcula aritmética, por ejemplo la regla de
  tres por ración.
- **Decisiones en ADR:** una página por decisión, con el contexto, lo decidido
  y lo descartado.
- **Configuración por variables de entorno.** Nada de URLs ni claves en el
  código.

## 4. Prohibiciones · Propuesto

| # | Prohibido | En su lugar | Quién lo comprueba |
|---|---|---|---|
| P1 | **Decir que sabes algo cuando no lo sabes** | Decir «no lo sé» (norma A2, sección 5.4) | Ver A2 |
| P2 | **Crear ramas de más** | Una rama por ticket. Como mucho 3 ramas `feature/` abiertas a la vez. Una rama vive 7 días como máximo o se cierra | CI semanal que cuenta ramas y su antigüedad |
| P3 | Hacer push directo a `main` o `develop` | Siempre mediante una PR | Protección de ramas en GitHub (**pendiente de configurar**, sección 8) |
| P4 | Subir secretos a git | `.env` ignorado y `.env.example` sin valores | gitleaks en CI |
| P5 | Dar algo por terminado sin comprobar que funciona | Se definirá con la sección 6 | Pendiente |
| P6 | Inventar datos nutricionales o métricas | Dato con fuente, o «desconocido» | Pruebas del dominio y revisión |
| P7 | Añadir una dependencia o tecnología sin preguntar | Proponerla con su motivo | Revisión de cambios en el fichero de dependencias |
| P8 | Duplicar documentación | Una sola fuente y enlaces a ella | Revisión humana |
| P9 | Escribir una norma sin forma de comprobarla | Toda norma nueva llega con su comprobación, o se queda como guía | Revisión de cambios en `AGENTS.md` |
| P10 | Borrar, reescribir historia publicada o hacer push forzado sin permiso | Preguntar antes | Protección de ramas (**pendiente de configurar**) y revisión humana |

## 5. Flujo de trabajo

### 5.1 Ramas: Git Flow · Propuesto

```text
main      ──●──────────────●────────●──     solo versiones publicadas (tag vX.Y.Z)
             \            /        / \
hotfix/       \          /   ●────●   \     de main → a main y develop
develop   ─────●──●──●──●──────────────●──  integración
               \    /  \  /
feature/        ●──●    ●●                  de develop → a develop
release/              ●─●                   de develop → a main y develop
```

| Rama | Sale de | Vuelve a | Nombre | Cómo se fusiona |
|---|---|---|---|---|
| `feature/` | `develop` | `develop` | `feature/<nº-issue>-<slug>`, p. ej. `feature/12-buscar-alimento` | Squash: un commit por ticket |
| `bugfix/` | `develop` | `develop` | `bugfix/<nº-issue>-<slug>` | Squash |
| `release/` | `develop` | `main` y `develop` | `release/1.2.0` | Merge commit y tag `v1.2.0` en `main` |
| `hotfix/` | `main` | `main` y `develop` | `hotfix/1.2.1` | Merge commit y tag `v1.2.1` |

- `main` y `develop` son las dos únicas ramas permanentes.
- Versionado semántico: MAYOR.MENOR.PARCHE.

**Ajustes del repo y uso de ramas · Decidido (28/11/2026)**

- **La rama por defecto es `develop`.** Así GitHub propone `develop` como destino
  de las PR y `Closes #N` cierra la issue al fusionar.
- **GitHub borra la rama al fusionarla.** La copia local se borra a mano con
  `git branch -D <rama>`: después de un squash, `-d` siempre avisa de que la rama
  «no está fusionada», porque el squash crea un commit nuevo. Usar `-D` solo
  cuando la PR esté *Merged*.
- **Los spikes que cambian ficheros usan `feature/`**, con `spike` en el nombre:
  `feature/4-spike-tabula`. No existe el prefijo `spike/`.

| Lo comprueba | Cómo |
|---|---|
| Rama por defecto y borrado automático | Ajustes del repo (`gh repo view --json defaultBranchRef,deleteBranchOnMerge`) |
| Nombres de rama | Revisión humana de la PR |

### 5.2 Tickets · Propuesto

**Qué es un ticket:** un uso concreto con un solo objetivo. No equivale a un
fichero: es un trozo pequeño de funcionalidad, completo (dominio, datos,
pantalla y prueba) y que se puede probar por sí solo.

- **Un objetivo, una lista cerrada de ficheros y una ejecución del motor.** El
  ticket dice *qué* se consigue; `--file` y `--new` dicen *dónde* se puede
  tocar. El motor rechaza cualquier fichero fuera de esa lista.
- **Tamaño:** de 1 a ~8 ficheros y menos de 95 KB en total, que es el límite
  del motor. Si no cabe, se parte en dos tickets.
- **Un ticket no se reutiliza.** Lo que aparezca por el camino («ya que
  estamos…») va a un ticket nuevo.
- Borrar o renombrar ficheros y los binarios no los hace el motor: van en un
  commit aparte hecho a mano.

**Dónde viven los tickets · Decidido (28/11/2026):** en **GitHub Issues**, que
deja rastro visible para la memoria del TFG. Los spikes llevan la etiqueta
`spike`. El tablero de GitHub Projects queda **Abierto**. Cada issue lleva:

- **Objetivo**: una frase.
- **Ficheros en propiedad**: lo único que se puede tocar.
- **Hecho cuando**: criterios comprobables.
- **Pruebas**: qué prueba demuestra que funciona.
- **Cómo se hará**: el plan aprobado antes de empezar (norma A1).

**Tareas sin cambios en el repo · Decidido (28/11/2026):**

- Si una tarea **no cambia ficheros del repo** (por ejemplo, una consulta o una
  comparación), lleva issue, pero **no rama ni PR**. Sus resultados van como
  comentario en la propia issue, y la issue se cierra a mano.
- **No se guarda una copia del ticket en el repo** (por ejemplo, `ticket.md`): la
  issue es la única fuente (P8).

| Lo comprueba | Cómo |
|---|---|
| Que cada cambio tenga issue | La PR enlaza su issue con `Closes #N`; revisión humana |
| Sin copias del ticket | Revisión humana del diff (P8) |

### 5.3 Desarrollo con el motor (LangGraph)

**Lo que existe hoy** (comprobado el 25/11/2026 en `~/projects/motor-agentico`):

```text
ContextReader → Coder → Reviewer ─ok→ fin
                  ↑         │
                  └─retry───┘   (si falla o hay duda → Owner: decides tú)
```

1. `git switch -c feature/<nº>-<slug> develop`
2. `motor plan --ticket <ticket> --file <ruta>`: comprueba rutas, ticket y
   tamaño **sin gastar IA**.
3. `motor run --ticket <ticket> --file <ruta> [--new <ruta>] "<orden>"`: el
   motor escribe el código y lo revisa.
4. Lees el diff. Si te convence, `motor apply <id>`. Si el motor se para para
   preguntarte, `motor resume <id> --retry "…"` o `--stop`.
5. Pruebas en local, commit, push y PR hacia `develop`.

Límites reales del motor:

- Solo texto UTF-8.
- No borra, no renombra y no admite binarios.
- Unos 95 KB de contexto por tarea.
- **No hace commit ni push.**
- Su revisor **no lee este fichero**: solo ve el ticket, el perfil y el diff.

**Lo que falta construir** (decidido para CleverTracker, todavía sin hacer):

- [ ] Perfil `foodex` en el motor, con las prohibiciones de la sección 4
      dentro, para que el revisor las aplique.
- [ ] Nodo **Documentador**: actualiza la documentación afectada.
- [ ] Nodo **Aprendizaje**: anota lo aprendido del ticket.
- [ ] `motor apply` ejecuta las pruebas y después hace commit y push a la rama
      del ticket, y se niega a hacerlo en `main` o `develop`.

**Uso eficiente de agentes:**

- Un ticket por ejecución.
- Enviar solo los ficheros del ticket, nunca el repo entero.
- `motor plan` siempre antes de `run`.
- Diseño, investigación y documentación con Claude Code; código con el motor.
- Un solo agente por rama.

### 5.4 Normas para los agentes · Decidido (26/11/2026)

Valen para cualquier agente: Claude Code, el motor u otro.

**A1. Primero se decide cómo y después se hace.** Antes de empezar cualquier
tarea, el agente propone cómo la va a hacer y el dueño lo aprueba. Hasta esa
aprobación el agente no escribe código ni toca ficheros. La propuesta incluye:

- **Qué** se va a conseguir y cuándo estará hecho.
- **Con qué herramienta** se hace (tabla de abajo) y por qué.
- **Qué ficheros** se tocan.
- **Qué riesgos o dudas** hay.

Si a mitad de la tarea el plan deja de valer, el agente para y vuelve a
proponer. No cambia de plan por su cuenta.

**A2. Si no lo sabe, dice «no lo sé».** El agente no inventa, no supone en
silencio y no rellena huecos con lo que parece probable. Distingue siempre tres
casos:

- **Lo sé**, y da la fuente: fichero, comando que ejecutó o URL.
- **Lo supongo**, y lo dice así.
- **No lo sé**, y dice cómo se podría averiguar.

Decir «no lo sé» es la respuesta correcta, no un fallo.

**A3. Un humano revisa siempre.** Nada de lo que hace un agente entra en
`develop` ni en `main` sin la revisión del dueño, tampoco lo que ya aprobó el
revisor del motor. El agente entrega:

- El diff.
- La salida de las pruebas, cuando las haya (sección 6).
- Una explicación en palabras sencillas de qué cambió y por qué.

| Lo comprueba | Cómo |
|---|---|
| A1 | El ticket lleva un apartado «Cómo se hará» aprobado antes de empezar |
| A2 | Revisión humana, y el revisor del motor cuando el perfil `foodex` lleve esta norma |
| A3 | Protección de ramas: una PR no se fusiona sin la aprobación del dueño (**pendiente de configurar**; hasta entonces, solo el dueño fusiona) |

**Con qué herramienta se hace cada cosa · Propuesto**

| Tipo de trabajo | Herramienta | Por qué |
|---|---|---|
| Implementar un ticket acotado (objetivo y ficheros claros) | Motor | Escribe y revisa; no ejecuta nada |
| Escribir pruebas para código que ya existe | Motor | Es acotado y en ficheros de texto |
| Arrancar el proyecto y configurar Android e iOS | Claude Code o el dueño | Genera binarios y decenas de ficheros |
| Depurar un fallo | Claude Code | Hay que ejecutar, ver el error y repetir |
| Refactorizar, renombrar o mover ficheros | Claude Code | El motor no borra ni renombra, y su límite es de 95 KB |
| Diseñar, investigar o decidir | Claude Code y el dueño | No hay ficheros que tocar, hay que pensar |
| Ajustar cómo se ve una pantalla | El dueño, con la app abierta | Hay que mirarla |
| Servidor, despliegue y base de datos en vivo | Claude Code, con permiso expreso | Toca sistemas reales |

### 5.5 Skills auxiliares · Propuesto

**`watermarks-remover`** (instalado en `~/.claude/skills/watermarks-remover/`).
Tiene dos skills:

- `clean-user-facing-text`: limpia caracteres Unicode invisibles y pule la
  redacción sin cambiar los hechos.
- `remove-ai-marks`: quita metadatos de procedencia (C2PA, EXIF, XMP) de
  imágenes y documentos. Necesita su servicio HTTP en marcha, por defecto en
  `127.0.0.1:8765`.

| Uso | ¿Permitido? |
|---|---|
| Limpiar Unicode invisible en documentación y textos de la app (evita fallos raros en búsquedas y comparaciones) | Sí |
| Pulir textos de la interfaz, el README o la documentación | Sí |
| Quitar EXIF y ubicación GPS de las fotos de platos antes de guardarlas o publicarlas (privacidad del usuario) | Sí |
| Negar o disimular que se usa IA | **No.** El uso de IA se reconoce abiertamente (sección 7). Su propia descripción lo excluye |
| Quitar la marca de agua o la autoría de imágenes de terceros | **No** (derechos de autor) |

Como cualquier tarea, su uso se propone antes (norma A1).

### 5.6 Datos externos · Decidido (28/11/2026)

Los datos descargados de terceros (Excel, PDF, CSV, páginas web) **no se suben al
repositorio**.

- Se guardan en `~/datos/foodex/<fuente>/<edición o fecha>/`, por ejemplo
  `~/datos/foodex/aesan/2022/`.
- Cada carpeta lleva un `SHA256SUMS` con la huella de cada fichero, para
  comprobar que no ha cambiado (`sha256sum -c SHA256SUMS`).
- El informe de cada fuente, en `docs/investigacion/`, indica la ruta, el origen,
  la fecha de descarga y las huellas.
- Al repo solo van los informes y los scripts de solo lectura que los reproducen.

| Lo comprueba | Cómo |
|---|---|
| No se suben datos ni binarios | Revisión humana del diff; más adelante, un check de CI que rechace `.xlsx`, `.pdf` y `.csv` (sección 6) |
| Huellas | `sha256sum -c SHA256SUMS` en la carpeta de la fuente |

## 6. Testing y CI/CD · Pendiente

Se documentará cuando esté definida la arquitectura (secciones 2 y 3). Hasta
entonces no hay normas de pruebas.

Lo único que ya está decidido y depende de CI son las comprobaciones de autoría
de la sección 7.

## 7. Commits y PR · Propuesto

**Commits:** [Conventional Commits](https://www.conventionalcommits.org/), en
español y en imperativo.

```text
<tipo>(<ámbito>): <qué hace, ≤ 72 caracteres>

<por qué, si no es obvio>

Refs #<nº-issue>
```

- Tipos: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`, `perf`.
- Ejemplo: `feat(catalogo): buscar alimentos por nombre y marca`.
- Commits pequeños: un cambio lógico por commit.

**PR:**

- Una PR por ticket, con el título en el mismo formato.
- Menos de ~400 líneas cambiadas. Si es más grande, se parte el ticket.
- La plantilla pide qué cambia, por qué, cómo probarlo, capturas si hay
  interfaz y una lista de comprobación (pruebas, documentación y sin secretos).
- Para fusionar: CI en verde y la revisión del dueño.

**Autoría · Decidido (26/11/2026; ajustado el 28/11/2026)**

- **El autor de cada commit es siempre el dueño**, con su identidad de git
  (`user.name` y `user.email`). Ningún agente aparece como autor ni como
  committer.
- **En las fusiones hechas desde la web de GitHub, el committer es GitHub.**
  Es un efecto de GitHub, no una marca de IA, y se acepta. En los commits hechos
  en local, el committer también es el dueño.
- **Ninguna marca de IA en el historial:** nada de `Co-Authored-By`,
  `Generated with`, `Asistido-por`, ni nombres de agentes o herramientas
  (Claude, Codex, Gemini, motor…) en el mensaje.
- **Ningún carácter invisible en lo que se sube:** espacios de ancho cero,
  marcas de dirección y similares. Si aparecen, se limpian antes del commit
  (sección 5.5).

| Lo comprueba | Cómo |
|---|---|
| Firma de agente en Claude Code | `.claude/settings.json` con `"attribution": false` |
| Mensaje | Hook `commit-msg`, que rechaza los trailers `*-by:` y los nombres de agentes |
| Autor | CI comprueba que el autor de cada commit de la PR sea el dueño, y que el committer sea el dueño o GitHub (`GitHub <noreply@github.com>`) |
| Caracteres invisibles | CI busca Unicode invisible en el diff |
| Hook saltado con `--no-verify` | CI repite la comprobación del mensaje |

**Uso de IA · Decidido (26/11/2026)**

- Foodex **se desarrolla con IA**, y se dice abiertamente.
- Ese uso es **siempre supervisado**: el dueño aprueba cómo se hará cada tarea
  (A1), el agente dice «no lo sé» cuando no lo sabe (A2) y el dueño revisa todo
  antes de integrarlo (A3).
- **La memoria del TFG lo explica:** qué herramientas se usan, para qué y cómo
  se supervisan.
- **El historial de git no lleva marcas de IA:** el autor de cada commit es el
  dueño, que es quien decide y responde de cada cambio.

## 8. Decisiones pendientes

1. Qué es exactamente el prototipo: usuarios, alcance mínimo y calendario del
   TFG.
2. Stack (sección 2).
3. Qué partes del proyecto serán privadas. El repo `foodex` es **público** y
   puede seguir siéndolo (documentación, investigación y normas). La
   implementación de la app, la obtención de datos y el desarrollo de la base de
   datos **podrían ser privados**: decidir cómo (por ejemplo, un repo privado
   aparte) antes de empezar esa parte. El nombre ya está decidido: `foodex`.
   Se valora hacer privado el propio repo `foodex`. Antes, conseguir GitHub Pro
   (gratis con el GitHub Student Developer Pack): con la cuenta gratuita, un repo
   privado pierde la protección de ramas (punto 5).
4. Si las prohibiciones P1–P10 se aprueban tal cual.
5. Configurar la protección de `main` y `develop` en GitHub. Hasta entonces,
   P3, P10 y A3 dependen solo de la disciplina del dueño.
6. Si se usa un tablero de GitHub Projects (sección 5.2).

Resueltas: dónde viven los tickets (GitHub Issues, sección 5.2, 28/11/2026).
