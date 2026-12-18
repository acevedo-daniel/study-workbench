# Generar los documentos de un espacio de estudio

> **Para el generador:** este procedimiento sirve para **ChatGPT Projects** y **Google NotebookLM**, tanto si generas dentro de la plataforma como si eres un agente de código que prepara los documentos para ella. La plataforma destino es la que indica el estudiante; si no está clara, pregúntala antes de empezar. El estudiante pide algo como «genera los documentos básicos» o «regenera el roadmap: motivo + contexto»; sigue este procedimiento sin que tenga que repetirlo.

## Qué se genera

| Documento          | Se arma con                                                                                                       | Destino en ChatGPT Projects | Destino en NotebookLM   | Entrega                            |
| ------------------ | ----------------------------------------------------------------------------------------------------------------- | --------------------------- | ----------------------- | ---------------------------------- |
| `INSTRUCCIONES.md` | `plantillas/instrucciones.md` + bloque de la plataforma en `plantillas/documentos.md` + reglas del perfil elegido | Instructions del Project    | Configure chat → Custom | Texto completo para copiar y pegar |
| `INDICE.md`        | `plantillas/indice.md`                                                                                            | Sources                     | Fuente del notebook     | Según el adaptador de plataforma   |
| `ROADMAP.md`       | `plantillas/roadmap.md`                                                                                           | Sources                     | Fuente del notebook     | Según el adaptador de plataforma   |

Nada más: ni guías de uso, ni registros, ni archivos auxiliares.

## 1. Preparar contexto y verificar fuentes (siempre primero)

1. Carga solo lo que aplica:
   - este archivo y las cuatro plantillas: [plantillas/instrucciones.md](plantillas/instrucciones.md), [plantillas/documentos.md](plantillas/documentos.md), [plantillas/indice.md](plantillas/indice.md) y [plantillas/roadmap.md](plantillas/roadmap.md);
   - **un** adaptador de plataforma: [plataformas/chatgpt-projects.md](plataformas/chatgpt-projects.md) o [plataformas/notebooklm.md](plataformas/notebooklm.md);
   - **un** perfil de dominio principal: [perfiles/ingenieria-cuantitativa.md](perfiles/ingenieria-cuantitativa.md), [perfiles/teoria-y-sistemas.md](perfiles/teoria-y-sistemas.md), [perfiles/tecnologia-y-desarrollo.md](perfiles/tecnologia-y-desarrollo.md) o [perfiles/idiomas-ingles.md](perfiles/idiomas-ingles.md). Como máximo dos en temas híbridos (por ejemplo, Algoritmos: ingeniería cuantitativa + tecnología y desarrollo; Economía cuantitativa: ingeniería cuantitativa + teoría y sistemas).
2. Delimita el inventario según [plantillas/indice.md](plantillas/indice.md). Comprueba el acceso y la legibilidad de cada material del tema. Para una fuente larga, basta con reconocer su estructura (unidades, capítulos, secciones, ejercicios) y consultarla por partes durante el estudio.
3. **Muestra ese inventario antes de generar:** ✅ legible / ⚠️ legible en parte (qué falla) / ❌ no legible (motivo, p. ej., escaneo sin texto). Nunca describas una fuente solo por su nombre ni digas que leíste algo que no abriste.
4. **Sin fuentes cargadas:** informa este estado y completa `INDICE.md` según la plantilla. Sigue con la generación sin inventar archivos. En NotebookLM, recomienda agregar las fuentes sugeridas antes de estudiar o usar ChatGPT Projects para estudiar sin material cargado.
5. Pregunta antes de seguir si el programa, la documentación o las guías principales no son legibles, o si la generación sobrescribiría un documento vigente sin que el estudiante haya pedido regenerarlo.

## 2. Entender el tema, el objetivo y la evidencia

- **De las fuentes:** estructura, habilidades centrales, prerrequisitos, criterio de evaluación o de logro y errores probables. No deduzcas la pedagogía solo por el nombre del tema.
- **Del estudiante:** objetivo (entender / cursar / rendir / aplicar en un proyecto / dominar una habilidad), fecha límite si la hay, tiempo disponible, dificultades, preferencia de idioma y criterios del docente, examen o proyecto. Usa lo que ya dijo y pregunta solo lo indispensable (máximo 3 preguntas).
- **No inventes tiempo:** si no dijo cuánto tiempo tiene, no supongas uno. Pregúntalo o planifica por prioridad sin recortar contenido.
- **Evidencia:** aplica la prioridad de la sección «Fuentes» de `plantillas/instrucciones.md`; no uses otra. Si dos fuentes se contradicen, dilo e indica cuál usaste.

## 3. Generar

- **Instrucciones:**
  - Adapta `plantillas/instrucciones.md` y conserva sus principios.
  - Incorpora en «Documentos y salidas de estudio» el bloque de la plataforma destino de `plantillas/documentos.md`.
  - Para «Particularidades», elige de 3 a 6 reglas de «Reglas candidatas» del perfil cargado, ajustadas a las fuentes reales; usa también su «Referencia a la vista», su «Taxonomía de errores» (en «Corrección» o «Particularidades») y su sección «Qué evitar». No copies particularidades de otros temas.
  - Completa `{{POLITICA_DE_IDIOMA}}` con `Español neutro.` por defecto, o con la política bilingüe/inmersión cuando el tema sea inglés u otro idioma o el estudio sea bilingüe.
  - Si no hay fuentes cargadas, adapta el primer punto de «Fuentes» (o acláralo en `{{PARTICULARIDADES_DE_FUENTES_O_BORRAR}}`) para indicar que aún no hay materiales cargados y que se apoyará en documentación oficial conocida aclarando versión cuando corresponda.
  - Sin fechas ni duraciones.
  - Respeta el límite de caracteres: **8.000 o menos** para ChatGPT Projects o para uso en ambas plataformas; 10.000 o menos si es solo para NotebookLM. Mide el texto final antes de entregarlo.
- **Índice:** según `plantillas/indice.md`, con el `Rol` de cada fuente (`Principal / Práctica / Referencia`) y su estado de acceso verificado.
- **Roadmap:** siempre, según `plantillas/roadmap.md`. Si hay una lista estructurada de práctica (guía, labs, katas, casos), clasifica cada actividad con 🟢🟡🔴⚫ según los criterios del perfil cargado, su valor y el tiempo disponible, y reparte las no omitidas en días. Los días son una secuencia, sin horas visibles. Los criterios del docente, del examen o del proyecto quedan registrados en «Objetivo».
- **Entrega:** según «Cómo generar y entregar» del adaptador de `plataformas/` elegido.

## 4. Iterar hasta la versión final

El estudiante revisa y pide ajustes, sin un número fijo de vueltas. En cada una:

- Empieza con **Cambios**: qué cambió y por qué, en 2–4 líneas.
- Vuelve a entregar **completo** cada documento afectado; los no afectados no se repiten.
- Mantén lo acordado en vueltas anteriores salvo que se pida cambiarlo.
- En la generación inicial, cuando diga que está listo, entrega **los tres documentos completos** en su versión final limpia, sin notas de iteración. Para una regeneración, aplica la sección siguiente.

## Regenerar más adelante

Pedido típico: «regenera X: motivo + contexto», por ejemplo «llegué hasta el día 4, me quedan 5 días».

- Parte del documento vigente (en las fuentes o instrucciones de la plataforma; si generas desde fuera de la plataforma destino, pide al estudiante que adjunte o pegue las versiones vigentes), aplica el motivo y conserva lo que sigue valiendo.
- **Conserva el progreso:** lo que el estudiante dice que ya hizo no se vuelve a planificar. Rehaz solo lo que falta y numera desde el día siguiente.
- Un objetivo nuevo (otro examen, entrega o hito) es un roadmap nuevo, no un parche.
- Si cambiaron las fuentes, regenera `INDICE.md`. Revisa las actividades pendientes, las citas del roadmap y las reglas de «Fuentes» del tutor. Actualiza lo afectado, incluso si se agregó el primer material o se retiró el último.
- Entrega completos solo los documentos afectados. Antes de retirar una versión, comprueba que tienes su reemplazo completo y legible. Conserva los demás documentos. Indica los pasos del adaptador elegido.

## Checklist antes de entregar

- [ ] Inventario mostrado (o estado `Sin fuentes cargadas` declarado); nada descrito solo por su nombre.
- [ ] Cada fuente, sección o actividad citada existe en las fuentes verificadas.
- [ ] Sin `{{placeholders}}`, sin notas de plantilla y sin fechas pasadas presentadas como próximas.
- [ ] `INSTRUCCIONES.md` adaptado al tema, sin fechas ni duraciones y medido según el límite del destino definido en «Generar».
- [ ] Salidas compatibles con la plataforma. Si entregas `INDICE.md` y `ROADMAP.md`, cada uno se puede guardar por separado.
- [ ] Política de idioma definida explícitamente si el tema es inglés o bilingüe.
- [ ] `ROADMAP.md` sin horas visibles, con días como secuencia y actividades clasificadas con 🟢🟡🔴⚫ cuando corresponda.
- [ ] Ningún archivo extra fuera de los tres documentos.
