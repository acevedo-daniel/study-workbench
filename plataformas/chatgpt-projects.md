# Plataforma — ChatGPT Projects

> **Para el generador:** carga este adaptador cuando el destino sea ChatGPT Projects. Define cómo entregar los tres documentos y qué restricciones deben respetar las instrucciones. Los límites cambian con el tiempo: si algo no coincide con lo que ve el estudiante, confírmalo en la ayuda oficial de OpenAI.

## Límites y restricciones reales

- **Instructions del Project:** máximo 8.000 caracteres.
- **Archivos en Sources:** [OpenAI](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) permite 5 por proyecto en Free, 25 en Go y Plus y 40 en Edu, Pro, Business y Enterprise.
- **Carga:** hasta 10 archivos por tanda.
- **Formatos:** PDF, documentos de texto, Markdown, hojas de cálculo, presentaciones e imágenes, entre otros.
- **PDF escaneados:** sin OCR, la extracción de texto puede fallar; detéctalo al revisar cada fuente y regístralo en `INDICE.md`.
- **Edición:** el chat no puede modificar los archivos de Sources; el estudiante los reemplaza a mano.
- **Contexto entre chats:** un chat nuevo puede no recordar los anteriores; lo estable vive en las Instructions y en Sources.

## Cómo generar y entregar

Antes de subir archivos, reserva dos espacios para `INDICE.md` y `ROADMAP.md`. En Free quedan tres para materiales. Si faltan espacios, combina archivos o prioriza los de rol Principal y Práctica según [plantillas/indice.md](../plantillas/indice.md). Puedes pegar el texto de preparación en el chat.

1. Genera en un chat del Project con este repositorio conectado o con `GENERAR.md`, las plantillas, el perfil y este adaptador adjuntos o pegados. Trátalos como instrucciones de preparación, fuera del inventario del tema.
2. En la entrega inicial, incluye los tres documentos. Al regenerar, aplica los pasos siguientes solo a los documentos afectados. Entrega `INSTRUCCIONES.md` como texto completo para pegar en las Instructions del Project.
3. Entrega `INDICE.md` y `ROADMAP.md` como archivos `.md` descargables.
4. En la sección «Documentos y salidas de estudio» de las instrucciones, usa el bloque «Para el tutor — ChatGPT Projects» de `plantillas/documentos.md` (PDF con verificación de fórmulas).

## Cómo configurar y estudiar

1. Pega `INSTRUCCIONES.md` en las Instructions del Project.
2. Sube `INDICE.md` y `ROADMAP.md` a Sources junto con el material de estudio.
3. Usa un chat nuevo por sesión: «empecemos día N» o «sesión N».
4. Al empezar, cuenta en 2–3 líneas los pendientes y dificultades de la sesión anterior; el tutor puede no recordarlos.
5. Pide apuntes, formularios o tablas cuando los necesites: el tutor los genera en PDF con los presets de `plantillas/documentos.md`.
6. El chat de generación puede borrarse o conservarse aparte; no se usa para estudiar.

## Cómo regenerar

- Regenera cuando cambia el objetivo, se agregan o quitan fuentes, o el plan deja de servir: pídelo en un chat nuevo siguiendo `GENERAR.md`.
- Para cada archivo regenerado, abre la descarga y comprueba que esté completa antes de sustituir la versión anterior en Sources. Si solo cambia `ROADMAP.md`, conserva `INDICE.md`.
- Si cambian las instrucciones, reemplaza el texto completo de las Instructions; no las edites por partes desde distintas versiones.

## Restricciones obligatorias para las instrucciones

- Mide el texto final según el límite de [GENERAR.md](../GENERAR.md).
- Sin fechas, duraciones ni estado de progreso: el progreso no puede actualizarse desde el chat.
- No pidas al tutor que edite, guarde o actualice archivos de Sources.
- Las salidas exportables son PDF generados en el chat con los presets de `plantillas/documentos.md`, verificando que las fórmulas se vean bien.
- Incluye solo el bloque «Para el tutor — ChatGPT Projects»; el de NotebookLM no aplica aquí.
