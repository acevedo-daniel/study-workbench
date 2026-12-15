# Plataforma — Google NotebookLM

> **Para el generador:** carga este adaptador cuando el destino sea Google NotebookLM. Define cómo entregar los tres documentos y qué restricciones deben respetar las instrucciones. Los límites cambian con el tiempo: si algo no coincide con lo que ve el estudiante, confírmalo en la ayuda oficial de Google.

## Límites y restricciones reales

- **Configure chat → Custom:** máximo 10.000 caracteres. Mantén las instrucciones en 8.000 o menos para que también sirvan en ChatGPT Projects.
- **Fuentes por notebook:** 50 (gratis), 100 (Google AI Plus), 300 (Google AI Pro) y entre 500 y 600 (Ultra).
- **Tamaño por fuente:** hasta 500.000 palabras o 200 MB.
- **Formatos:** PDF, Google Docs y Slides, Markdown y TXT, texto pegado, URLs web, enlaces de YouTube y audio.
- **Exportación:** el chat no compila ni descarga PDF; las salidas se guardan como notas o se exportan a Google Docs.
- **Repositorios:** no se conecta directamente a GitHub; los archivos del workbench se agregan como fuentes Markdown o texto pegado.
- **Dependencia de fuentes:** NotebookLM requiere al menos una fuente para abrir el chat y fundamenta sus respuestas casi siempre en ellas; no sirve bien para estudiar sin material cargado.
- **Edición:** el chat no modifica fuentes; el estudiante las agrega, convierte o borra.

## Cómo generar y entregar

Hay dos flujos válidos:

1. **Directo en NotebookLM:**
   1. Agrega temporalmente como fuentes (Markdown o texto pegado) `GENERAR.md`, los archivos de `plantillas/`, el perfil elegido de `perfiles/` y este adaptador.
   2. Genera los tres documentos en el chat. En la versión final, entrega `INDICE.md` y `ROADMAP.md` en mensajes separados si se guardarán con **Save to note**, o en bloques delimitados para pegarlos como fuentes individuales de texto copiado (`Save to note` guarda toda la respuesta del turno en una sola nota).
   3. Pega `INSTRUCCIONES.md` en **Configure chat → Custom**.
   4. Guarda `INDICE.md` y `ROADMAP.md` por separado con **Save to note** (Guardar en nota) → **Convert to source** (Convertir en fuente), o pégalos como fuentes individuales de texto copiado.
   5. Borra las fuentes temporales del workbench.
2. **Generación cruzada:** genera en ChatGPT o en un agente de código indicando `plataforma: NotebookLM`; después pega `INSTRUCCIONES.md` en **Configure chat → Custom** y sube `INDICE.md` y `ROADMAP.md` como fuentes.

En ambos flujos, la sección «Documentos y salidas de estudio» de las instrucciones usa el bloque «Para el tutor — Google NotebookLM» de `plantillas/documentos.md`: Markdown para notas o Google Docs, nunca un PDF prometido desde el chat.

## Cómo configurar y estudiar

- Marca solo las fuentes de la sesión: `INDICE.md`, `ROADMAP.md` y las del módulo activo (usa `Base / teoría` y `Práctica` de `ROADMAP.md` para saber cuáles activar). Desmarca el resto para que las respuestas se apoyen en lo relevante.
- El estudio ocurre en un único chat continuo. Al empezar, di «empecemos día N» o «sesión N»; si el historial anterior estorba, guarda antes en una nota temporal el resumen de 2–3 líneas de pendientes y luego limpia el chat.
- Guarda los apuntes, formularios y tablas útiles con **Save to note**; si necesitas un PDF, expórtalos a Google Docs y descárgalos desde ahí.
- Usa **Studio** con consignas enfocadas en la sesión actual y solo las fuentes del tema marcadas: Study Guide, Flashcards, Quiz, Audio/Video Overview o Mind Map.

## Cómo regenerar

- Regenera cuando cambia el objetivo, se agregan o quitan fuentes, o el plan deja de servir: con el flujo directo (agregando otra vez las fuentes temporales del workbench) o con generación cruzada, siguiendo `GENERAR.md`. En generación cruzada, adjunta o pega las versiones vigentes de `INSTRUCCIONES.md`, `INDICE.md` y/o `ROADMAP.md` porque el generador externo no puede leer el notebook.
- Borra las fuentes `INDICE.md` y `ROADMAP.md` anteriores antes de agregar las nuevas para que no convivan dos versiones.
- Si cambian las instrucciones, reemplaza el texto completo en **Configure chat → Custom**.
- Los días ya completados no se vuelven a planificar; la numeración continúa desde el día siguiente.

## Restricciones obligatorias para las instrucciones

- `INSTRUCCIONES.md` final de 8.000 caracteres o menos si también se usa en ChatGPT Projects; nunca más de 10.000.
- Sin fechas, duraciones ni estado de progreso dentro de las instrucciones ni de las fuentes.
- No prometas PDF, descargas ni edición de fuentes desde el chat.
- NotebookLM tiende a responder solo con lo que hay en las fuentes. Si las fuentes tienen huecos, agrega en `{{PARTICULARIDADES_DE_FUENTES_O_BORRAR}}` una regla breve: cuando falte contenido, decirlo, aclarar si se completa con conocimiento externo y sugerir agregar como fuente una URL de documentación oficial o una nota breve. Si todavía no hay fuentes del tema (`Sin fuentes cargadas`), recomienda cargar primero 2–4 fuentes iniciales (URLs oficiales, videos o notas) antes de empezar a estudiar, o usar ChatGPT Projects.
