# Viralpublications-carousel-universalStudio

> **Orquestación agéntica con prompts, ganchos y motor local 4:5 para crear carruseles y posts virales de Instagram (noticias, gaming, poemas o citas).** No tienes que modificar código: solo adapta tu marca, tus fuentes y tu logo. Incluye toda la estructura base lista para usar en **Antigravity, Cursor, Claude Code, Codex, Windsurf o chats web**.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Formato](https://img.shields.io/badge/Instagram-4%3A5%20(1080x1350)-E4405F?logo=instagram&logoColor=white)
![Render](https://img.shields.io/badge/Motor-100%25%20Local%20(Sin%20API%20Keys)-2EA44F)
![Multi--Nicho](https://img.shields.io/badge/Estilos-Tinta%20%7C%20Glass%20%7C%20Noticia-6E40C9)

---

## ¿Qué incluye este repositorio?

- **Flujo completo de 4 agentes especializados (`prompts/`):** desde la idea y los ganchos virales hasta los prompts de imagen, el montaje tipográfico y el caption final con SEO y hashtags.
- **Motor local ultrarrápido (`render.py`):** compone HTML + CSS + SVG + tipografías locales vía Chrome/Edge headless con cuadrícula instantánea (`--grid` en Pillow), render paralelo (`--batch`) y hoja única de revisión (`--qa-sheet`).
- **Multi-estilo sin tocar Python:** soporta estética editorial en tinta (`tinta`), tarjetas modernas translúcidas (`glass`), tarjetas periodísticas con barra de color (`noticia`), flechas/círculos SVG (`senalar`), márgenes con o sin espiral y cualquier fuente de Google Fonts en `assets/`.
- **Instalación y personalización asistidas por IA:** incluye un prompt instalador ([`01_INSTALACION/PROMPT_INSTALADOR_IA.txt`](./01_INSTALACION/PROMPT_INSTALADOR_IA.txt)) y una guía no técnica ([`PERSONALIZACION.md`](./PERSONALIZACION.md)) con órdenes listas para copiar y pegar.

---

## Arquitectura del estudio

```text
  [Usuario: tema, cita, noticia o idea]
                   |
                   v
  +-----------------------------------+
  | 01. Estratega de Contenido        |  --> Ficha estratégica + guion lámina por lámina
  +-----------------------------------+
                   |
                   v
  +-----------------------------------+
  | 02. Director Creativo Visual      |  --> Prompts en inglés (4:5) + ideas.yaml
  +-----------------------------------+
                   |
                   v
  [Tu generador de imágenes externo]     --> imagenes_iniciales/01.jpg, 02.jpg...
                   |
                   v
  +-----------------------------------+
  | 03. Ejecutor / Productor Visual   |  --> --grid (Pillow) + recetas .json
  | (render.py + Chrome/Edge)         |  --> --batch paralelo -> PNG 1080x1350 + QA sheet
  +-----------------------------------+
                   |
                   v
  +-----------------------------------+
  | 04. Manager Social & Growth       |  --> 3 ganchos, caption, SEO, Alt Text y audio
  +-----------------------------------+
```

---

## Agentes y Prompts (`prompts/`)

Puedes usar esta carpeta en **Antigravity, Cursor, Claude Code, Codex, Windsurf o cualquier chat web**:

| Orden | Agente / Rol | Archivo | Qué entrega |
|---|---|---|---|
| **01** | **Estratega de Contenido** | [`prompts/01_estratega.md`](./prompts/01_estratega.md) | Ficha editorial, guion visual/texto por lámina y verificación de límites |
| **02** | **Director Creativo Visual** | [`prompts/02_director_creativo.md`](./prompts/02_director_creativo.md) | Prompts en inglés en proporción `4:5` + `imagenes_iniciales/ideas.yaml` |
| **03** | **Productor Visual (Ejecutor)** | [`prompts/03_ejecutor.md`](./prompts/03_ejecutor.md) | Ejecución rápida: cuadrícula selectiva, recetas `.json`, `--batch` y `--qa-sheet` |
| **04** | **Manager Social y Growth** | [`prompts/04_manager_social.md`](./prompts/04_manager_social.md) | Diagnóstico viral, 3 primeras líneas gancho, caption, SEO, primer comentario y audio |
| **05** | **Skill técnica del Editor** | [`prompts/05_skill_editor_instagram.md`](./prompts/05_skill_editor_instagram.md) | Copia universal de [`.claude/skills/instagram-editor/SKILL.md`](./.claude/skills/instagram-editor/SKILL.md) |

---

## Estructura de carpetas

```text
Viralpublications-carousel-universalStudio/
├── 00_LEEME_PRIMERO.md              # Manual completo de arranque y flujo diario
├── PERSONALIZACION.md               # Guía no técnica asistida por IA (Noticias, Gaming, Poemas...)
├── README.md                        # Portada del proyecto
├── .gitignore                       # Ignora salidas, cachés, entornos y activos privados
├── 01_INSTALACION/
│   ├── LEEME_INSTALACION.md         # Requisitos + instalación con IA y manual
│   └── PROMPT_INSTALADOR_IA.txt     # Prompt listo para copiar y pegar en tu agente
├── prompts/
│   ├── 01_estratega.md
│   ├── 02_director_creativo.md
│   ├── 03_ejecutor.md
│   ├── 04_manager_social.md
│   └── 05_skill_editor_instagram.md
├── .claude/skills/instagram-editor/
│   ├── SKILL.md
│   └── scripts/render.py            # Motor local HTML+CSS+SVG+Chrome/Edge headless + Pillow
├── assets/
│   ├── LEEME.txt
│   └── Cormorant_Garamond/          # Fuente open-source de ejemplo (licencia OFL)
├── imagenes_iniciales/
│   ├── LEEME.txt
│   └── ideas.example.yaml           # Plantilla YAML limpia de ejemplo
└── imagenes_salientes/
    ├── LEEME.txt
    └── _recetas/
        └── LEEME.txt
```

---

## Instalación rápida

> **Requisitos mínimos (Windows):** Python `3.10+`, la librería `pillow` y Google Chrome o Microsoft Edge. **No requiere Node.js, FFmpeg, Docker ni archivo `.env` con API keys.**

### Opción A — Automática con IA *(Recomendada)*
1. Abre este proyecto en tu editor o agente de IA (**Antigravity, Cursor, Claude Code, Codex o Windsurf**).
2. Copia el contenido completo de [`01_INSTALACION/PROMPT_INSTALADOR_IA.txt`](./01_INSTALACION/PROMPT_INSTALADOR_IA.txt) y pégalo en el chat.
3. El agente verificará tu versión de Python, instalará `pillow` en `.venv`, comprobará Chrome/Edge y ejecutará `render.py --check`.

### Opción B — Manual (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip pillow
Copy-Item imagenes_iniciales\ideas.example.yaml imagenes_iniciales\ideas.yaml
.\.venv\Scripts\python.exe .claude\skills\instagram-editor\scripts\render.py --check
```

Consulta todos los detalles en [`01_INSTALACION/LEEME_INSTALACION.md`](./01_INSTALACION/LEEME_INSTALACION.md).

---

## Personalización y guías de recursos (`LEEME.txt`)

No necesitas editar código para adaptar este estudio a **Noticias / Actualidad**, **Gaming / Tech**, **Poemas / Amor** o cualquier otro nicho. Usa **[`PERSONALIZACION.md`](./PERSONALIZACION.md)** para copiar y pegar órdenes directas a tu IA, y revisa cada carpeta de recursos:

| Recurso | Qué colocas ahí | Guía exacta |
|---|---|---|
| **Tipografías y logo propio** | Fuentes de Google Fonts y tu `assets/logo.png` | [`assets/LEEME.txt`](./assets/LEEME.txt) |
| **Imágenes base y guion YAML** | Imágenes `4:5` (`01.jpg`, `02.jpg`...) y `ideas.yaml` | [`imagenes_iniciales/LEEME.txt`](./imagenes_iniciales/LEEME.txt) |
| **PNGs finales y revisión** | Salidas `1080×1350` y `_qa_sheet.jpg` | [`imagenes_salientes/LEEME.txt`](./imagenes_salientes/LEEME.txt) |
| **Recetas de diseño** | Archivos `.json` por lámina (`tinta`, `glass`, `noticia`) | [`imagenes_salientes/_recetas/LEEME.txt`](./imagenes_salientes/_recetas/LEEME.txt) |

---

## Flujo diario de producción (`01 → 04`)

1. **Empieza por [`00_LEEME_PRIMERO.md`](./00_LEEME_PRIMERO.md)** si es tu primera vez en el proyecto.
2. **Paso 01 — Estratega (`prompts/01_estratega.md`):** pide ideas sobre un tema y obtén el guion lámina por lámina.
3. **Paso 02 — Director Creativo (`prompts/02_director_creativo.md`):** convierte el guion en prompts en inglés `4:5` y actualiza `imagenes_iniciales/ideas.yaml`.
4. **Generación de imágenes base:** genera tus imágenes `4:5` en tu herramienta favorita y guárdalas en `imagenes_iniciales/` (`01.jpg`, `02.jpg`...).
5. **Paso 03 — Ejecutor (`prompts/03_ejecutor.md`):** mide zonas libres (`--grid`), crea las recetas `.json` y renderiza todas las láminas en segundos (`--batch` + `--qa-sheet`).
6. **Paso 04 — Manager Social (`prompts/04_manager_social.md`):** entrega los PNG finales y recibe 3 opciones de gancho, caption respirado, SEO, Alt Text, primer comentario y vibra musical.

---

## Licencias y privacidad

- **Tipografía incluida:** `assets/Cormorant_Garamond/` se distribuye bajo licencia **SIL Open Font License 1.1** ([ver `OFL.txt`](./assets/Cormorant_Garamond/OFL.txt)).
- **Privacidad en GitHub:** [`.gitignore`](./.gitignore) bloquea por defecto `assets/logo.png`, imágenes de entrada/salida, `imagenes_iniciales/ideas.yaml`, recetas generadas y entornos virtuales para evitar subir activos privados de tu marca. Revisa siempre `git status` antes de hacer `git push`.
