# Plataforma — ChatGPT Projects

> **Para el generador:** carga este adaptador cuando el destino sea ChatGPT Projects. Define cómo entregar los tres documentos y qué restricciones deben respetar las instrucciones. Los límites cambian con el tiempo: si algo no coincide con lo que ve el estudiante, confírmalo en la ayuda oficial de OpenAI.

## Límites y restricciones reales

- **Instructions del Project:** máximo 8.000 caracteres.
- **Archivos en Sources:** 5 (Free), 25 (Plus) o 40 (Pro, Team y Enterprise), contando `INDICE.md` y `ROADMAP.md`.
- **Carga:** hasta 10 archivos por tanda.
- **Formatos:** PDF, documentos de texto, Markdown, hojas de cálculo, presentaciones e imágenes, entre otros.
- **PDF escaneados:** sin OCR, la extracción de texto puede fallar; detéctalo al revisar cada fuente y regístralo en `INDICE.md`.
- **Edición:** el chat no puede modificar los archivos de Sources; el estudiante los reemplaza a mano.
- **Contexto entre chats:** un chat nuevo puede no recordar los anteriores; lo estable vive en las Instructions y en Sources.

## Cómo generar y entregar

1. La generación ocurre en un chat dentro del Project, con este repositorio conectado o con `GENERAR.md`, `plantillas/`, el perfil elegido de `perfiles/` y este adaptador adjuntos o pegados.
2. Entrega `INSTRUCCIONES.md` como texto completo listo para copiar y pegar en las Instructions del Project.
3. Entrega `INDICE.md` y `ROADMAP.md` como archivos `.md` descargables.
4. En la sección «Documentos y salidas de estudio» de las instrucciones, usa el bloque «Para el tutor — ChatGPT Projects» de `plantillas/documentos.md` (PDF con verificación de fórmulas).
5. Si el material supera el límite de archivos, propón cuáles priorizar según su rol en `INDICE.md` (`Principal` y `Práctica` antes que `Referencia`) o cómo combinarlos.

## Cómo configurar y estudiar

1. Pega `INSTRUCCIONES.md` en las Instructions del Project.
2. Sube `INDICE.md` y `ROADMAP.md` a Sources junto con el material de estudio.
3. Usa un chat nuevo por sesión: «empecemos día N» o «sesión N».
4. Al empezar, cuenta en 2–3 líneas los pendientes y dificultades de la sesión anterior; el tutor puede no recordarlos.
5. Pide apuntes, formularios o tablas cuando los necesites: el tutor los genera en PDF con los presets de `plantillas/documentos.md`.
6. El chat de generación puede borrarse o conservarse aparte; no se usa para estudiar.

## Cómo regenerar

- Regenera cuando cambia el objetivo, se agregan o quitan fuentes, o el plan deja de servir: pídelo en un chat nuevo siguiendo `GENERAR.md`.
- Reemplaza a mano `ROADMAP.md` e `INDICE.md` en Sources: borra la versión anterior antes de subir la nueva para que no convivan dos.
- Si cambian las instrucciones, reemplaza el texto completo de las Instructions; no las edites por partes desde distintas versiones.
- Los días ya completados no se vuelven a planificar; la numeración continúa desde el día siguiente.

## Restricciones obligatorias para las instrucciones

- `INSTRUCCIONES.md` final de 8.000 caracteres o menos; mídelo antes de entregar.
- Sin fechas, duraciones ni estado de progreso: el progreso no puede actualizarse desde el chat.
- No pidas al tutor que edite, guarde o actualice archivos de Sources.
- Las salidas exportables son PDF generados en el chat con los presets de `plantillas/documentos.md`, verificando que las fórmulas se vean bien.
- Incluye solo el bloque «Para el tutor — ChatGPT Projects»; el de NotebookLM no aplica aquí.
