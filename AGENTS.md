# AGENTS.md — Study Workbench

**Si sos ChatGPT generando o regenerando una materia:** seguí [`GENERAR.md`](GENERAR.md); este archivo no aplica. Lo que sigue es para quien mantiene el repositorio.

## Misión

Fuente versionada del método para configurar ChatGPT Projects de estudio. Solo contiene lo común; lo de cada materia se genera y vive en su Project. Priorizá la experiencia de aprendizaje por encima de la cantidad de documentos, reglas o automatizaciones.

**Principio:** estandarizar formato y calidad; no uniformar la pedagogía entre materias.

## Dónde vive cada cosa

Cada regla vive en un solo archivo. Cambiala ahí y no la copies a otro.

| Archivo | Única fuente de |
| --- | --- |
| `plantillas/instrucciones.md` | Reglas pedagógicas y preferencias del estudiante |
| `plantillas/documentos.md` | Formato de los PDF (independiente de la pedagogía) |
| `plantillas/roadmap.md`, `plantillas/indice.md` | Formato de los documentos de Sources |
| `GENERAR.md` | Procedimiento de generación, iteración y regeneración; jerarquía de evidencia; checklist |
| `README.md` | Flujo de uso para el estudiante y límites de la plataforma |

Si cambia el flujo, actualizá `GENERAR.md` y `README.md` juntos.

## Cómo se usa (no lo rompas)

- Los materiales ya están en Sources. ChatGPT genera `INSTRUCCIONES.md` (se pega), `INDICE.md` y `ROADMAP.md` (se suben a Sources), en varias vueltas hasta la versión final.
- El chat **no puede editar Sources**: todo cambio es una regeneración que pide el estudiante («llegué hasta acá, me queda esto»). No diseñes secciones que se actualicen durante el estudio (estados, registros de progreso).
- Cada día es un chat nuevo y el anterior puede borrarse: la continuidad no depende de la memoria entre chats.
- Las Instructions son lo único siempre presente: mantenelas compactas y sin datos temporales.

## Cambios a este repositorio

- Cambios pequeños, legibles y fáciles de revertir.
- Antes de cambiar una regla común, justificá qué problema repetido resuelve y qué materia podría salir perjudicada. Una adaptación de una materia no pasa a ser regla general sin evidencia de que se repite.
- Las preferencias del estudiante en `plantillas/instrucciones.md` (sin presión temporal, bloques interactivos, modalidades, formulario a la vista, clasificación 🟢🟡🔴⚫) no se quitan ni se suavizan sin que el estudiante lo pida.
- Sin carpetas por materia, scripts ni dependencias. Nunca subas material de cátedra, datos personales ni credenciales.
