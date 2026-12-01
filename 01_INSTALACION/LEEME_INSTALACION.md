# Guía de Instalación — Viralpublications-carousel-universalStudio

Este proyecto funciona **100 % en local**, no depende de Node.js, FFmpeg, Docker ni API keys de pago (tampoco requiere archivo `.env`).

---

## Requisitos base en tu PC (Windows)

| Programa | Requisito mínimo | Para qué se usa |
|---|---|---|
| **Python** | 3.10 o superior (recomendado 3.12) | Ejecutar el motor local de composición y cuadrículas (`render.py`) |
| **Librería `pillow`** | Última versión estable (`pip install pillow`) | Medición de ventanas, cuadrículas instantáneas `--grid` y hojas de revisión `--qa-sheet` |
| **Google Chrome o Microsoft Edge** | Cualquiera de los dos instalado en Windows | Renderizar HTML + CSS + SVG + tipografías locales a PNG `1080×1350` en modo headless |

---

## Opción 1 (Recomendada) — Instalación automática con IA

Abre tu agente de IA favorito (Antigravity, Cursor, Claude Code, Codex o Windsurf) dentro de la carpeta raíz de este proyecto, copia exactamente el texto de [PROMPT_INSTALADOR_IA.txt](./PROMPT_INSTALADOR_IA.txt) (o el bloque siguiente) y pégalo en el chat:

```text
Actúa como Ingeniero de Configuración e Instalación para este proyecto (`Viralpublications-carousel-universalStudio`).
Tu objetivo es dejar este repositorio listo para funcionar en mi computadora actual sin modificar la lógica de `render.py` ni romper el flujo de los 4 agentes.

Ejecuta estos pasos en orden y confirma cada resultado con evidencia real:

1. **Detecta la ruta actual del workspace** donde estás ejecutando esta orden. Si encuentras algún archivo de configuración o documentación que conserve el marcador `TU_NOMBRE_DE_USUARIO` o la ruta de ejemplo `C:\Users\TU_NOMBRE_DE_USUARIO\Desktop\carrusel_publicationViral_universal`, pregúntame si deseo actualizarlo a mi ruta real actual (no modifiques `prompts/` salvo que yo te pida personalizar mi marca).

2. **Verifica requisitos del sistema (sin instalar nada innecesario):**
   - Comprueba si existe **Python 3.10 o superior** (`python --version` o `py --version`). Si falta, sugiere o instala con `winget install Python.Python.3.12`.
   - Comprueba si está instalado **Google Chrome** o **Microsoft Edge** (necesario para el renderizado headless de `render.py`). Si no encuentra ninguno, avísame e indica cómo instalar Chrome (`winget install Google.Chrome`).
   - Nota: este proyecto **NO requiere Node.js, FFmpeg, archivo `.env` ni API keys externas**.

3. **Configura el entorno Python e instala dependencias:**
   - Crea un entorno virtual `.venv` en la raíz del proyecto (o usa el Python del sistema si lo prefiero, preguntándome primero) e instala `pillow`:
     `python -m venv .venv`
     `.\.venv\Scripts\python.exe -m pip install --upgrade pip pillow`

4. **Prepara las carpetas y personalización opcional (pregúntame antes de modificar marca o descargar fuentes):**
   - Verifica que existan `imagenes_iniciales/`, `imagenes_salientes/`, `imagenes_salientes/_recetas/` y `assets/Cormorant_Garamond/`.
   - Si `imagenes_iniciales/ideas.yaml` no existe todavía, pregúntame si quiero copiar `imagenes_iniciales/ideas.example.yaml` como `imagenes_iniciales/ideas.yaml` para hacer la primera prueba.
   - Pregúntame: *"¿Quieres usar este estudio con otro nicho o marca ahora mismo (por ejemplo Noticias, Gaming o Poemas como indica `PERSONALIZACION.md`), o lo dejamos en modo plantilla neutra por ahora?"*

5. **Ejecuta la verificación técnica final:**
   - Corre `python .claude/skills/instagram-editor/scripts/render.py --check` y `--help` (o usando `.\.venv\Scripts\python.exe`) y verifica que ambos respondan con código de salida 0 sin errores de importación.
   - Confírmame por escrito: versión de Python, estado de Pillow, navegador detectado (Chrome/Edge), fuentes detectadas y el siguiente paso para crear mi primer carrusel.
```

---

## Opción 2 — Instalación manual paso a paso (PowerShell)

Abre PowerShell en la carpeta raíz del proyecto y ejecuta estos comandos en orden:

### 1. Verificar Python y navegador
```powershell
python --version
# Si no tienes Python instalado:
# winget install Python.Python.3.12

# Verifica Chrome o Edge (al menos uno debe existir):
Test-Path "C:\Program Files\Google\Chrome\Application\chrome.exe"
Test-Path "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
```

### 2. Crear entorno virtual e instalar `pillow`
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip pillow
```

### 3. Preparar plantilla inicial de guion (opcional)
```powershell
Copy-Item imagenes_iniciales\ideas.example.yaml imagenes_iniciales\ideas.yaml
```

### 4. Verificar que el motor arranca correctamente
```powershell
.\.venv\Scripts\python.exe .claude\skills\instagram-editor\scripts\render.py --check
.\.venv\Scripts\python.exe .claude\skills\instagram-editor\scripts\render.py --help
```

Si ves `CHECK OK: Motor listo para renderizar.`, la instalación quedó **100 % lista**.

---

## Siguiente paso
1. Lee [../PERSONALIZACION.md](../PERSONALIZACION.md) para adaptar la marca, el diseño visual, las tipografías y los prompts a tu nicho con ayuda de IA.
2. Si necesitas arrancar una publicación desde cero, sigue el flujo diario en [../00_LEEME_PRIMERO.md](../00_LEEME_PRIMERO.md).
