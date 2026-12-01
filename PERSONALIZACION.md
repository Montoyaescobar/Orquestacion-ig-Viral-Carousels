# Guía de Personalización Asistida por IA (Multi-Estilo y Multi-Nicho)

Esta guía está pensada para que puedas transformar esta orquestación hacia **cualquier nicho o estilo visual** (noticias, gaming, poemas, amor, finanzas, tecnología, citas, etc.) **sin tener que saber programar ni editar archivos JSON a mano**.

Solo elige qué aspecto quieres cambiar, ubica qué agente se encarga y **copia y pega la orden sugerida** rellenando los corchetes `[...]`. El propio agente actualizará sus instrucciones o la receta final por ti.

---

## 1. Qué es fijo vs. qué puedes personalizar

```text
[FIJO — La línea de montaje]
  1. Flujo de 4 agentes: Estratega de Contenido -> Director Creativo Visual -> Ejecutor / Productor Visual -> Manager Social
  2. Formato recomendado para Instagram: 4:5 (1080x1350) para evitar recortes en el feed
  3. Flujo rápido del Ejecutor: cuadrícula inteligente, lote paralelo y hoja de revisión

[INTERCAMBIABLE — Tu marca, estética y contenido]
  1. Identidad, marca y nicho            (Estratega de Contenido + Manager Social)
  2. Tipo de diseño visual e imagen      (Director Creativo Visual + Ejecutor / Productor Visual)
  3. Tipografía                          (Ejecutor / Productor Visual + carpeta assets/)
  4. Estructura de la publicación        (Estratega de Contenido + Director Creativo + Ejecutor)
  5. Estructura de frases, cajas y pie   (Estratega de Contenido + Ejecutor / Productor Visual)
  6. Publicación, caption, SEO y audio   (Manager Social)
```

---

## 2. Mapa rápido: los 6 bloques personalizables

| # | Bloque | Qué cambia en tu publicación | Qué agente(s) / modelo(s) se encargan |
|---|---|---|---|
| **1** | **Identidad, marca y nicho** | Nombre de la cuenta, `@usuario`, público objetivo, temática, valores y límites editoriales | **Estratega de Contenido** y **Manager Social** |
| **2** | **Tipo de diseño visual** | Ilustración en cuaderno vs. fotografía editorial vs. escena gaming 3D/neón vs. acuarela romántica; con o sin personaje fijo | **Director Creativo Visual** y **Ejecutor / Productor Visual** |
| **3** | **Tipografía** | Familia de letra, grosor (fina, media, ultra negrita) y si el énfasis se inclina o va recto | **Ejecutor / Productor Visual** |
| **4** | **Estructura de la publicación** | Post único, díptico (arriba/abajo), carrusel narrativo (3–6 láminas) o ficha de noticia | **Estratega de Contenido**, **Director Creativo Visual** y **Ejecutor / Productor Visual** |
| **5** | **Estructura de frases y acabado** | Oración poética vs. `TODO MAYÚSCULAS`; 4 bloques con autor vs. titular + bajada; texto limpio o tarjeta flotante (`glass` / `noticia`); flechas; márgenes con o sin espiral; pie discreto o botón oscuro | **Estratega de Contenido** y **Ejecutor / Productor Visual** |
| **6** | **Publicación y crecimiento** | Tono del caption, cantidad de emojis, keywords SEO, hashtags, primer comentario y vibra musical | **Manager Social** |

---

## 3. Fichas prácticas: qué agente tocar y qué decirle

### Bloque 1 — Identidad, marca y nicho
- **Qué cambia en tu publicación:** Define quién habla, cómo se llama tu marca, qué `@usuario` aparece en la marca de agua, qué temas se abordan (ej. noticias tech, guías gaming, poemas de amor, filosofía) y qué cosas están prohibidas decir o prometer.
- **Qué agente(s) / modelo(s) se encargan de esto:** **Estratega de Contenido** y **Manager Social** *(referencia para la IA: `prompts/01_estratega.md`, `prompts/04_manager_social.md`, más la firma visual en `prompts/02_director_creativo.md` y `.claude/skills/instagram-editor/SKILL.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Actualiza la identidad de esta cuenta con los siguientes datos y sincroniza tus reglas:
- Nombre de la marca: [Ej: Pulso Gamer / Versos de Medianoche]
- Usuario / marca de agua: @[tu_usuario]
- Nicho y temas principales: [Describe 2 o 3 temas clave]
- Tono de voz: [Ej: directo y periodístico / cercano y romántico / experto pero claro]
- Límites editoriales (qué NO hacer): [Ej: no usar clickbait falso / no inventar fuentes]
Reemplaza las referencias anteriores a la marca y mantén el resto del flujo intacto.
```
- **Recursos a cambiar:** Si quieres usar un logotipo propio en lugar o además del texto, reemplaza el archivo opcional `assets/logo.png` (debe ser PNG con fondo transparente).

---

### Bloque 2 — Tipo de diseño visual e imagen
- **Qué cambia en tu publicación:** Cambia por completo el "mundo visual" de tus láminas: pasar de cuaderno de tinta con espiral y personaje ilustrado a fotografía realista, capturas gaming con luces neón, escenas cinematográficas o fondos minimalistas en acuarela, además de ajustar el contraste o el degradado oscuro para que el texto siempre se lea bien.
- **Qué agente(s) / modelo(s) se encargan de esto:** **Director Creativo Visual** (diseña la escena y escribe los prompts de imagen) y **Ejecutor / Productor Visual** (aplica sombreado/degradados de lectura sobre la imagen) *(referencia para la IA: `prompts/02_director_creativo.md` y sección de `efectos` en `.claude/skills/instagram-editor/SKILL.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Cambia el estilo visual base de nuestras imágenes en 4:5 (1080x1350):
- Nuevo estilo visual: [Ej: fotografía editorial nocturna con iluminación cinematográfica / arte 3D gaming / acuarela minimalista sin cuaderno ni espiral]
- Personaje o protagonista visual: [Ej: ninguno, solo escenas limpias / un astronauta minimalista / capturas del juego]
- Paleta de colores dominante y color de acento: [Ej: tonos oscuros azul petróleo con acento neón #00F5D4]
- Zonas libres para texto: [Ej: dejar el tercio inferior oscuro y despejado para el titular]
Reescribe tus plantillas de prompt visual con este nuevo estilo manteniendo las reglas de composición limpia.
```
- **Recursos a cambiar:** Solo las imágenes base que colocas en `imagenes_iniciales/` según el nuevo estilo.

---

### Bloque 3 — Tipografía
- **Qué cambia en tu publicación:** Cambia la personalidad de la letra (editorial clásica con serifa, moderna geométrica para noticias, gruesa de impacto para gaming o manuscrita/elegante para poemas), así como su grosor y si las palabras destacadas van en *itálica* o en **negrita fuerte**.
- **Qué agente(s) / modelo(s) se encargan de esto:** **Ejecutor / Productor Visual** *(referencia para la IA: carpeta `assets/<Nombre_Fuente>/` y parámetros `"fuente"`, `"peso"`, `"resaltar_italica"` en `.claude/skills/instagram-editor/SKILL.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Para este proyecto / publicación usa la tipografía "[Nombre exacto de la fuente, ej: Montserrat]" que ya dejé en assets/.
- Grosor principal del texto: [Ej: normal (400) / medio (500) / negrita (700) / extra grueso (800)]
- Cómo destacar las palabras clave: [en itálica inclinada / en negrita fuerte sin inclinación + color #HEX]
Actualiza tu configuración o las recetas de esta tanda para usar esta fuente.
```
- **Recursos a cambiar (en 2 pasos sencillos, sin código):**
  1. Descarga la fuente que te guste desde Google Fonts (archivos `.ttf`, `.otf` o `.woff2`).
  2. Crea una carpeta dentro de `assets/` cambiando los espacios por guiones bajos y pega ahí los archivos:
     - Ejemplo: `assets/Montserrat/` → le pides al Ejecutor usar `"Montserrat"`.
     - Ejemplo: `assets/Space_Grotesk/` → le pides usar `"Space Grotesk"`.

---

### Bloque 4 — Estructura de la publicación
- **Qué cambia en tu publicación:** Decide si la idea se cuenta en **1 sola lámina** (post único de impacto), en **díptico** (dos escenas separadas arriba y abajo para mostrar problema vs. solución o antes vs. después) o en **carrusel secuencial** (3 a 6 láminas con portada gancho, desarrollo paso a paso y cierre con llamado a la acción).
- **Qué agente(s) / modelo(s) se encargan de esto:** **Estratega de Contenido** (define el guion lámina por lámina), **Director Creativo Visual** (organiza `imagenes_iniciales/ideas.yaml` y los encuadres) y **Ejecutor / Productor Visual** (acomoda los paneles al montar la imagen final) *(referencia para la IA: `prompts/01_estratega.md`, `prompts/02_director_creativo.md`, `.claude/skills/instagram-editor/SKILL.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Cambia el formato estructural de nuestras publicaciones a partir de ahora:
- Estructura principal que quiero: [Ej: carruseles de 4 láminas en escena completa / posts únicos de 1 lámina / dípticos arriba-abajo]
- Rol de cada lámina: [Ej: Lámina 1 portada con gancho corto, Láminas 2-3 datos clave, Lámina 4 conclusión y llamado a la acción]
- Regla del pie inferior: ["Desliza →" en todas menos la última, y en la última o post único usar: "Sígueme para..."]
Ajusta tu plantilla de salida para respetar esta estructura.
```

---

### Bloque 5 — Estructura de frases, estilo de caja y acabado
- **Qué cambia en tu publicación:** Controla cómo se escriben y cómo se ven los textos encima de la imagen:
  - **Forma de escribir:** Frases poéticas en minúsculas/mayúsculas normales, versos breves o titulares directos en `TODO MAYÚSCULAS` con una pequeña etiqueta superior (ej. `ÚLTIMA HORA · TECH`).
  - **Estilo visual de las cajas:** Texto directo sobre fondo claro (`tinta`), tarjeta oscura translúcida moderna (`glass`) o bloque periodístico con barra de color lateral (`noticia`).
  - **Márgenes, flechas y pie:** Márgenes simétricos si ya no usas espiral de cuaderno, flechas o círculos señalando detalles clave (ideal en gaming o tutoriales) y pie inferior en píldora oscura para que destaque sobre fotos.
- **Qué agente(s) / modelo(s) se encargan de esto:** **Estratega de Contenido** (longitud y estructura de las frases) y **Ejecutor / Productor Visual** (caja visual, márgenes sin espiral, mayúsculas, flechas y estilo del pie) *(referencia para la IA: `prompts/01_estratega.md` y `.claude/skills/instagram-editor/SKILL.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Ajusta el formato de textos y acabado visual de las láminas así:
[Al Estratega de Contenido:]
- Estructura de cada lámina: [Ej: etiqueta corta arriba (2-3 palabras) + titular directo de máximo 10 palabras + 1 línea de contexto, sin crédito de autor]
- Estilo de redacción: [Ej: periodístico claro / versos íntimos de 2-4 líneas / tips rápidos de gaming]

[Al Ejecutor / Productor Visual:]
- Márgenes: [con espacio para espiral / márgenes simétricos sin espiral]
- Estilo de caja de texto: [limpio directo sobre imagen / tarjeta glass oscura translúcida / tarjeta noticia con barra lateral color #HEX]
- Formato tipográfico: [oración normal / TODO MAYÚSCULAS] y resaltado en [itálica / negrita con color #HEX]
- Señalamientos (flechas/círculos): [desactivados / activados para señalar elementos de la escena]
- Pie inferior ("Desliza" / CTA): [estilo tinta discreto / píldora oscura con borde #HEX]
```

---

### Bloque 6 — Publicación, caption, SEO, emojis y audio
- **Qué cambia en tu publicación:** Transforma todo el paquete que copias y pegas en Instagram: las 3 opciones de primera línea gancho, la descripción completa, el límite de emojis, las palabras clave SEO, el texto alternativo, el primer comentario para fijar, los hashtags del nicho y el tipo de música o historia de empuje.
- **Qué agente(s) / modelo(s) se encargan de esto:** **Manager Social** *(referencia para la IA: `prompts/04_manager_social.md`)*.
- **Qué decirle exactamente si quieres modificarlo:**
```text
Actualiza la estrategia de publicación para Instagram con estas reglas:
- Nicho y audiencia: [Ej: comunidad gamer hispana / lectores de actualidad tecnológica / audiencia de poesía y romance]
- Tono del caption: [Ej: informativo en 3 puntos clave / cercano y romántico / enérgico con debate]
- Límite de emojis en todo el caption: [Ej: máximo 1-2 emojis / 0 emojis / máximo 4 emojis temáticos]
- Tipo de pregunta para comentarios y primer comentario fijado: [Ej: debate "¿Tú qué harías?" / invitar a etiquetar o enviar por DM]
- Hashtags base (5 a 8): #[hashtag1] #[hashtag2] #[hashtag3]...
- Vibra musical e historia de empuje: [Ej: synthwave suave / piano acústico / lo-fi informativo]
```

---

## 4. Modo Transformación: 3 perfiles completos listos para copiar y pegar

Si quieres convertir la orquestación entera a otro nicho en un solo paso, **copia uno de los bloques de abajo** y pégalo a tu agente coordinador en este workspace (pidiéndole que actualice `prompts/01_estratega.md`, `prompts/02_director_creativo.md`, `prompts/04_manager_social.md` y `.claude/skills/instagram-editor/SKILL.md`), o reparte cada punto al agente indicado.

---

### Perfil A — Noticias / Actualidad
- **A qué agente(s) pegárselo:** A tu agente coordinador del workspace (para reconfigurar los prompts de los 4 agentes) o directamente al **Estratega**, **Director Creativo**, **Ejecutor** y **Manager Social**.
- **Orden lista para copiar y pegar:**
```text
Transforma toda esta orquestación de Instagram al perfil "Noticias / Actualidad" con las siguientes reglas:

1. Identidad (Estratega + Manager Social):
   - Marca: [Nombre de tu medio] (@[tu_medio])
   - Enfoque: noticias claras y verificadas con estructura Qué pasó / Por qué importa / Qué sigue. Cero inventar datos ni citas falsas.

2. Diseño visual (Director Creativo):
   - Reemplaza el cuaderno de tinta y el esqueleto por fotografía editorial / fotoperiodismo realista en 4:5 (1080x1350), sin espiral ni cuaderno, dejando el tercio inferior libre y oscuro para el texto.

3. Tipografía, cajas y acabado (Ejecutor — asegúrate de tener assets/Montserrat/):
   - Usa la fuente "Montserrat" con márgenes simétricos sin espiral.
   - Aplica tarjetas de estilo "noticia" (caja oscura con barra vertical izquierda en rojo #E63946), texto en TODO MAYÚSCULAS peso negrita (700), resaltado en negrita sin itálica, etiqueta superior tipo "ÚLTIMA HORA · TECNOLOGÍA", degradado inferior oscuro para legibilidad y pie inferior en píldora oscura.

4. Caption y crecimiento (Manager Social):
   - Tono periodístico ágil, resumen en 3 viñetas claras, máximo 1-2 emojis en todo el texto, pregunta de debate en comentarios y hashtags de actualidad.
```

---

### Perfil B — Gaming / Tech
- **A qué agente(s) pegárselo:** A tu agente coordinador del workspace (o a cada agente por separado).
- **Orden lista para copiar y pegar:**
```text
Transforma toda esta orquestación de Instagram al perfil "Gaming / Tech" con las siguientes reglas:

1. Identidad y guion (Estratega):
   - Marca: [Nombre de tu canal] (@[tu_canal_gaming])
   - Temas: guías rápidas, secretos ocultos, ajustes de FPS/rendimiento, builds y comparativas.
   - Permite usar hasta 1 o 2 señalamientos (flechas curvas o círculos) para apuntar exactamente a zonas del HUD, ítems o menús.

2. Diseño visual (Director Creativo):
   - Escenas o arte cinematográfico gamer en 4:5 (1080x1350), sin cuaderno ni espiral, iluminación vibrante con contraste alto y espacio libre abajo para la tarjeta de texto.

3. Tipografía, cajas y acabado (Ejecutor — asegúrate de tener assets/Montserrat/ o similar):
   - Usa la fuente "Montserrat" con márgenes simétricos sin espiral.
   - Aplica tarjetas estilo "glass" (tarjeta oscura translúcida con blur), texto centrado en TODO MAYÚSCULAS peso 800, resaltado en negrita color cian neón #00F5D4 (sin itálica), etiqueta superior tipo "GUÍA RÁPIDA · META ACTUAL", flechas/señalamientos color #00F5D4 y pie inferior en píldora oscura con borde #00F5D4.

4. Caption y crecimiento (Manager Social):
   - Tono entusiasta de comunidad gamer, máximo 1-2 emojis, pregunta directa tipo "¿Qué configuración usas tú?" y hashtags específicos del juego/género.
```

---

### Perfil C — Poemas / Amor / Reflexión íntima
- **A qué agente(s) pegárselo:** A tu agente coordinador del workspace (o a cada agente por separado).
- **Orden lista para copiar y pegar:**
```text
Transforma toda esta orquestación de Instagram al perfil "Poemas / Amor / Reflexión íntima" con las siguientes reglas:

1. Identidad y guion (Estratega):
   - Marca: [Nombre de tu cuenta] (@[tu_cuenta_poemas])
   - Enfoque 100% emocional y lírico: versos cortos de 2 a 4 líneas por lámina, sin tecnicismos, sin citas de manual y sin flechas ni señalamientos.

2. Diseño visual (Director Creativo):
   - Cambia el personaje anterior por escenas suaves y románticas en 4:5 (1080x1350): manos entrelazadas, cartas sobre mesa, lluvia cálida o acuarela botánica sobre papel crema o lino texturizado, sin anillas ni espiral.

3. Tipografía, cajas y acabado (Ejecutor — usa assets/Cormorant_Garamond/ o la fuente serif que prefieras):
   - Usa "Cormorant Garamond" en escritura natural (sin mayúsculas forzadas), márgenes simétricos sin espiral, texto limpio sobre papel (estilo "tinta", sin caja oscura), resaltado en itálica en tono borgoña suave #8C3B3B y pie discreto estilo "tinta" (ej. CTA: "Envíaselo a quien te da paz").

4. Caption y crecimiento (Manager Social):
   - Tono íntimo, sereno y cercano; máximo 1-2 emojis sutiles; invitación natural a enviar el post por DM a esa persona especial y música acústica o piano suave sugerida.
```

---

## 5. Apéndice técnico rápido (referencia para agentes y usuarios avanzados)

Si deseas darle una instrucción exacta al **Ejecutor / Productor Visual** (`.claude/skills/instagram-editor/scripts/render.py`), estos son los parámetros multi-estilo reales que soporta el motor (todos opcionales; si se omiten, mantiene la estética clásica):

- **Nivel raíz de la receta `.json`:**
  - `"fuente"`: nombre exacto de la carpeta en `assets/` cambiando `_` por espacios (ej. `"Cormorant Garamond"`, `"Montserrat"`).
  - `"sin_espiral"`: `false` *(default, `108 px` izq / `72 px` der)* o `true` *(márgenes simétricos `64 px` / `64 px` y etiquetas de flecha oscuras)*.
- **Dentro de `escena`, `diptico.arriba` o `diptico.abajo`:**
  - `"estilo"`: `"tinta"` *(sin caja)* | `"glass"` *(tarjeta oscura translúcida con blur)* | `"noticia"` *(tarjeta oscura con barra vertical izquierda)*.
  - `"etiqueta_superior"`: cintillo o categoría breve sobre el texto principal.
  - `"mayusculas"`: `false` | `true`.
  - `"peso"`: `300` a `900` *(default `500`)*.
  - `"resaltar_italica"`: `true` *(itálica)* | `false` *(negrita `800` recta)*.
  - `"color_acento"`: hex para el texto resaltado y la barra lateral de `"noticia"`.
  - `"fuente"`, `"alineacion"` (`"left" | "center" | "right"`), `"posicion_y"`, `"tamano"`, `"color"`, `"sombra"`.
- **Dentro de `pie`:**
  - `"estilo"`: `"tinta"` *(texto en itálica integrado al fondo)* | `"oscuro"` *(píldora oscura con texto recto en negrita y borde opcional con `"color_acento"`)*.
  - `"fuente"`, `"color"`, `"color_acento"`.
- **Dentro de `efectos` (fondo de imagen):**
  - `"contraste"`, `"brillo"`, `"saturacion"`, `"vineta_oscura"` (`true | false`), `"degradado_superior"` (`0.0–1.0`), `"degradado_inferior"` (`0.0–1.0`), `"degradado_inferior_color"` (`"oscuro"` default | `"claro"`).
