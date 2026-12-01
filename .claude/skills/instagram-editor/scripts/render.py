#!/usr/bin/env python3
"""
Motor local de renderizado para Instagram (HTML + CSS + SVG + Chrome/Edge headless).
Especializado en Dipticos y Escenas en Cuaderno de Tinta (4:5, 1080x1350)
para la marca "[TU_MARCA]" (@[TU_USUARIO]).

Uso:
  1) Render individual a partir de una receta JSON:
     python .claude/skills/instagram-editor/scripts/render.py ruta/receta.json

  2) Render en lote paralelo + Hoja QA:
     python .claude/skills/instagram-editor/scripts/render.py --batch imagenes_salientes/_recetas/carrusel_*.json --qa-sheet imagenes_salientes/_qa_sheet.jpg

  3) Modo cuadricula instantaneo (con Pillow, sin abrir Chrome):
     python .claude/skills/instagram-editor/scripts/render.py --grid imagen.jpg [4:5] [salida.jpg]
"""

from __future__ import annotations

import base64
import concurrent.futures
import functools
import glob
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    Image = None
    ImageDraw = None
    ImageFont = None
    ImageOps = None

PROJECT_ROOT = Path(__file__).resolve().parents[4]

FORMATOS: dict[str, tuple[int, int]] = {
    "4:5": (1080, 1350),
    "3:4": (1080, 1440),
    "9:16": (1080, 1920),
    "1:1": (1080, 1080),
}

MIME_MAP: dict[str, str] = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
    ".ttf": "font/ttf",
    ".otf": "font/otf",
    ".woff2": "font/woff2",
}

# Paleta oficial de tinta sobre papel
COLOR_TINTA_CLARA = "#F4EFE6"
COLOR_TINTA_OSCURA = "#1C1A18"
COLOR_SEPIA = "#5C4B3A"
COLOR_CARMESI_TINTA = "#7A2323"


def parse_formato(formato: str = "4:5") -> tuple[int, int]:
    if formato in FORMATOS:
        return FORMATOS[formato]
    match = re.match(r"^(\d+)x(\d+)$", str(formato).strip(), re.IGNORECASE)
    if match:
        return int(match.group(1)), int(match.group(2))
    return FORMATOS["4:5"]


def resolve_input_path(file_path: str, base_dir: Path | None = None) -> Path:
    candidate = Path(file_path)
    if candidate.exists():
        return candidate.resolve()
    if base_dir is not None:
        rel_candidate = base_dir / file_path
        if rel_candidate.exists():
            return rel_candidate.resolve()
    root_candidate = PROJECT_ROOT / file_path
    if root_candidate.exists():
        return root_candidate.resolve()
    return candidate.resolve()


def file_to_data_uri(file_path: str | Path, base_dir: Path | None = None) -> str:
    abs_path = (
        file_path.resolve()
        if isinstance(file_path, Path) and file_path.exists()
        else resolve_input_path(str(file_path), base_dir)
    )
    if not abs_path.exists():
        raise FileNotFoundError(f"No se encontro el archivo: {abs_path}")
    mime = MIME_MAP.get(abs_path.suffix.lower(), "application/octet-stream")
    b64 = base64.b64encode(abs_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _infer_font_weight(stem_lower: str) -> int:
    for token, weight in (
        ("extrabold", 800),
        ("ultrabold", 800),
        ("semibold", 600),
        ("demibold", 600),
        ("extralight", 200),
        ("ultralight", 200),
        ("black", 900),
        ("heavy", 900),
        ("bold", 700),
        ("medium", 500),
        ("light", 300),
        ("thin", 100),
        ("regular", 400),
    ):
        if token in stem_lower:
            return weight
    return 400


def _font_format_hint(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".otf":
        return "opentype"
    if ext == ".woff2":
        return "woff2"
    return "truetype"


@functools.lru_cache(maxsize=1)
def build_font_faces_css() -> str:
    """Escanea subcarpetas de fuentes en assets/ y las incrusta como @font-face offline."""
    assets_dir = PROJECT_ROOT / "assets"
    if not assets_dir.exists():
        return ""

    font_exts = {".ttf", ".otf", ".woff2"}
    font_dirs: list[Path] = []
    for entry in sorted(assets_dir.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name.lower() == "fonts":
            for sub in sorted(entry.iterdir()):
                if sub.is_dir():
                    font_dirs.append(sub)
        else:
            font_dirs.append(entry)

    rules: list[str] = []
    for font_dir in font_dirs:
        direct_files = [
            f for f in sorted(font_dir.iterdir()) if f.is_file() and f.suffix.lower() in font_exts
        ]
        static_dir = font_dir / "static"
        static_files = (
            [f for f in sorted(static_dir.iterdir()) if f.is_file() and f.suffix.lower() in font_exts]
            if static_dir.exists()
            else []
        )
        if not direct_files and not static_files:
            continue

        family_name = font_dir.name.replace("_", " ").strip()
        var_files = [f for f in direct_files if "variablefont" in f.stem.lower()]

        if var_files:
            for vf in var_files:
                uri = file_to_data_uri(vf)
                style = "italic" if "italic" in vf.stem.lower() else "normal"
                fmt = _font_format_hint(vf)
                rules.append(
                    f"""
  @font-face {{
    font-family: "{family_name}";
    src: url("{uri}") format("{fmt}");
    font-weight: 100 900;
    font-style: {style};
    font-display: block;
  }}"""
                )
        else:
            candidates = static_files if static_files else direct_files
            for fp in candidates:
                uri = file_to_data_uri(fp)
                stem_lower = fp.stem.lower()
                style = "italic" if "italic" in stem_lower else "normal"
                weight = _infer_font_weight(stem_lower)
                fmt = _font_format_hint(fp)
                rules.append(
                    f"""
  @font-face {{
    font-family: "{family_name}";
    src: url("{uri}") format("{fmt}");
    font-weight: {weight};
    font-style: {style};
    font-display: block;
  }}"""
                )

    return "\n".join(rules)


def _font_stack(family: str | None) -> str:
    fam = (family or "Cormorant Garamond").strip().replace("'", "").replace('"', "")
    return f"'{fam}', 'Cormorant Garamond', 'Segoe UI', system-ui, sans-serif"


def escape_html(text: str | None = "") -> str:
    return html_lib.escape(str(text or ""), quote=True)


def format_diptico_texto_html(
    texto: str = "",
    resaltar: str | list[str] | None = "",
    color_acento: str | None = None,
    resaltar_italica: bool = True,
) -> str:
    result = escape_html(texto)
    if isinstance(resaltar, list):
        frases = resaltar
    elif resaltar:
        frases = [resaltar]
    else:
        frases = []

    span_cls = "tinta-italic" if resaltar_italica else "tinta-bold"
    style_attr = f' style="color:{color_acento};"' if color_acento else ""
    for frase in frases:
        escaped = escape_html(frase)
        if not escaped:
            continue
        result = result.replace(
            escaped,
            f'<span class="{span_cls}"{style_attr}>{escaped}</span>',
            1,
        )
    return result.replace("\n", "<br/>")


def _extract_margins(
    block: dict | None,
    sin_espiral: bool = False,
) -> tuple[int, int]:
    use_sym = sin_espiral or bool(block and block.get("sin_espiral"))
    default_izq = 64 if use_sym else 108
    default_der = 64 if use_sym else 72
    if not block:
        return default_izq, default_der
    izq = (
        int(block["margen_izquierdo"])
        if block.get("margen_izquierdo") is not None
        else default_izq
    )
    der = (
        int(block["margen_derecho"])
        if block.get("margen_derecho") is not None
        else default_der
    )
    return izq, der


def build_panel_html(
    panel: dict | None,
    *,
    default_y: float,
    default_color: str,
    default_sombra: bool,
    margen_izq: int,
    margen_der: int,
    role_cls: str,
    default_tamano: int = 52,
    default_fuente: str = "Cormorant Garamond",
) -> str:
    if not panel or not panel.get("texto"):
        return ""

    pos_y = float(panel["posicion_y"]) if panel.get("posicion_y") is not None else default_y
    alineacion = panel.get("alineacion") or "center"
    if alineacion not in ("left", "center", "right"):
        alineacion = "center"
    align_items = (
        "flex-start"
        if alineacion == "left"
        else "flex-end" if alineacion == "right" else "center"
    )

    tamano = int(panel.get("tamano") or default_tamano)
    peso = int(panel.get("peso") or 500)
    color = panel.get("color") or default_color
    color_acento = panel.get("color_acento")
    sombra = panel["sombra"] if panel.get("sombra") is not None else default_sombra
    sombra_cls = "con-sombra" if sombra else "sin-sombra"

    mayusculas = bool(panel.get("mayusculas", False))
    upper_cls = "upper" if mayusculas else ""
    resaltar_italica = panel.get("resaltar_italica")
    if resaltar_italica is None:
        resaltar_italica = True

    estilo = (panel.get("estilo") or "tinta").lower()
    estilo_cls = f"estilo-{estilo}" if estilo in ("glass", "noticia") else ""
    extra_box_css = ""
    if estilo == "noticia":
        bar_color = color_acento or COLOR_SEPIA
        extra_box_css = f" border-left-color:{bar_color};"

    fuente_css = _font_stack(panel.get("fuente") or default_fuente)

    kicker = panel.get("etiqueta_superior")
    kicker_html = (
        f'<div class="diptico-kicker" style="color:{color}; font-family:{fuente_css};">{escape_html(kicker)}</div>'
        if kicker
        else ""
    )

    formatted_text = format_diptico_texto_html(
        panel["texto"],
        panel.get("resaltar"),
        color_acento,
        resaltar_italica=bool(resaltar_italica),
    )

    return f"""
      <div class="diptico-bloque {role_cls}" style="top:{pos_y:.2f}%; left:{margen_izq}px; right:{margen_der}px; align-items:{align_items}; text-align:{alineacion};">
        {kicker_html}
        <div class="diptico-texto {sombra_cls} {upper_cls} {estilo_cls}" style="font-size:{tamano}px; font-weight:{peso}; color:{color}; font-family:{fuente_css};{extra_box_css}">
          {formatted_text}
        </div>
      </div>"""


def build_diptico_html(
    diptico: dict | None,
    *,
    sin_espiral: bool = False,
    default_fuente: str = "Cormorant Garamond",
) -> str:
    if not diptico:
        return ""

    margen_izq, margen_der = _extract_margins(diptico, sin_espiral=sin_espiral)

    arriba_html = build_panel_html(
        diptico.get("arriba"),
        default_y=7.5,
        default_color=COLOR_TINTA_CLARA,
        default_sombra=True,
        margen_izq=margen_izq,
        margen_der=margen_der,
        role_cls="panel-arriba",
        default_tamano=44,
        default_fuente=default_fuente,
    )
    abajo_html = build_panel_html(
        diptico.get("abajo"),
        default_y=54.5,
        default_color=COLOR_TINTA_OSCURA,
        default_sombra=False,
        margen_izq=margen_izq,
        margen_der=margen_der,
        role_cls="panel-abajo",
        default_tamano=44,
        default_fuente=default_fuente,
    )
    return f"{arriba_html}\n{abajo_html}"


def build_escena_html(
    escena: dict | None,
    *,
    sin_espiral: bool = False,
    default_fuente: str = "Cormorant Garamond",
) -> str:
    """Construye un unico bloque de texto para laminas de escena completa (1 panel 4:5)."""
    if not escena:
        return ""

    margen_izq, margen_der = _extract_margins(escena, sin_espiral=sin_espiral)
    return build_panel_html(
        escena,
        default_y=10.0,
        default_color=COLOR_TINTA_OSCURA,
        default_sombra=False,
        margen_izq=margen_izq,
        margen_der=margen_der,
        role_cls="panel-escena",
        default_tamano=50,
        default_fuente=default_fuente,
    )


def build_pie_html(
    pie: dict | None,
    margen_izq: int = 108,
    margen_der: int = 72,
    default_fuente: str = "Cormorant Garamond",
) -> str:
    """Construye bloque inferior en estilo tinta artesanal o pildora oscura."""
    if not pie:
        return ""

    blocks: list[str] = []
    estilo = (pie.get("estilo") or "tinta").lower()
    fuente_css = _font_stack(pie.get("fuente") or default_fuente)
    is_dark = estilo == "oscuro"
    pie_color = pie.get("color") or ("#FFFFFF" if is_dark else COLOR_TINTA_OSCURA)
    border_color = pie.get("color_acento") or "rgba(255, 255, 255, 0.25)"

    cta = pie.get("cta")
    if cta:
        if is_dark:
            blocks.append(
                f"""
      <div class="pie-cta-layer pie-cta-layer-oscuro" style="left:{margen_izq}px; right:{margen_der}px;">
        <div class="pie-cta-oscuro" style="color:{pie_color}; border-color:{border_color}; font-family:{fuente_css};">{escape_html(cta)}</div>
      </div>"""
            )
        else:
            blocks.append(
                f"""
      <div class="pie-cta-layer" style="left:{margen_izq}px; right:{margen_der}px;">
        <div class="pie-cta-rule"></div>
        <div class="pie-cta-text" style="color:{pie_color}; font-family:{fuente_css};">{escape_html(cta)}</div>
      </div>"""
            )

    desliza = pie.get("desliza")
    if desliza:
        desliza_text = "Desliza →" if desliza is True else str(desliza)
        if is_dark:
            blocks.append(
                f"""
      <div class="pie-desliza-oscuro" style="right:{margen_der}px; color:{pie_color}; border-color:{border_color}; font-family:{fuente_css};">
        {escape_html(desliza_text)}
      </div>"""
            )
        else:
            blocks.append(
                f"""
      <div class="pie-desliza" style="right:{margen_der}px; color:{pie_color}; font-family:{fuente_css};">
        {escape_html(desliza_text)}
      </div>"""
            )

    return "".join(blocks)


def build_watermark_html(
    wm: dict | None,
    base_dir: Path | None = None,
    margen_izq: int = 108,
    margen_der: int = 72,
    default_fuente: str = "Cormorant Garamond",
) -> str:
    if not wm:
        return ""

    esquina = wm.get("esquina") or "inferior-izquierda"
    opacidad = wm["opacidad"] if wm.get("opacidad") is not None else 0.48
    texto = wm.get("texto")
    archivo = wm.get("archivo")
    text_color = wm.get("color") or COLOR_TINTA_OSCURA
    fuente_css = _font_stack(wm.get("fuente") or default_fuente)

    pos_styles = {
        "superior-izquierda": f"top:46px; left:{margen_izq}px;",
        "superior-derecha": f"top:46px; right:{margen_der}px;",
        "inferior-izquierda": f"bottom:12px; left:{margen_izq}px;",
        "inferior-derecha": f"bottom:12px; right:{margen_der}px;",
        "linea-divisoria": f"top:49.8%; left:{margen_izq}px; right:{margen_der}px; transform:translateY(-50%); justify-content:center;",
    }
    pos_css = pos_styles.get(esquina, f"bottom:38px; left:{margen_izq}px;")

    parts: list[str] = []
    if archivo:
        resolved = resolve_input_path(archivo, base_dir)
        if resolved.exists():
            uri = file_to_data_uri(resolved)
            if texto:
                logo_h = int(wm.get("tamano") or 30)
                parts.append(
                    f'<img class="wm-logo" src="{uri}" style="height:{logo_h}px; width:auto;" />'
                )
            else:
                logo_w = int(wm.get("tamano") or 90)
                parts.append(
                    f'<img class="wm-logo" src="{uri}" style="width:{logo_w}px; height:auto;" />'
                )

    if texto:
        text_size = int(wm.get("tamano_texto") or 22)
        parts.append(
            f'<span class="wm-text" style="font-size:{text_size}px; color:{text_color}; font-family:{fuente_css};">{escape_html(texto)}</span>'
        )

    if not parts:
        return ""

    return f"""
      <div class="watermark" style="{pos_css} opacity:{opacidad};">
        {"".join(parts)}
      </div>"""


def build_senalamientos_html(senalamientos: list | None, width: int, height: int) -> str:
    if not senalamientos:
        return ""

    defs: list[str] = []
    shapes: list[str] = []

    for idx, item in enumerate(senalamientos):
        color = item.get("color") or "#B8252A"
        stroke_width = float(item.get("grosor") or 3.5)
        marker_id = f"arrow-{idx}"

        tipo = item.get("tipo")
        if tipo in ("flecha_curva", "flecha"):
            desde = item.get("desde") or {}
            hacia = item.get("hacia") or {}
            x1 = (float(desde.get("x", 0)) / 100.0) * width
            y1 = (float(desde.get("y", 0)) / 100.0) * height
            x2 = (float(hacia.get("x", 0)) / 100.0) * width
            y2 = (float(hacia.get("y", 0)) / 100.0) * height

            curvatura = float(
                item.get("curvatura")
                if item.get("curvatura") is not None
                else (0.0 if tipo == "flecha" else 0.16)
            )
            mx = (x1 + x2) / 2.0
            my = (y1 + y2) / 2.0
            dx = x2 - x1
            dy = y2 - y1
            cx = mx - dy * curvatura
            cy = my + dx * curvatura

            defs.append(f"""
        <marker id="{marker_id}" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto">
          <path d="M1,1 L10,6 L1,11 L3.5,6 Z" fill="{color}" />
        </marker>""")

            shapes.append(f"""
        <path d="M {x1:.1f} {y1:.1f} Q {cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
              fill="none" stroke="{color}" stroke-width="{stroke_width}"
              stroke-linecap="round" marker-end="url(#{marker_id})"
              filter="url(#arrow-shadow)" />""")

            etiqueta = item.get("etiqueta")
            if etiqueta:
                fo_x = max(24.0, x1 - 180.0)
                fo_y = max(24.0, y1 - 68.0)
                shapes.append(f"""
        <foreignObject x="{fo_x:.1f}" y="{fo_y:.1f}" width="360" height="70">
          <div xmlns="http://www.w3.org/1999/xhtml" class="callout-wrap">
            <span class="callout-pill" style="border-color:{color}; color:{color};">
              {escape_html(etiqueta)}
            </span>
          </div>
        </foreignObject>""")

        elif tipo == "circulo":
            centro = item.get("centro") or {}
            cx = (float(centro.get("x", 0)) / 100.0) * width
            cy = (float(centro.get("y", 0)) / 100.0) * height
            r = (float(item.get("radio") or 8) / 100.0) * min(width, height)
            dash = "14 10" if item.get("punteado") else "none"

            shapes.append(f"""
        <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"
                fill="none" stroke="{color}" stroke-width="{stroke_width}"
                stroke-dasharray="{dash}" filter="url(#arrow-shadow)" />""")

            etiqueta = item.get("etiqueta")
            if etiqueta:
                fo_x = max(24.0, cx - 180.0)
                fo_y = max(24.0, cy - r - 68.0)
                shapes.append(f"""
        <foreignObject x="{fo_x:.1f}" y="{fo_y:.1f}" width="360" height="70">
          <div xmlns="http://www.w3.org/1999/xhtml" class="callout-wrap">
            <span class="callout-pill" style="border-color:{color}; color:{color};">
              {escape_html(etiqueta)}
            </span>
          </div>
        </foreignObject>""")

        elif tipo == "recuadro":
            x = (float(item.get("x", 0)) / 100.0) * width
            y = (float(item.get("y", 0)) / 100.0) * height
            w = (float(item.get("ancho", 0)) / 100.0) * width
            h = (float(item.get("alto", 0)) / 100.0) * height

            shapes.append(f"""
        <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="18"
              fill="rgba(0,0,0,0.08)" stroke="{color}" stroke-width="{stroke_width}"
              filter="url(#arrow-shadow)" />""")

            etiqueta = item.get("etiqueta")
            if etiqueta:
                fo_x = max(24.0, x)
                fo_y = max(24.0, y - 62.0)
                shapes.append(f"""
        <foreignObject x="{fo_x:.1f}" y="{fo_y:.1f}" width="420" height="70">
          <div xmlns="http://www.w3.org/1999/xhtml" class="callout-wrap left">
            <span class="callout-pill" style="border-color:{color}; color:{color};">
              {escape_html(etiqueta)}
            </span>
          </div>
        </foreignObject>""")

    defs_html = "\n".join(defs)
    shapes_html = "\n".join(shapes)
    return f"""
    <svg class="overlay-svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
      <defs>
        <filter id="arrow-shadow" x="-30%" y="-30%" width="160%" height="160%">
          <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#000000" flood-opacity="0.45"/>
        </filter>
        {defs_html}
      </defs>
      {shapes_html}
    </svg>"""


def build_html(
    receta: dict, width: int, height: int, base_dir: Path | None = None
) -> str:
    img_uri = file_to_data_uri(receta["entrada"], base_dir)
    fx = receta.get("efectos") or {}
    encuadre = receta.get("encuadre") or {}
    diptico = receta.get("diptico") or None
    escena = receta.get("escena") or None
    pie = receta.get("pie") or None
    sin_espiral = bool(receta.get("sin_espiral", False))
    default_fuente = receta.get("fuente") or "Cormorant Garamond"
    root_font_css = _font_stack(default_fuente)

    margen_izq, margen_der = _extract_margins(
        diptico if diptico else escena,
        sin_espiral=sin_espiral,
    )

    # Cero efectos digitales artificiales por defecto
    contraste = fx["contraste"] if fx.get("contraste") is not None else 1.0
    brillo = fx["brillo"] if fx.get("brillo") is not None else 1.0
    saturacion = fx["saturacion"] if fx.get("saturacion") is not None else 1.0
    filter_css = f"contrast({contraste}) brightness({brillo}) saturate({saturacion})"

    degradado_superior = (
        float(fx["degradado_superior"])
        if fx.get("degradado_superior") is not None
        else 0.0
    )
    degradado_inferior = (
        float(fx["degradado_inferior"])
        if fx.get("degradado_inferior") is not None
        else 0.0
    )

    grad_bottom_rgb = (
        "242, 236, 225"
        if str(fx.get("degradado_inferior_color", "")).lower() == "claro"
        else "8, 10, 14"
    )
    callout_bg = (
        "rgba(10, 12, 18, 0.88)" if sin_espiral else "rgba(244, 239, 230, 0.95)"
    )
    vineta_html = '<div class="vineta"></div>' if fx.get("vineta_oscura", False) else ""
    grad_top_html = '<div class="grad-top"></div>' if degradado_superior > 0 else ""
    grad_bottom_html = '<div class="grad-bottom"></div>' if degradado_inferior > 0 else ""

    fondo_color = encuadre.get("fondo_color") or "#F2ECE1"
    ajuste = encuadre.get("ajuste") or "cover"
    posicion = encuadre.get("posicion") or "50% 50%"
    font_faces = build_font_faces_css()

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<style>
{font_faces}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {width}px;
    height: {height}px;
    overflow: hidden;
    background: {fondo_color};
    font-family: {root_font_css};
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: {width}px;
    height: {height}px;
    overflow: hidden;
  }}
  .bg-img {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: {ajuste};
    object-position: {posicion};
    filter: {filter_css};
  }}
  .vineta {{
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at center, rgba(0,0,0,0) 52%, rgba(20,18,16,0.42) 100%);
    pointer-events: none;
  }}
  .grad-top {{
    position: absolute;
    left: 0; right: 0; top: 0;
    height: 28%;
    background: linear-gradient(to bottom, rgba(16, 14, 12, {degradado_superior}) 0%, rgba(16, 14, 12, 0) 100%);
    pointer-events: none;
  }}
  .grad-bottom {{
    position: absolute;
    left: 0; right: 0; bottom: 0;
    height: 36%;
    background: linear-gradient(to top, rgba({grad_bottom_rgb}, {degradado_inferior}) 0%, rgba({grad_bottom_rgb}, 0) 100%);
    pointer-events: none;
  }}
  .diptico-bloque {{
    position: absolute;
    display: flex;
    flex-direction: column;
    gap: 8px;
    z-index: 15;
    pointer-events: none;
  }}
  .diptico-kicker {{
    font-family: "Cormorant Garamond", Georgia, serif;
    font-size: 20px;
    font-weight: 500;
    font-variant: small-caps;
    letter-spacing: 3.2px;
    opacity: 0.78;
  }}
  .diptico-texto {{
    font-family: "Cormorant Garamond", Georgia, serif;
    font-weight: 500;
    line-height: 1.24;
    letter-spacing: 0.01em;
    text-transform: none;
  }}
  .diptico-texto.upper {{
    text-transform: uppercase;
    letter-spacing: 0.04em;
    line-height: 1.18;
  }}
  .diptico-texto.estilo-glass {{
    padding: 22px 30px;
    border-radius: 16px;
    background: rgba(10, 12, 18, 0.72);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.38);
  }}
  .diptico-texto.estilo-noticia {{
    padding: 20px 26px;
    border-radius: 4px;
    background: rgba(12, 13, 18, 0.86);
    border-left: 6px solid #C9A84C;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
  }}
  .diptico-texto.con-sombra {{
    text-shadow: 0 2px 14px rgba(10, 9, 8, 0.85), 0 0 24px rgba(10, 9, 8, 0.55);
  }}
  .diptico-texto.sin-sombra {{
    text-shadow: none;
  }}
  .tinta-italic {{
    font-style: italic;
    font-weight: 600;
  }}
  .tinta-bold {{
    font-style: normal;
    font-weight: 800;
  }}
  .pie-cta-layer {{
    position: absolute;
    bottom: 12px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
    z-index: 20;
    pointer-events: none;
  }}
  .pie-cta-layer-oscuro {{
    bottom: 24px;
  }}
  .pie-cta-rule {{
    width: 44px;
    height: 1px;
    background: rgba(28, 26, 24, 0.35);
  }}
  .pie-cta-text {{
    font-family: "Cormorant Garamond", Georgia, serif;
    font-style: italic;
    font-weight: 600;
    font-size: 22px;
    line-height: 1.1;
    letter-spacing: 0.02em;
    text-align: center;
    color: #1C1A18;
    background: rgba(244, 239, 230, 0.92);
    padding: 3px 18px;
    border-radius: 999px;
    box-shadow: 0 2px 8px rgba(28, 26, 24, 0.16);
  }}
  .pie-cta-oscuro {{
    display: inline-block;
    padding: 10px 26px;
    border-radius: 999px;
    background: rgba(10, 12, 18, 0.84);
    backdrop-filter: blur(8px);
    border: 1.5px solid rgba(255, 255, 255, 0.25);
    font-style: normal;
    font-weight: 700;
    font-size: 20px;
    line-height: 1.15;
    letter-spacing: 0.04em;
    text-align: center;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
  }}
  .pie-desliza {{
    position: absolute;
    bottom: 13px;
    right: 72px;
    z-index: 20;
    font-family: "Cormorant Garamond", Georgia, serif;
    font-style: italic;
    font-weight: 600;
    font-size: 22px;
    line-height: 1.1;
    letter-spacing: 0.02em;
    opacity: 0.78;
    pointer-events: none;
  }}
  .pie-desliza-oscuro {{
    position: absolute;
    bottom: 24px;
    right: 64px;
    z-index: 20;
    padding: 8px 18px;
    border-radius: 999px;
    background: rgba(10, 12, 18, 0.84);
    backdrop-filter: blur(8px);
    border: 1.5px solid rgba(255, 255, 255, 0.25);
    font-style: normal;
    font-weight: 700;
    font-size: 19px;
    line-height: 1.1;
    letter-spacing: 0.04em;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.4);
    pointer-events: none;
  }}
  .watermark {{
    position: absolute;
    z-index: 25;
    display: flex;
    align-items: center;
    gap: 8px;
    pointer-events: none;
  }}
  .wm-logo {{
    display: block;
  }}
  .wm-text {{
    font-family: "Cormorant Garamond", Georgia, serif;
    font-weight: 500;
    letter-spacing: 0.8px;
    white-space: nowrap;
  }}
  .overlay-svg {{
    position: absolute;
    inset: 0;
    pointer-events: none;
    z-index: 18;
  }}
  .callout-wrap {{
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    height: 100%;
  }}
  .callout-wrap.left {{
    justify-content: flex-start;
  }}
  .callout-pill {{
    display: inline-block;
    padding: 6px 18px;
    border-radius: 999px;
    border: 2px solid;
    background: {callout_bg};
    font-family: "Cormorant Garamond", Georgia, serif;
    font-style: italic;
    font-weight: 700;
    font-size: 24px;
    letter-spacing: 0.5px;
    box-shadow: 0 4px 12px rgba(28, 26, 24, 0.22);
    white-space: nowrap;
  }}
</style>
</head>
<body>
  <div class="canvas">
    <img class="bg-img" src="{img_uri}" />
    {vineta_html}
    {grad_top_html}
    {grad_bottom_html}
    {build_diptico_html(diptico, sin_espiral=sin_espiral, default_fuente=default_fuente)}
    {build_escena_html(escena, sin_espiral=sin_espiral, default_fuente=default_fuente)}
    {build_senalamientos_html(receta.get("senalamientos") or receta.get("senalar"), width, height)}
    {build_pie_html(pie, margen_izq=margen_izq, margen_der=margen_der, default_fuente=default_fuente)}
    {build_watermark_html(receta.get("marca_de_agua"), base_dir, margen_izq=margen_izq, margen_der=margen_der, default_fuente=default_fuente)}
  </div>
</body>
</html>"""


def build_grid_html(img_path: str, width: int, height: int) -> str:
    img_uri = file_to_data_uri(img_path)
    lines: list[str] = []
    for p in range(10, 100, 10):
        x = (p / 100.0) * width
        y = (p / 100.0) * height
        if p == 50:
            y_line = f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" stroke="rgba(184,37,42,0.9)" stroke-width="3" stroke-dasharray="12 8" />'
            y_label = f'<text x="14" y="{y - 8:.1f}" fill="#FFD43B" stroke="#000000" stroke-width="5" paint-order="stroke" font-size="22" font-weight="bold" font-family="monospace">50 (DIVISIÓN)</text>'
        else:
            y_line = f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" stroke="rgba(0,220,255,0.65)" stroke-width="2" />'
            y_label = f'<text x="14" y="{y - 6:.1f}" fill="#00F5FF" stroke="#000000" stroke-width="4" paint-order="stroke" font-size="22" font-weight="bold" font-family="monospace">{p}</text>'

        lines.extend(
            [
                f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{height}" stroke="rgba(0,220,255,0.65)" stroke-width="2" />',
                f'<text x="{x + 6:.1f}" y="28" fill="#00F5FF" stroke="#000000" stroke-width="4" paint-order="stroke" font-size="22" font-weight="bold" font-family="monospace">{p}</text>',
                y_line,
                y_label,
            ]
        )
    return f"""<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8" /></head>
<body style="margin:0;width:{width}px;height:{height}px;overflow:hidden;position:relative;background:#F2ECE1;">
  <img src="{img_uri}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;" />
  <svg viewBox="0 0 {width} {height}" width="{width}" height="{height}" style="position:absolute;inset:0;">
    {"".join(lines)}
  </svg>
</body></html>"""


@functools.lru_cache(maxsize=1)
def find_browser() -> str:
    env_path = os.environ.get("CHROME_PATH") or os.environ.get("BROWSER_PATH")
    if env_path and Path(env_path).exists():
        return env_path

    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\Application\msedge.exe"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
        shutil.which("chrome") or "",
        shutil.which("msedge") or "",
    ]
    for path_str in candidates:
        if path_str and Path(path_str).exists():
            return path_str

    raise RuntimeError(
        "No se encontro Google Chrome ni Microsoft Edge. "
        "Define la variable de entorno CHROME_PATH apuntando al ejecutable."
    )


def _load_ui_font(size: int = 22):
    if ImageFont is None:
        return None
    for font_path in (
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\seguisb.ttf",
    ):
        if Path(font_path).exists():
            try:
                return ImageFont.truetype(font_path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def render_grid_fast(img_path: str, output_path: str, width: int, height: int) -> None:
    """Genera la cuadricula 0-100 directamente con Pillow sin abrir Chrome."""
    t0 = time.perf_counter()
    abs_in = resolve_input_path(img_path)
    if not abs_in.exists():
        raise FileNotFoundError(f"No se encontro el archivo: {abs_in}")

    abs_out = Path(output_path).resolve()
    abs_out.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(abs_in) as src:
        base = ImageOps.fit(
            src.convert("RGB"),
            (width, height),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.5),
        ).convert("RGBA")

    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = _load_ui_font(22)

    cyan_line = (0, 220, 255, 175)
    cyan_text = (0, 245, 255, 255)
    red_line = (184, 37, 42, 235)
    gold_text = (255, 212, 59, 255)
    black_stroke = (0, 0, 0, 255)

    for p in range(10, 100, 10):
        x = int(round((p / 100.0) * width))
        y = int(round((p / 100.0) * height))

        # Linea vertical y etiqueta superior
        draw.line([(x, 0), (x, height)], fill=cyan_line, width=2)
        draw.text(
            (x + 6, 8),
            str(p),
            font=font,
            fill=cyan_text,
            stroke_width=3,
            stroke_fill=black_stroke,
        )

        # Linea horizontal y etiqueta izquierda
        if p == 50:
            dash_x = 0
            while dash_x < width:
                draw.line(
                    [(dash_x, y), (min(width, dash_x + 14), y)],
                    fill=red_line,
                    width=3,
                )
                dash_x += 22
            draw.text(
                (14, y - 30),
                "50 (DIVISIÓN)",
                font=font,
                fill=gold_text,
                stroke_width=4,
                stroke_fill=black_stroke,
            )
        else:
            draw.line([(0, y), (width, y)], fill=cyan_line, width=2)
            draw.text(
                (14, y - 28),
                str(p),
                font=font,
                fill=cyan_text,
                stroke_width=3,
                stroke_fill=black_stroke,
            )

    composed = Image.alpha_composite(base, overlay).convert("RGB")
    if abs_out.suffix.lower() in (".jpg", ".jpeg"):
        composed.save(abs_out, format="JPEG", quality=82, optimize=True)
    else:
        composed.save(abs_out, format="PNG", optimize=True)

    elapsed = time.perf_counter() - t0
    size_kb = abs_out.stat().st_size / 1024.0
    print(f"OK -> {abs_out} ({width}x{height}, {size_kb:.0f} KB) en {elapsed:.2f}s")


def build_qa_sheet(image_paths: list[Path], out_path: Path) -> None:
    """Compone todas las laminas generadas en una sola hoja de contacto ligera para QA."""
    if Image is None or not image_paths:
        return

    abs_out = out_path.resolve()
    abs_out.parent.mkdir(parents=True, exist_ok=True)

    cols = min(3, len(image_paths))
    rows = (len(image_paths) + cols - 1) // cols
    thumb_w = 480
    pad = 22
    header_h = 34

    thumbs: list[tuple[str, Image.Image]] = []
    max_thumb_h = 0
    for path in image_paths:
        with Image.open(path) as im:
            rgb = im.convert("RGB")
            sw, sh = rgb.size
            th = max(1, int(round(thumb_w * (sh / sw))))
            resized = rgb.resize((thumb_w, th), Image.Resampling.LANCZOS)
            thumbs.append((path.name, resized))
            max_thumb_h = max(max_thumb_h, th)

    cell_w = thumb_w
    cell_h = header_h + max_thumb_h
    sheet_w = pad + cols * (cell_w + pad)
    sheet_h = pad + rows * (cell_h + pad)

    sheet = Image.new("RGB", (sheet_w, sheet_h), (242, 236, 225))
    draw = ImageDraw.Draw(sheet)
    font = _load_ui_font(18)

    for idx, (label, thumb) in enumerate(thumbs):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * (cell_w + pad)
        y0 = pad + r * (cell_h + pad)

        draw.text((x0 + 2, y0 + 6), label, font=font, fill=(28, 26, 24))
        img_y = y0 + header_h
        sheet.paste(thumb, (x0, img_y))
        draw.rectangle(
            [x0 - 1, img_y - 1, x0 + thumb.width, img_y + thumb.height],
            outline=(180, 172, 158),
            width=1,
        )

    sheet.save(abs_out, format="JPEG", quality=85, optimize=True)
    size_kb = abs_out.stat().st_size / 1024.0
    print(f"QA Sheet -> {abs_out} ({sheet_w}x{sheet_h}, {size_kb:.0f} KB)")


CHROME_DELTA_CACHE = Path(tempfile.gettempdir()) / "ig_render_chrome_delta.json"


def _get_chrome_delta() -> tuple[int, int]:
    try:
        if CHROME_DELTA_CACHE.exists():
            data = json.loads(CHROME_DELTA_CACHE.read_text(encoding="utf-8"))
            dw = int(data.get("delta_w", 0))
            dh = int(data.get("delta_h", 0))
            if 0 <= dw <= 200 and 0 <= dh <= 200:
                return dw, dh
    except Exception:
        pass
    return 0, 0


def _save_chrome_delta(delta_w: int, delta_h: int) -> None:
    try:
        CHROME_DELTA_CACHE.write_text(
            json.dumps({"delta_w": int(delta_w), "delta_h": int(delta_h)}),
            encoding="utf-8",
        )
    except Exception:
        pass


def _run_headless_screenshot(
    browser: str,
    html_uri: str,
    output_path: Path,
    win_w: int,
    win_h: int,
    profile_dir: Path,
) -> subprocess.CompletedProcess[str]:
    cmd = [
        browser,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=150",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        f"--user-data-dir={profile_dir}",
        f"--window-size={win_w},{win_h}",
        f"--screenshot={output_path}",
        html_uri,
    ]
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def render_html_to_png(
    html_content: str, output_path: str, width: int, height: int, quiet: bool = False
) -> tuple[Path, int, int, float]:
    t0 = time.perf_counter()
    abs_out = Path(output_path).resolve()
    abs_out.parent.mkdir(parents=True, exist_ok=True)
    browser = find_browser()
    cached_dw, cached_dh = _get_chrome_delta()

    with tempfile.TemporaryDirectory(prefix="ig_render_") as tmp:
        tmp_dir = Path(tmp)
        html_file = tmp_dir / "render.html"
        profile_dir = tmp_dir / "profile"
        html_file.write_text(html_content, encoding="utf-8")
        html_uri = html_file.as_uri()

        win_w = width + cached_dw
        win_h = height + cached_dh
        proc = _run_headless_screenshot(
            browser, html_uri, abs_out, win_w, win_h, profile_dir
        )
        if not abs_out.exists():
            raise RuntimeError(
                f"El navegador no genero el PNG (exit={proc.returncode}).\n"
                f"STDERR: {proc.stderr.strip()[:500]}"
            )

        if Image is not None:
            with Image.open(abs_out) as img:
                actual_w, actual_h = img.size
            if (actual_w, actual_h) != (width, height):
                new_dw = win_w - actual_w
                new_dh = win_h - actual_h
                if new_dw >= 0 and new_dh >= 0:
                    proc2 = _run_headless_screenshot(
                        browser,
                        html_uri,
                        abs_out,
                        width + new_dw,
                        height + new_dh,
                        profile_dir,
                    )
                    if not abs_out.exists():
                        raise RuntimeError(
                            f"Error al ajustar dimensiones del PNG (exit={proc2.returncode}).\n"
                            f"STDERR: {proc2.stderr.strip()[:500]}"
                        )
                    with Image.open(abs_out) as adj_img:
                        if adj_img.size == (width, height):
                            _save_chrome_delta(new_dw, new_dh)
            with Image.open(abs_out) as final_img:
                final_w, final_h = final_img.size
        else:
            final_w, final_h = width, height

    elapsed = time.perf_counter() - t0
    if not quiet:
        print(f"OK -> {abs_out} ({final_w}x{final_h}) en {elapsed:.2f}s")
    return abs_out, final_w, final_h, elapsed


def _expand_batch_paths(raw_args: list[str]) -> list[Path]:
    expanded: list[Path] = []
    seen: set[Path] = set()
    for pattern in raw_args:
        matches = sorted(glob.glob(pattern))
        candidates = [Path(m) for m in matches] if matches else [Path(pattern)]
        for c in candidates:
            resolved = c.resolve()
            if resolved not in seen:
                seen.add(resolved)
                expanded.append(resolved)
    return expanded


def _render_recipe_file(receta_path: Path, quiet: bool = False) -> tuple[Path, int, int, float]:
    if not receta_path.exists():
        raise FileNotFoundError(f"No se encontro la receta: {receta_path}")
    receta = json.loads(receta_path.read_text(encoding="utf-8"))
    width, height = parse_formato(receta.get("formato", "4:5"))
    html_content = build_html(receta, width, height, base_dir=receta_path.parent)
    return render_html_to_png(html_content, receta["salida"], width, height, quiet=quiet)


def run_batch(receta_paths: list[Path], qa_sheet: str | None, workers: int) -> int:
    t0 = time.perf_counter()
    max_workers = max(1, min(workers, len(receta_paths)))
    results: list[tuple[Path, int, int, float] | None] = [None] * len(receta_paths)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
        future_map = {
            pool.submit(_render_recipe_file, rp, True): idx
            for idx, rp in enumerate(receta_paths)
        }
        for future in concurrent.futures.as_completed(future_map):
            idx = future_map[future]
            results[idx] = future.result()

    rendered_paths: list[Path] = []
    for item in results:
        assert item is not None
        out_path, w, h, elapsed = item
        rendered_paths.append(out_path)
        print(f"OK -> {out_path} ({w}x{h}) en {elapsed:.2f}s")

    total_elapsed = time.perf_counter() - t0
    print(f"Lote completado: {len(rendered_paths)} imagenes en {total_elapsed:.2f}s")

    if qa_sheet:
        build_qa_sheet(rendered_paths, Path(qa_sheet))

    return 0


def _run_env_check() -> int:
    print(f"Python: {sys.version.split()[0]} -> OK")
    if Image is None:
        print("Pillow: NO INSTALADO (ejecuta: pip install pillow)", file=sys.stderr)
        return 1
    print("Pillow: OK")
    browser = find_browser()
    print(f"Navegador headless: {browser} -> OK")
    assets_dir = PROJECT_ROOT / "assets"
    fonts = [d.name for d in assets_dir.iterdir() if d.is_dir()] if assets_dir.exists() else []
    print(f"Fuentes en assets/: {fonts}")
    print("CHECK OK: Motor listo para renderizar.")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print((__doc__ or "").strip())
        print("\nOpciones adicionales:")
        print("  --check   Verifica Python, Pillow, navegador headless y fuentes en assets/")
        print("  --help    Muestra esta ayuda")
        return 0 if argv else 1

    if argv[0] == "--check":
        return _run_env_check()

    if argv[0] == "--grid":
        if len(argv) < 2:
            print("Falta la ruta de la imagen para --grid.", file=sys.stderr)
            return 1
        img_path = argv[1]
        formato = argv[2] if len(argv) >= 3 else "4:5"
        out_path = (
            argv[3]
            if len(argv) >= 4
            else str(Path("imagenes_salientes") / "_grid_preview.jpg")
        )
        width, height = parse_formato(formato)
        if Image is not None:
            render_grid_fast(img_path, out_path, width, height)
        else:
            html_content = build_grid_html(img_path, width, height)
            render_html_to_png(html_content, out_path, width, height)
        return 0

    if argv[0] == "--batch":
        raw_recipes: list[str] = []
        qa_sheet: str | None = None
        workers = 4
        i = 1
        while i < len(argv):
            tok = argv[i]
            if tok == "--qa-sheet":
                if i + 1 >= len(argv):
                    print("Falta la ruta despues de --qa-sheet.", file=sys.stderr)
                    return 1
                qa_sheet = argv[i + 1]
                i += 2
            elif tok == "--workers":
                if i + 1 >= len(argv):
                    print("Falta el numero despues de --workers.", file=sys.stderr)
                    return 1
                workers = int(argv[i + 1])
                i += 2
            else:
                raw_recipes.append(tok)
                i += 1

        if not raw_recipes:
            print("Faltan recetas JSON para --batch.", file=sys.stderr)
            return 1

        receta_paths = _expand_batch_paths(raw_recipes)
        missing = [p for p in receta_paths if not p.exists()]
        if missing:
            print(f"No se encontro la receta: {missing[0]}", file=sys.stderr)
            return 1
        return run_batch(receta_paths, qa_sheet=qa_sheet, workers=workers)

    _render_recipe_file(Path(argv[0]).resolve(), quiet=False)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"Error al renderizar: {exc}", file=sys.stderr)
        raise SystemExit(1)
