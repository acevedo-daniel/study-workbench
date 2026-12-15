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
2. Comprueba que puedes acceder a cada fuente cargada y leer su contenido. No hace falta leer un libro entero: basta con verificar que es legible y reconocer su estructura (unidades, capítulos, secciones, ejercicios). Las fuentes largas se consultan por partes durante el estudio.
3. **Muestra ese inventario antes de generar:** ✅ legible / ⚠️ legible en parte (qué falla) / ❌ no legible (motivo, p. ej., escaneo sin texto). Nunca describas una fuente solo por su nombre ni digas que leíste algo que no abriste.
4. **Sin fuentes cargadas** (p. ej., aprendizaje autodirigido de un framework o de inglés): no te detengas ni inventes archivos. Informa `Sin fuentes cargadas`, regístralo así en `INDICE.md` y sugiere de 2 a 4 fuentes oficiales o de alta calidad que el estudiante puede agregar después. En **NotebookLM**, avisa que conviene cargar esas fuentes iniciales antes de empezar a estudiar (o usar ChatGPT Projects para estudiar sin fuentes).
5. Pregunta antes de seguir si el programa, la documentación o las guías principales no son legibles, o si ya existen `INDICE.md` o `ROADMAP.md` y no se pidió regenerarlos.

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
- Cuando diga que está listo, entrega **los tres documentos completos** en su versión final limpia, sin notas de iteración.

## Regenerar más adelante

Pedido típico: «regenera X: motivo + contexto», por ejemplo «llegué hasta el día 4, me quedan 5 días».

- Parte del documento vigente (en las fuentes o instrucciones de la plataforma; si generas desde fuera de la plataforma destino, pide al estudiante que adjunte o pegue las versiones vigentes), aplica el motivo y conserva lo que sigue valiendo.
- **Conserva el progreso:** lo que el estudiante dice que ya hizo no se vuelve a planificar. Rehaz solo lo que falta y numera desde el día siguiente.
- Un objetivo nuevo (otro examen, entrega o hito) es un roadmap nuevo, no un parche.
- Si cambiaron las fuentes, regenera también `INDICE.md`.
- Indica cómo reemplazar los documentos según «Cómo regenerar» del adaptador de plataforma.

## Checklist antes de entregar

- [ ] Inventario mostrado (o estado `Sin fuentes cargadas` declarado); nada descrito solo por su nombre.
- [ ] Cada fuente, sección o actividad citada existe en las fuentes verificadas.
- [ ] Sin `{{placeholders}}`, sin notas de plantilla y sin fechas pasadas presentadas como próximas.
- [ ] `INSTRUCCIONES.md` sin fechas ni duraciones, adaptado al tema real y dentro del límite de caracteres (`<= 8.000` en ChatGPT/dual; `<= 10.000` solo NotebookLM).
- [ ] Salidas y capacidades compatibles con la plataforma destino (p. ej., sin prometer PDF en NotebookLM).
- [ ] Política de idioma definida explícitamente si el tema es inglés o bilingüe.
- [ ] `ROADMAP.md` sin horas visibles, con días como secuencia y actividades clasificadas con 🟢🟡🔴⚫ cuando corresponda.
- [ ] Ningún archivo extra fuera de los tres documentos.
