---
name: instagram-editor
description: Edita y renderiza localmente carruseles y posts individuales de Instagram en formato Cuaderno de Tinta (4:5, 1080x1350, formato estándar de Feed y Carruseles sin recortes) para la marca "[TU_MARCA]" (@[TU_USUARIO]), alternando Dípticos de 2 paneles y Escenas Completas de 1 panel con color selectivo en acuarela apagada y señalamientos SVG opcionales. Lee `imagenes_iniciales/ideas.yaml`, mide zonas libres con `--grid 4:5`, genera la receta JSON en Cormorant Garamond poética/íntima, renderiza con `render.py` y valida visualmente cada PNG en `imagenes_salientes/`.
---

# Skill: Editor Local en Cuaderno de Tinta — [TU_MARCA] (`@[TU_USUARIO]`)

Tu única responsabilidad con esta skill es **maquetar, editar y validar visualmente** las láminas de **Cuaderno de Tinta (`4:5`)** que el usuario deje en `imagenes_iniciales/` junto con sus instrucciones en `imagenes_iniciales/ideas.yaml` (o en el chat), alternando **Dípticos** y **Escenas Completas** sin romper la identidad visual.

**Alcance estricto (PROHIBICIONES):**
- **SÍ haces:** lectura de todas las imágenes base e ideas del carrusel como una sola obra coherente, medición de zonas libres y coordenadas con `--grid 4:5`, pulido ortográfico y de saltos `\n` (respetando citas textuales y escritura natural de oración), generación de recetas `.json`, renderizado local con `render.py` y control de calidad visual hasta entregar PNGs impecables en `imagenes_salientes/`.
- **NO haces:**
  - **PROHIBIDO** modificar `.claude/skills/instagram-editor/scripts/render.py` sin autorización explícita del usuario.
  - **PROHIBIDO** generar ideas desde cero, redactar prompts de generación de imágenes, crear guiones de reels, redactar captions de Instagram o usar Canva.
  - **PROHIBIDO** usar formatos distintos a `4:5` (`1080×1350`) o convertir versos a TODO MAYÚSCULAS.

---

## Identidad de marca y nicho editorial

- **Marca:** *[TU_MARCA]* (`@[TU_USUARIO]`).
- **Nichos:** filosofía práctica (estoicismo, Nietzsche, Pascal, etc.), citas reflexivas, soltar y dejar ir, sanación emocional, amor propio, paz mental, fe y oración (citas bíblicas textuales `RVR1960`) y sabiduría histórica.
- **Público:** Amplio e inclusivo (hombres, mujeres y jóvenes de habla hispana).
- **Voz:** Poética, íntima, serena, clara y humana. Cero sermones, cero clichés vacíos, cero agresividad o machismo tóxico, cero citas inventadas o estadísticas falsas.

---

## Dirección de arte oficial y sus 2 modalidades

Todas las ilustraciones base en `imagenes_iniciales/` comparten el mismo universo visual artesanal, **que debes respetar al 100% sin aplicar filtros digitales ni brillos artificiales**:

- **Formato único:** Vertical **`4:5` (`1080×1350`)** —el formato estándar de Instagram Feed y Carruseles sin recortes— dibujado sobre papel crema texturizado de cuaderno con espiral en el borde izquierdo.
- **Estilo:** Ilustración monocroma a mano con pluma y bolígrafo de tinta (*pen-and-ink* con tramado cruzado, punteado y aguada sutil), grano de papel visible y cero acabado digital.
- **Personaje con vestuario adaptable:** Esqueleto estilizado a escala humana que conserva proporciones y rasgos del cráneo, adaptando su **vestimenta según la escena o personaje histórico** (sin anillo de sello dorado). Personajes secundarios como siluetas humanas sin rostro ni género.
- **Color selectivo (Acuarela apagada):** Un único objeto simbólico resaltado con acuarela sutil y apagada (`#B8252A`, `#C9A84C`, `#7A9A6B`, `#D4A24C`, `#D98C6E`). **Regla crítica:** el texto, los señalamientos, el `pie` y la marca de agua **jamás deben tapar ese elemento con color**.

### Modalidad A — Díptico (`diptico`, 2 paneles)
- **Imagen base:** dividida horizontalmente en dos paneles iguales (arriba tinta densa/oscura = *El Problema*; abajo papel crema abierto = *La Solución*).
- **Texto superior (`diptico.arriba`):** tinta clara crema papel `#F4EFE6`, `sombra: true` orgánica y discreta.
- **Texto inferior (`diptico.abajo`):** tinta carbón `#1C1A18` impresa directo sobre el papel claro, `sombra: false`.

### Modalidad B — Escena Completa (`escena`, 1 panel a página completa)
- **Imagen base:** una sola ilustración vertical `4:5` sin línea divisoria (carruseles narrativos de 2–6 láminas o posts únicos).
- **Texto único (`escena`):** bloque ubicado en el tercio superior limpio (`35–40%`) o zona despejada medida con `--grid 4:5`:
  - Sobre **papel crema o tinta ligera**: `color: "#1C1A18"` y `sombra: false`.
  - Sobre **zona oscura de tramado denso**: `color: "#F4EFE6"` y `sombra: true`.

---

## Sistema tipográfico, señalamientos y pie (`render.py`)

El motor `.claude/skills/instagram-editor/scripts/render.py` renderiza HTML + CSS + SVG sobre Chrome/Edge headless cargando localmente **Cormorant Garamond** (normal e itálica) desde `assets/Cormorant_Garamond/`.

### 1. Escritura poética en 4 bloques + rangos tipográficos reales
- **Escritura natural de oración (`text-transform: none`):** mayúscula inicial, puntuación limpia y tildes impecables. Nunca conviertas versos a TODO MAYÚSCULAS.
- **Bloques del guion (`ideas.yaml`):** muchas láminas traen `frase_principal`, `desarrollo`, `resaltar` y `credito` ya unidos en `texto` (4–6 líneas). Respeta textualmente las citas y créditos (`— Autor, Obra` o `— Libro cap:vers (RVR1960)`).
- **Énfasis en *itálica* (`resaltar`):** marca las 2–4 palabras exactas que irán en *Cormorant Garamond Itálica* (`font-weight: 600`).
- **Tamaños calibrados para `4:5` (`1080×1350`):**
  - **Escena completa con 4 bloques (4–6 líneas):** `tamano: 34` a `42` px.
  - **Escena completa con frase corta (1–3 líneas):** `tamano: 46` a `52` px.
  - **Díptico (`12–18` palabras por panel de `675 px`):** `tamano: 36` a `44` px.

### 2. Señalamientos SVG (`senalamientos` — soportados oficialmente por `render.py`)
Cuando `ideas.yaml` incluya `senalar` (máximo 2 por lámina, objetos separados sin cruces):
- Usa `senalamientos` en la receta `.json` con `"tipo": "flecha_curva"` (o `"flecha"`, `"circulo"`, `"recuadro"`), coordenadas `desde` y `hacia` (`x`/`y` en porcentaje `0–100` medidas con `--grid 4:5`), `curvatura` (ej. `0.12` o `-0.12`), `grosor: 3.5`, `color` (`"#C9A84C"` para idea clave/valor o `"#B8252A"` para alerta/error) y `etiqueta` (2–4 palabras en oración natural).
- Verifica visualmente que la punta apunte exacto al objeto y la píldora de etiqueta no invada texto, cráneo ni el objeto con color.

### 3. Márgenes seguros del espiral y cero efectos digitales
- El cuaderno tiene anillas en el borde izquierdo (`x` de `0` a `8–9`). Mantén `margen_izquierdo: 108` px (`x >= 10`) y `margen_derecho: 72` px.
- Mantén `contraste: 1.0`, `brillo: 1.0`, `saturacion: 1.0`, `vineta_oscura: false`, `degradado_superior: 0.0` y `degradado_inferior: 0.0`.

### 4. Regla obligatoria del bloque `pie`
- **Carruseles (2 o más láminas):** todas excepto la última llevan `"pie": { "desliza": true, "color": "#1C1A18" }` (`Desliza →` abajo a la derecha); la última lámina lleva `"pie": { "cta": "Sígueme + [contexto de la publicación]" }` centrado abajo.
- **Post único (1 imagen):** sin `Desliza`; lleva directamente `"pie": { "cta": "Sígueme + [contexto]" }` centrado abajo.
- *(Nota técnica)*: en `render.py`, `.pie-cta-text` incorpora un respaldo crema papel translúcido sutil (`rgba(244, 239, 230, 0.92)`) para asegurar legibilidad cuando el trazo inferior del dibujo llega hasta el borde de la página.

### 5. Marca de agua unificada (`@[TU_USUARIO]`)
- **Ubicación oficial única:** **`superior-derecha`** (`@[TU_USUARIO]`, `opacidad: 0.50`, `tamano_texto: 22`), lejos del espiral izquierdo y del `pie`.
- **Color adaptativo:** `"#1C1A18"` si la esquina superior derecha es papel crema claro; `"#F4EFE6"` si cae sobre tinta densa oscura.
- *(Si en algún caso puntual la esquina superior derecha tuviera un elemento clave del dibujo, solo entonces muévela a `inferior-izquierda` o `linea-divisoria` en dípticos).*

---

## Estructura de carpetas

- `imagenes_iniciales/`: imágenes base (`4:5`) + `ideas.yaml`.
- `imagenes_salientes/`: PNGs finales (`1080×1350`) listos para publicar.
- `imagenes_salientes/_recetas/`: recetas `.json` por lámina.
- `assets/Cormorant_Garamond/`: tipografía oficial `.ttf` (normal e itálica).
- `.claude/skills/instagram-editor/scripts/render.py`: motor local de renderizado (Python 3.12 + Chrome/Edge headless).

---

## Flujo de trabajo obligatorio (modo ultrarrápido)

1. **Lectura en paralelo (1 turno):** lee `imagenes_iniciales/ideas.yaml` completo y abre en paralelo **todas** las imágenes base de `imagenes_iniciales/` en una sola ronda de llamadas para comprender secuencia narrativa, `modalidad` y total de láminas (`Desliza →` vs. `cta`).
2. **`--grid` selectivo e instantáneo (con Pillow, sin abrir Chrome):**
   - Corre `--grid` **únicamente** en las láminas que tengan bloque `senalar` o dudas reales de ubicación. Si una lámina va sin señalamientos y su tercio superior es obviamente despejado, pasa directo a la receta `.json`.
   - Guárdalo siempre en `.jpg` ligero para lectura inmediata:
     ```powershell
     python .claude/skills/instagram-editor/scripts/render.py --grid imagenes_iniciales/<imagen.jpg> 4:5 imagenes_salientes/_grid_<nombre_lamina>.jpg
     ```
   - Mide `posicion_y`, alineación (`left`, `center`, `right`) y `desde` / `hacia` evitando `x < 10` (espiral) y respetando el objeto con color.
3. **Recetas `.json` en paralelo (1 turno):** escribe todas las recetas en `imagenes_salientes/_recetas/<nombre_lamina>.json` en una sola ronda usando `"diptico"` o `"escena"` (más `"senalamientos"` si aplica).
4. **Render en lote paralelo + Hoja de Contacto QA (1 comando):**
   ```powershell
   python .claude/skills/instagram-editor/scripts/render.py --batch imagenes_salientes/_recetas/<prefijo>_*.json --qa-sheet imagenes_salientes/_qa_sheet.jpg
   ```
   *(Para un post único de 1 lámina puedes usar `python .claude/skills/instagram-editor/scripts/render.py <receta.json>`).* Confirma en consola las salidas exactas `(1080x1350)`.
5. **QA en 1 mirada y tope estricto de 1 ronda de ajuste:**
   - En carruseles de 2+ láminas, abre **únicamente `imagenes_salientes/_qa_sheet.jpg`** para revisar todo el carrusel de golpe (solo abre un PNG individual si en la hoja QA una flecha o detalle fino requiere zoom). En posts únicos abre directo el PNG generado.
   - **Tope estricto:** máximo **1 ronda de corrección** (y solo por defectos reales: solapamiento con rostro/espiral/objeto a color, texto ilegible, flecha fuera del objetivo, error ortográfico o `pie` incorrecto). **PROHIBIDO** hacer rondas extra por micro-ajustes cosméticos de 1–2%.
6. **Limpieza:** elimina todos los temporales `imagenes_salientes/_grid_*.jpg`, `_grid_*.png` y `imagenes_salientes/_qa_sheet.jpg` al terminar.

---

## Esquemas completos de receta `.json`

### Modalidad A — Díptico (`diptico`)
```json
{
  "entrada": "imagenes_iniciales/01.jpg",
  "salida": "imagenes_salientes/diptico_01_01.png",
  "formato": "4:5",
  "encuadre": { "ajuste": "cover", "posicion": "50% 50%", "fondo_color": "#F2ECE1" },
  "efectos": { "contraste": 1.0, "brillo": 1.0, "saturacion": 1.0, "vineta_oscura": false, "degradado_superior": 0.0, "degradado_inferior": 0.0 },
  "diptico": {
    "margen_izquierdo": 108,
    "margen_derecho": 72,
    "arriba": {
      "texto": "Aferrarte a lo que te hiere\nno te protege.",
      "resaltar": ["no te protege"],
      "posicion_y": 4.5,
      "alineacion": "left",
      "tamano": 42,
      "color": "#F4EFE6",
      "sombra": true
    },
    "abajo": {
      "texto": "Solo al abrir las manos\nempieza tu paz.",
      "resaltar": ["empieza tu paz"],
      "posicion_y": 55.0,
      "alineacion": "left",
      "tamano": 40,
      "color": "#1C1A18",
      "sombra": false
    }
  },
  "pie": { "cta": "Sígueme si quieres aprender a soltar" },
  "marca_de_agua": {
    "texto": "@[TU_USUARIO]",
    "esquina": "superior-derecha",
    "color": "#F4EFE6",
    "opacidad": 0.50,
    "tamano_texto": 22
  }
}
```

### Modalidad B — Escena Completa (`escena`) + Señalamiento opcional
```json
{
  "entrada": "imagenes_iniciales/01.jpg",
  "salida": "imagenes_salientes/carrusel_01_01.png",
  "formato": "4:5",
  "encuadre": { "ajuste": "cover", "posicion": "50% 50%", "fondo_color": "#F2ECE1" },
  "efectos": { "contraste": 1.0, "brillo": 1.0, "saturacion": 1.0, "vineta_oscura": false, "degradado_superior": 0.0, "degradado_inferior": 0.0 },
  "escena": {
    "margen_izquierdo": 108,
    "margen_derecho": 72,
    "texto": "«…orar siempre, y no desmayar.»\nLlevas tiempo pidiendo lo mismo\ny el cielo parece callado.\n— Lucas 18:1 (RVR1960)",
    "resaltar": ["y no desmayar"],
    "posicion_y": 7.0,
    "alineacion": "center",
    "tamano": 36,
    "color": "#1C1A18",
    "sombra": false
  },
  "senalamientos": [
    {
      "tipo": "flecha_curva",
      "desde": { "x": 84.0, "y": 58.0 },
      "hacia": { "x": 76.0, "y": 64.0 },
      "color": "#C9A84C",
      "curvatura": 0.12,
      "grosor": 3.5,
      "etiqueta": "Tus oraciones"
    }
  ],
  "pie": { "desliza": true, "color": "#1C1A18" },
  "marca_de_agua": {
    "texto": "@[TU_USUARIO]",
    "esquina": "superior-derecha",
    "color": "#1C1A18",
    "opacidad": 0.50,
    "tamano_texto": 22
  }
}
```
