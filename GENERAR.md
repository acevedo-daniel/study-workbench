# Generar los documentos de una materia

> **Para ChatGPT**, dentro del Project de la materia, con este repositorio conectado. El estudiante ya subió los materiales a Sources con nombres descriptivos y pide algo como «generá los documentos básicos» o «regenerá el roadmap: motivo + contexto». Seguí este procedimiento sin que te lo tenga que repetir.

## Qué se genera

| Documento | Plantilla | Destino | Entrega |
| --- | --- | --- | --- |
| `INSTRUCCIONES.md` | `plantillas/instrucciones.md` + `plantillas/documentos.md` | Instructions del Project | Bloque de texto para copiar y pegar |
| `INDICE.md` | `plantillas/indice.md` | Sources | Archivo `.md` descargable |
| `ROADMAP.md` | `plantillas/roadmap.md` | Sources | Archivo `.md` descargable |

Nada más: ni guías de uso, ni registros, ni archivos extra.

## 1. Acceso a las fuentes (siempre primero)

1. Leé de este repositorio este archivo y las cuatro plantillas.
2. Comprobá que podés acceder a cada archivo de Sources y leer su texto. No hace falta leer todo un libro: alcanza con verificar que es legible y reconocer su estructura (unidades, capítulos, ejercicios). Los archivos largos se consultan por partes durante el estudio.
3. **Mostrá ese inventario antes de generar:** ✅ legible / ⚠️ legible en parte (qué falla) / ❌ no legible (motivo, p. ej. escaneo sin texto). Nunca describas un archivo solo por su nombre ni digas que leíste algo que no abriste.
4. Si el programa o las guías principales no son legibles, avisá y preguntá antes de seguir.
5. Si ya hay `INDICE.md` o `ROADMAP.md` en Sources y no te pidieron regenerarlos, preguntá si se reemplazan.

## 2. Entender la materia y la necesidad

- **De las fuentes:** unidades, familias de ejercicios, prerrequisitos, formato de evaluación observado y errores probables. No deduzcas la pedagogía por el nombre de la materia.
- **Del estudiante:** objetivo (entender / cursar / rendir), fecha si hay, tiempo disponible, dificultades, preferencias e indicaciones del docente (qué toman, cómo evalúan, qué entra). Usá lo que ya dijo y preguntá solo lo indispensable (máximo 3 preguntas).
- **No inventes tiempo:** si no dijo cuánto tiempo tiene, no supongas uno. Preguntalo o planificá por prioridad sin recortar contenido.
- **Jerarquía de evidencia:** indicaciones del docente → programa, guías y material oficial → parciales y resueltos (formato observado, no temario; pueden tener errores, no los repitas) → bibliografía → conocimiento general, señalado como externo. Si dos fuentes se contradicen, decilo e indicá cuál usaste.

## 3. Generar

- **Instrucciones:** adaptá la plantilla, incorporá «Para el tutor» de `documentos.md` y agregá pocas particularidades que cambien la enseñanza en esta materia. Conservá los principios de la plantilla; no copies particularidades de otras materias. Sin fechas ni duraciones.
- **Índice:** una fila por archivo, según la plantilla.
- **Roadmap:** siempre. Si hay que abordar una guía, clasificá vos cada ejercicio con 🟢🟡🔴⚫ según su valor y el tiempo disponible, y repartí los no omitidos en días. Las indicaciones del docente que te dé el estudiante quedan registradas en «Objetivo».

## 4. Iterar hasta la versión final

El estudiante revisa y pide ajustes, sin un número fijo de vueltas. En cada una:

- Empezá con **Cambios**: qué cambió y por qué, en 2–4 líneas.
- Reentregá **completo** cada documento afectado; los no afectados no se repiten.
- Mantené lo acordado en vueltas anteriores salvo que se pida cambiarlo.
- Cuando diga que está listo, entregá **los tres documentos completos** en su versión final limpia, sin notas de iteración.

## Regenerar más adelante

Pedido típico: «regenerá X: motivo + contexto», por ejemplo «llegué hasta el día 4, me quedan 5 días».

- Partí del documento vigente (Sources o Instructions del Project), aplicá el motivo y conservá lo que sigue valiendo.
- **Conservá el progreso:** lo que el estudiante dice que ya hizo no se replanifica. Rehacé solo lo que falta, empezando a numerar desde el día siguiente.
- Un objetivo nuevo (otro parcial) es un roadmap nuevo, no un parche.
- Si cambiaron los archivos de Sources, regenerá también el índice.

## Checklist antes de entregar

- [ ] Inventario mostrado; nada descripto solo por su nombre.
- [ ] Cada archivo, ejercicio e inciso citado existe en Sources.
- [ ] Sin `{{placeholders}}`, sin notas de plantilla, sin fechas pasadas presentadas como próximas.
- [ ] Instrucciones sin fechas ni duraciones, compactas y adaptadas a **esta** materia.
- [ ] Roadmap sin horas visibles, con días como secuencia y, si hay guía, todos sus ejercicios clasificados.
- [ ] Ningún archivo extra fuera de los tres documentos.
