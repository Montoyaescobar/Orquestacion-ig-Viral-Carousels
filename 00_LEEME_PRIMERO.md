# Viralpublications-carousel-universalStudio — Manual de Arranque (Empieza Aquí)

Bienvenido a **Viralpublications-carousel-universalStudio**: una orquestación de **4 agentes especializados** + un **motor local ultrarrápido de renderizado (`4:5`, `1080×1350`)** diseñada para producir posts únicos y carruseles de Instagram con calidad editorial desde cualquier herramienta de IA (Antigravity, Cursor, Claude Code, Codex, Windsurf o chats web).

---

## 1. Antes de empezar (Instalación en 2 minutos)

1. Entra en [01_INSTALACION/LEEME_INSTALACION.md](./01_INSTALACION/LEEME_INSTALACION.md).
2. Si usas un agente de IA en tu editor, simplemente copia el texto de [01_INSTALACION/PROMPT_INSTALADOR_IA.txt](./01_INSTALACION/PROMPT_INSTALADOR_IA.txt) y pégaselo para que verifique Python, instale `pillow`, compruebe Chrome/Edge y valide el motor automáticamente.

---

## 2. Mapa rápido de carpetas

| Ruta | Qué contiene |
|---|---|
| `prompts/` | Los 4 prompts maestros en orden (`01` a `04`) + copia universal de la skill del editor (`05`) para usar en cualquier IA |
| `.claude/skills/instagram-editor/` | Skill oficial (`SKILL.md`) y motor Python local (`scripts/render.py`) |
| `01_INSTALACION/` | Guía de requisitos y prompt instalador automático (`PROMPT_INSTALADOR_IA.txt`) |
| `PERSONALIZACION.md` | Guía no técnica asistida por IA para adaptar marca, estética, fuentes, frases y nicho (Noticias, Gaming, Poemas, etc.) |
| `assets/` | Tipografías locales (incluye `Cormorant_Garamond/` OFL de ejemplo) y lugar para tu `logo.png` opcional |
| `imagenes_iniciales/` | Imágenes base (`01.jpg`, `02.jpg`...) + guion `ideas.yaml` (incluye `ideas.example.yaml`) |
| `imagenes_salientes/` | PNGs finales `1080×1350` listos para subir y subcarpeta `_recetas/` con los JSON por lámina |

Cada carpeta de recursos incluye su propio archivo `LEEME.txt` explicando formatos exactos, qué es de ejemplo y qué agente actualizar si cambias algo.

---

## 3. Personaliza tu marca antes del primer post

Los archivos de `prompts/` vienen neutralizados con marcadores como `[TU_MARCA]` y `@[TU_USUARIO]` para que nunca filtres datos ajenos y puedas adaptarlos rápido:

- **Vía rápida asistida por IA:** abre [PERSONALIZACION.md](./PERSONALIZACION.md), elige tu perfil o los bloques que quieras cambiar (Identidad, Diseño visual, Tipografía, Estructura, Frases o Caption) y pega la orden en tu agente.
- **Logo opcional:** si quieres usar imagen de logo, colócala como `assets/logo.png` (PNG transparente). Consulta [assets/LEEME.txt](./assets/LEEME.txt).
- **Fuentes nuevas:** descarga cualquier fuente de Google Fonts y pon su carpeta dentro de `assets/` (ej. `assets/Montserrat/`).

---

## 4. Flujo diario paso a paso (`01 → 04`)

| Paso | Agente / Archivo | Qué entra | Qué sale |
|---|---|---|---|
| **01** | **Estratega de Contenido** (`prompts/01_estratega.md`) | Tu tema, idea, cita o comando (*"Dame 3 ideas sobre..."*) | Ficha estratégica + guion visual y textos exactos lámina por lámina |
| **02** | **Director Creativo Visual** (`prompts/02_director_creativo.md`) | El guion aprobado del Paso 01 | Prompts en inglés listos para tu generador de imágenes + `imagenes_iniciales/ideas.yaml` actualizado |
| *(Externo)* | Tú + tu generador de imágenes (en proporción `4:5`) | Los prompts en inglés del Paso 02 | Imágenes guardadas en `imagenes_iniciales/01.jpg`, `02.jpg`, ... |
| **03** | **Ejecutor / Productor Visual** (`prompts/03_ejecutor.md` + `SKILL.md`) | `ideas.yaml` + `imagenes_iniciales/*.jpg` | Recetas `.json` en `imagenes_salientes/_recetas/` + PNGs finales `1080×1350` en `imagenes_salientes/` (via `--batch` + `--qa-sheet`) |
| **04** | **Manager Social** (`prompts/04_manager_social.md`) | Las imágenes PNG finales de `imagenes_salientes/` | Paquete de publicación: 3 ganchos, caption completo, SEO/Alt Text, primer comentario, audio y Story Booster |

---

## 5. Comandos útiles del motor (`render.py`)

```powershell
# 1. Verificar entorno (Python, Pillow, Chrome/Edge y fuentes) y ayuda
python .claude/skills/instagram-editor/scripts/render.py --check
python .claude/skills/instagram-editor/scripts/render.py --help

# 2. Cuadrícula rápida de coordenadas (Pillow, < 0.2 s)
python .claude/skills/instagram-editor/scripts/render.py --grid imagenes_iniciales/01.jpg 4:5 imagenes_salientes/_grid_01.jpg

# 3. Renderizado paralelo en lote + hoja única de revisión visual
python .claude/skills/instagram-editor/scripts/render.py --batch imagenes_salientes/_recetas/ejemplo_*.json --qa-sheet imagenes_salientes/_qa_sheet.jpg
```
