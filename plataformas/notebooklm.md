# Plataforma — Google NotebookLM

> **Para el generador:** carga este adaptador cuando el destino sea Google NotebookLM. Define cómo entregar los tres documentos y qué restricciones deben respetar las instrucciones. Los límites cambian con el tiempo: si algo no coincide con lo que ve el estudiante, confírmalo en la ayuda oficial de Google.

## Límites y restricciones reales

- **Configure chat → Custom:** admite hasta 10.000 caracteres para uso exclusivo en NotebookLM. Para compartir las instrucciones entre plataformas, aplica el límite portátil de [GENERAR.md](../GENERAR.md).
- **Fuentes por notebook:** la [ayuda de Google](https://support.google.com/gemininotebook/answer/16213268?hl=en) usa el nombre Gemini Notebook. Sin contar notas, los límites son 50 (gratis), 100 (Plus), 300 (Pro), 500 (Ultra de 20 TB) y 600 (Ultra de 30 TB). Las notas tienen un cupo aparte de 500 por notebook o 600 en Ultra.
- **Tamaño por fuente:** hasta 500.000 palabras o 200 MB.
- **Formatos:** PDF, Google Docs y Slides, Markdown y TXT, texto pegado, URLs web, enlaces de YouTube y audio.
- **Exportación:** el chat no compila ni descarga PDF; las salidas se guardan como notas o se exportan a Google Docs.
- **Repositorios:** no se conecta directamente a GitHub; los archivos del workbench se agregan como fuentes Markdown o texto pegado.
- **Dependencia de fuentes:** NotebookLM requiere al menos una fuente para abrir el chat y fundamenta sus respuestas casi siempre en ellas; no sirve bien para estudiar sin material cargado.
- **Edición:** el chat no modifica fuentes; el estudiante las agrega, convierte o borra.

## Cómo generar y entregar

En la entrega inicial, incluye los tres documentos. Al regenerar, aplica el flujo elegido solo a los documentos afectados.

1. **Directo en NotebookLM:**
   1. Agrega temporalmente como fuentes `GENERAR.md`, las plantillas, el perfil y este adaptador (Markdown o texto pegado). Úsalos solo para preparar el espacio y déjalos fuera del inventario del tema.
   2. Si vas a usar **Save to note**, pide una respuesta por documento. Cada nota guarda la respuesta completa. Para copiar el texto, pide un bloque delimitado por documento.
   3. Pega `INSTRUCCIONES.md` en **Configure chat → Custom**.
   4. Guarda `INDICE.md` y `ROADMAP.md` por separado con **Save to note** o pega cada uno como texto copiado. Comprueba que ambos aparezcan en Fuentes. Convierte solo las [notas antiguas que sigan en Studio](https://support.google.com/gemininotebook/answer/16262519?hl=en).
   5. Borra las fuentes temporales del workbench.
2. **Generación cruzada:** en ChatGPT o en un agente de código, indica `plataforma: NotebookLM` y comparte los materiales del tema que deba verificar. Si solo conoce sus nombres, debe pedir acceso antes de describirlos. Pega `INSTRUCCIONES.md` en **Configure chat → Custom** y sube `INDICE.md` y `ROADMAP.md` como fuentes separadas.

En ambos flujos, la sección «Documentos y salidas de estudio» de las instrucciones usa el bloque «Para el tutor — Google NotebookLM» de `plantillas/documentos.md`: Markdown para notas o Google Docs, nunca un PDF prometido desde el chat.

## Cómo configurar y estudiar

- Marca solo las fuentes de la sesión: `INDICE.md`, `ROADMAP.md` y las del módulo activo (usa `Base / teoría` y `Práctica` de `ROADMAP.md` para saber cuáles activar). Desmarca el resto para que las respuestas se apoyen en lo relevante.
- El estudio ocurre en un único chat continuo. Al empezar, di «empecemos día N» o «sesión N»; si el historial anterior estorba, guarda antes en una nota temporal el resumen de 2–3 líneas de pendientes y luego limpia el chat.
- Guarda los apuntes, formularios y tablas útiles con **Save to note**; si necesitas un PDF, expórtalos a Google Docs y descárgalos desde ahí.
- Usa **Studio** con consignas enfocadas en la sesión actual y solo las fuentes del tema marcadas: Study Guide, Flashcards, Quiz, Audio/Video Overview o Mind Map.

## Cómo regenerar

- Regenera cuando cambia el objetivo, se agregan o quitan fuentes, o el plan deja de servir: con el flujo directo (agregando otra vez las fuentes temporales del workbench) o con generación cruzada, siguiendo `GENERAR.md`. En generación cruzada, adjunta o pega las versiones vigentes de `INSTRUCCIONES.md`, `INDICE.md` y/o `ROADMAP.md` porque el generador externo no puede leer el notebook.
- Comprueba que cada documento regenerado esté completo y legible antes de sustituir su versión anterior en Fuentes. Si solo cambia `ROADMAP.md`, conserva `INDICE.md`.
- Si cambian las instrucciones, reemplaza el texto completo en **Configure chat → Custom**.

## Restricciones obligatorias para las instrucciones

- Mide el texto final según el destino definido en [GENERAR.md](../GENERAR.md).
- Sin fechas, duraciones ni estado de progreso dentro de las instrucciones ni de las fuentes.
- No prometas PDF, descargas ni edición de fuentes desde el chat.
- NotebookLM tiende a responder solo con lo que hay en las fuentes. Si las fuentes tienen huecos, agrega en `{{PARTICULARIDADES_DE_FUENTES_O_BORRAR}}` una regla breve: cuando falte contenido, decirlo, aclarar si se completa con conocimiento externo y sugerir agregar como fuente una URL de documentación oficial o una nota breve. Si todavía no hay fuentes del tema (`Sin fuentes cargadas`), recomienda cargar primero 2–4 fuentes iniciales (URLs oficiales, videos o notas) antes de empezar a estudiar, o usar ChatGPT Projects.
