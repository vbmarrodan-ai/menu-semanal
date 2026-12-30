# Menú semanal

App personal para planificar comidas y cenas de la semana en forma de agenda, sin repetir platos y con la
lista de la compra hecha.

- **Web:** página de claude.ai (se sincroniza entre quienes tienen acceso e incluye «Inventar receta con Claude»).
- **Android:** APK instalado directamente (misma app, funciona sin internet, datos guardados en el móvil).
- **iPhone:** web app de pantalla de inicio publicada en GitHub Pages (Safari › Compartir › «Añadir a
  pantalla de inicio»); funciona sin internet y guarda los datos en el iPhone.
- Mismo código para todos: `index.html` + `recetas.json`.

## Qué hace

- **Agenda** de lunes a domingo con comida y cena. Cada hueco: elegir plato, «Sorpréndeme», comer fuera,
  fijar con candado, cambiar por otro, quitar, número de personas y marcar «Ha sobrado» para usar las
  sobras otro día (sin sumarlas a la compra).
- **Generar menú:** semana variada según los gustos de casa; no repite platos de las 3 semanas anteriores
  ni posteriores, prioriza recetas más calóricas y económicas, máximo 1 pescado, mínimo 2 vegetarianas y
  2 de legumbre, recetas cortas entre semana. Todo se cambia en Ajustes.
- **Recetario:** 209 recetas (española tradicional, mediterránea, italiana, asiática, tailandesa, india,
  americana, mexicana, sudamericana y vegetariana) con pasos y tiempos, raciones ajustables, valores
  nutricionales y coste aproximado, y adaptaciones para olla exprés y air fryer. Sin lentejas, curry,
  setas, berenjena, alcachofa, coliflor, brócoli, coles de Bruselas ni cacahuete.
- **Lista de la compra** sumada por secciones, con coste orientativo, casillas y botón para compartirla.
- **Nutrición** media diaria por persona y coste de la semana.

Notas técnicas en `CLAUDE.md`.
