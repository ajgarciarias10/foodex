# Requisitos no funcionales de Foodex

Fuente única de los requisitos no funcionales (P8). Las historias de usuario
están en [historias-usuario.md](historias-usuario.md), que también explica las
claves de origen.

| | |
|---|---|
| Decididos por | El dueño, el 10/12/2026 |
| Estado | Criterios de comprobación redactados; **pendientes de revisión del dueño** |
| Issue | #17 |

Cada requisito lleva su forma de comprobarlo (P9). Los que todavía no tienen
una comprobación concreta lo dicen.

| ID | Requisito | Cómo se comprueba | Afecta a | Origen |
|---|---|---|---|---|
| RNF-01 | Sin conexión para lo descargado: lo que ya está en el móvil funciona en modo avión (AGENTS.md §3) | Con el móvil en modo avión: buscar un alimento ya descargado, registrarlo, modificarlo y ver el día. Todo funciona, y al volver la conexión se sincroniza sin perder ni duplicar registros | HU-03, HU-06, HU-08, HU-09, HU-10, HU-13 | D1 |
| RNF-02 | La configuración inicial cabe en 7 pantallas o menos (referencia: Cronometer, 7) | Contar las pantallas desde que se abre la app por primera vez hasta ver el primer día listo para registrar | HU-01, HU-13 | C2 |
| RNF-03 | La búsqueda muestra resultados en 1 segundo o menos | Medir en un móvil de referencia, por decidir, el tiempo desde que se escribe hasta que aparecen los resultados, con el catálogo completo descargado. Se cumple si el percentil 95 de 100 búsquedas es ≤ 1 s | HU-03, HU-05 | C3 |
| RNF-04 | La interfaz está en español | Revisión de todas las pantallas: ningún texto visible en otro idioma, salvo nombres propios y marcas | Todas | C1 |
| RNF-05 | Los datos personales se tratan conforme al RGPD | **Pendiente:** antes hay que saber si los datos que guarda Foodex (peso, edad, sexo, lo que come) son «datos de salud» del art. 9 del RGPD. Mínimo comprobable desde ya: borrar la cuenta borra los datos personales (HU-13, criterio 3) | HU-01, HU-13 | D1 |
| RNF-06 | Accesibilidad básica | **Pendiente:** elegir la lista de comprobación. Propuesta: los criterios de nivel A de las WCAG 2.1 aplicables a móvil, como contraste, tamaño de los elementos táctiles y etiquetas para lectores de pantalla | Todas | D1 (IPO) |

## Notas

- **RNF-03:** la referencia de 1 segundo es el límite de Nielsen para que el
  usuario no pierda el hilo (*Usability Engineering*, 1993). No lo he comprobado
  en la fuente original. Lo del percentil 95 sobre 100 búsquedas es una
  propuesta mía para que el requisito se pueda medir; hay que decidirlo.
- **RNF-05:** **lo supongo**, la información sobre peso y alimentación podría
  considerarse dato de salud, lo que exigiría más garantías. Está sin
  investigar: necesitaría su propio spike.
- **RNF-06:** «IPO» es la asignatura de Interacción Persona-Ordenador. Las WCAG
  son una propuesta mía y hay que decidirlas.
