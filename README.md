# Study Workbench

Método reutilizable para configurar **ChatGPT Projects de estudio**: una base pedagógica común que se adapta a cada materia. El objetivo es que el tutor funcione como un buen profesor particular, no como un cronograma.

## Las piezas

| Dónde | Qué hay | Quién lo toca |
| --- | --- | --- |
| **Este repositorio** | Plantillas y procedimiento de generación, sin nada específico de una materia | Se mejora acá, con agentes |
| **Sources del Project** | Material de la materia + `INDICE.md` + `ROADMAP.md` generados | Lo subís vos |
| **Instructions del Project** | `INSTRUCCIONES.md` generado, pegado en la configuración | Lo pegás vos |

```text
study-workbench/
├── README.md               # Este archivo: cómo usar el sistema
├── AGENTS.md               # Reglas para agentes que mantienen el repositorio
├── GENERAR.md              # Procedimiento que sigue ChatGPT para generar y regenerar
└── plantillas/
    ├── instrucciones.md    # → Instructions del Project (tutor común + particularidades)
    ├── documentos.md       # Presets de PDF, se incorporan a las instrucciones
    ├── indice.md           # → INDICE.md en Sources
    └── roadmap.md          # → ROADMAP.md en Sources
```

## 1. Preparar la materia

Subí a Sources del Project el material que vas a usar, con nombres que digan qué es. Por ejemplo:

```text
programa-2026.pdf
u1-teoria-limites.pdf
u1-guia-practica.pdf
parcial-2025-1c-modelo.pdf
parcial-2025-1c-resuelto.pdf
```

Límite de archivos por Project: 25 en Plus y 40 en Pro, incluyendo `INDICE.md` y `ROADMAP.md`. Las fotos sueltas cuentan una por una: conviene juntarlas en un PDF por tema. Los PDFs escaneados sin texto reconocible pueden no leerse; el inventario del paso 2 lo va a marcar.

## 2. Generar

En un chat nuevo del Project, con este repositorio conectado:

> Seguí `GENERAR.md` del study-workbench y generá los documentos básicos de [materia]. Objetivo: [entender / cursar / parcial el …]. Tiempo: [lo que tengas]. Me cuesta [tema]. [Cualquier otro contexto.]

Primero muestra a qué archivos pudo acceder y cuáles no son legibles. Después entrega `INSTRUCCIONES.md` como texto para pegar, y `INDICE.md` y `ROADMAP.md` como archivos descargables. Contale también lo que dijo el docente (qué toman, cómo evalúan): queda registrado en el roadmap.

## 3. Revisar y ajustar

Pedí cambios las veces que haga falta. Cada vuelta dice qué cambió y reentrega completos los documentos afectados. Cuando esté bien, pedí la versión final.

## 4. Configurar

- Pegá `INSTRUCCIONES.md` en las Instructions del Project.
- Subí `INDICE.md` y `ROADMAP.md` a Sources.
- El chat de generación podés borrarlo o dejarlo; no se usa para estudiar.

## 5. Estudiar

Un chat por día: «Empecemos día 1». Al día siguiente, otro chat: «Día 2». Si quedó algo pendiente, contáselo al empezar. No hacen falta comandos; por ejemplo:

- «Explicame derivabilidad desde cero y después practicamos».
- «Guía 2, ejercicio 12.f, guiado».
- «Corregí esto y marcame el primer error».
- «Hoy no llego a todo, comprimí el día».
- «Tomame un simulacro sin ayuda».
- «Haceme un formulario en PDF de la unidad 2».

## Regenerar

Sources no se edita desde el chat: los cambios se hacen regenerando. En un chat nuevo:

> Regenerá el roadmap: llegué hasta el día 4, me quedan [tiempo].

Si hay otro parcial, borrá el roadmap anterior de Sources y generá uno nuevo. Si agregás o quitás material, regenerá también el índice.

## Mejorar el método

- **Mejora para todas las materias:** se cambia en `plantillas/` o en `GENERAR.md`. Aplica a las materias nuevas y a las que regeneres.
- **Algo propio de una materia:** queda en las instrucciones de esa materia, no en las plantillas.
- **Formato de los PDF:** se ajusta en `plantillas/documentos.md`, sin tocar la pedagogía.

No guardes en este repositorio material de cátedra, datos personales ni credenciales.
