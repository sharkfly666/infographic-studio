"""Core Programmatic SVG Infographic Engine for Infographic Studio.

Zero-dependency (Python 3 stdlib only) vector rendering SDK locked to
`design_tokens.py`. Guarantees pixel-level style consistency across every
archetype:
  1. Layered Architecture (Actors + Horizontal Layers + Vertical Pillar + Dark Footer)
  2. Module / Capability Matrix (Adaptive Weighted Grid + Sub-groups + Flow Chips)
  3. Executive Panorama (KPI Strip + Gradient Column Lists + Stacked Bar Chart)
  4. Swimlane Process Flows (Tinted Lanes + Connected Step Cards + Colored Arrows)
  5. Governance / Defense-in-Depth Stack + Quick-Lookup Rule / Boundary Cards
  6. Roadmap / Milestone Timeline (Phases + Tracks + Deliverable Bars + Diamonds)
  7. Comparison / Evaluation Matrix & Styled Data Tables (with inline heatbars)
  8. Data & Effort Dashboards (Stacked Bar, Horizontal Bar Ranking, Donut Ring)
  9. System Topology & Integration Flows (Zones + Straight/Elbow/Bezier Labeled Arrows)
 10. Arbitrary Hybrid One-Pager Composition via FlowCursor & Grid helpers
"""

from __future__ import annotations

import html
import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

from design_tokens import (
    ARROW_MARKERS,
    BANNER_GRADIENTS,
    DOMAIN_ACCENTS,
    FONT_FAMILY,
    FONT_MONO,
    LAYER_THEMES,
    LAYOUT,
    SEMANTIC_STYLES,
    SURFACES,
    SWIMLANE_THEMES,
    TEXT,
    THEMES,
    TYPE_SCALE,
    DomainSurface,
    LayerTheme,
    SemanticStyle,
    resolve_domain_surface,
    resolve_layer_theme,
    resolve_semantic,
)
from diagram_engines import DiagramEnginesMixin
from icon_library import TECH_LOGOS, UI_ICONS, resolve_visual_mark


# ---------------------------------------------------------------------------
# Text Measurement & Wrapping Utilities (Calibrated for PingFang SC / YaHei)
# ---------------------------------------------------------------------------
def _char_width_factor(ch: str) -> float:
    code = ord(ch)
    # CJK Ideographs, full-width punctuation, Hiragana/Katakana
    if (
        0x2E80 <= code <= 0x9FFF
        or 0xF900 <= code <= 0xFAFF
        or 0xFE30 <= code <= 0xFE4F
        or 0xFF00 <= code <= 0xFFEF
        or 0x3000 <= code <= 0x303F
    ):
        return 1.02
    if ch in " \t":
        return 0.30
    if ch in "ilI1.,:;|!'`·":
        return 0.34
    if ch in "()[]{}/-–—":
        return 0.40
    if ch in "WM@#%&→←↔":
        return 0.88
    if "A" <= ch <= "Z":
        return 0.67
    if "0" <= ch <= "9":
        return 0.58
    if "a" <= ch <= "z":
        return 0.54
    return 0.65


def measure_text(text: str, font_size: float = 12.0, font_weight: int = 400) -> float:
    """Estimate rendered pixel width of mixed CJK + ASCII string."""
    if not text:
        return 0.0
    weight_boost = 1.035 if font_weight >= 700 else (1.015 if font_weight >= 600 else 1.0)
    return sum(_char_width_factor(ch) for ch in text) * font_size * weight_boost


def truncate_text(
    text: str, max_width: float, font_size: float = 12.0, font_weight: int = 400
) -> str:
    """Truncate text with ellipsis if it exceeds max_width."""
    if measure_text(text, font_size, font_weight) <= max_width:
        return text
    ell = "…"
    ell_w = measure_text(ell, font_size, font_weight)
    acc = 0.0
    out: List[str] = []
    weight_boost = 1.035 if font_weight >= 700 else (1.015 if font_weight >= 600 else 1.0)
    for ch in text:
        cw = _char_width_factor(ch) * font_size * weight_boost
        if acc + cw + ell_w > max_width:
            break
        out.append(ch)
        acc += cw
    return "".join(out).rstrip() + ell


def wrap_text(
    text: str,
    max_width: float,
    font_size: float = 12.0,
    font_weight: int = 400,
    max_lines: Optional[int] = None,
) -> List[str]:
    """Wrap mixed CJK/English text cleanly without overflowing max_width."""
    if not text:
        return []
    paragraphs = text.split("\n")
    lines: List[str] = []
    weight_boost = 1.035 if font_weight >= 700 else (1.015 if font_weight >= 600 else 1.0)

    for para in paragraphs:
        if not para:
            lines.append("")
            continue
        cur: List[str] = []
        cur_w = 0.0
        i = 0
        n = len(para)
        while i < n:
            ch = para[i]
            # Keep ASCII words together when reasonable
            if ch.isascii() and (ch.isalnum() or ch in "_.-/"):
                j = i + 1
                while j < n and para[j].isascii() and (para[j].isalnum() or para[j] in "_.-/"):
                    j += 1
                token = para[i:j]
                tw = sum(_char_width_factor(c) for c in token) * font_size * weight_boost
                if cur and cur_w + tw > max_width:
                    lines.append("".join(cur).rstrip())
                    cur = []
                    cur_w = 0.0
                if tw > max_width:
                    # Break very long ASCII token char-by-char
                    for c in token:
                        cw = _char_width_factor(c) * font_size * weight_boost
                        if cur and cur_w + cw > max_width:
                            lines.append("".join(cur).rstrip())
                            cur = [c]
                            cur_w = cw
                        else:
                            cur.append(c)
                            cur_w += cw
                else:
                    cur.append(token)
                    cur_w += tw
                i = j
            else:
                cw = _char_width_factor(ch) * font_size * weight_boost
                if cur and cur_w + cw > max_width:
                    lines.append("".join(cur).rstrip())
                    cur = [] if ch == " " else [ch]
                    cur_w = 0.0 if ch == " " else cw
                else:
                    if not (not cur and ch == " "):
                        cur.append(ch)
                        cur_w += cw
                i += 1
        if cur:
            lines.append("".join(cur).rstrip())

    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = truncate_text(lines[-1], max_width, font_size, font_weight)
    return lines


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """SVG path for a rectangle rounded ONLY on its top-left & top-right corners."""
    r = min(r, w / 2.0, h)
    return (
        f"M {fmt(x + r)},{fmt(y)} "
        f"H {fmt(x + w - r)} "
        f"Q {fmt(x + w)},{fmt(y)} {fmt(x + w)},{fmt(y + r)} "
        f"V {fmt(y + h)} "
        f"H {fmt(x)} "
        f"V {fmt(y + r)} "
        f"Q {fmt(x)},{fmt(y)} {fmt(x + r)},{fmt(y)} Z"
    )


def left_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """SVG path for a rectangle rounded ONLY on its left corners."""
    r = min(r, w, h / 2.0)
    return (
        f"M {fmt(x + r)},{fmt(y)} "
        f"H {fmt(x + w)} "
        f"V {fmt(y + h)} "
        f"H {fmt(x + r)} "
        f"Q {fmt(x)},{fmt(y + h)} {fmt(x)},{fmt(y + h - r)} "
        f"V {fmt(y + r)} "
        f"Q {fmt(x)},{fmt(y)} {fmt(x + r)},{fmt(y)} Z"
    )


def nice_axis_max(max_val: float, tick_count: int = 4) -> Tuple[float, float]:
    """Compute a clean ceiling & step for chart axes."""
    if max_val <= 0:
        return float(tick_count), 1.0
    raw_step = max_val / tick_count
    mag = 10 ** math.floor(math.log10(raw_step))
    norm = raw_step / mag
    for cand in (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0):
        if norm <= cand:
            step = cand * mag
            break
    else:
        step = 10.0 * mag
    top = math.ceil(max_val / step) * step
    return top, step


# Backward-compatible icon registry alias (full library in icon_library.py)
ICON_PATHS: Dict[str, List[str]] = UI_ICONS


# ---------------------------------------------------------------------------
# Series Registry (Guarantees Cross-Diagram Color & ID Consistency!)
# ---------------------------------------------------------------------------
class SeriesRegistry:
    """Locks domain/subsystem codes -> colors & names across a multi-diagram suite."""

    def __init__(self, path: Optional[Union[str, Path]] = None):
        self.path = Path(path) if path else None
        self.domains: Dict[str, Dict[str, str]] = {}
        self.status_labels: Dict[str, str] = {
            k: v.default_label for k, v in SEMANTIC_STYLES.items()
        }
        self.theme: str = "executive-navy"
        if self.path and self.path.exists():
            data = json.loads(self.path.read_text(encoding="utf-8"))
            self.domains = data.get("domains", {})
            self.status_labels.update(data.get("status_labels", {}))
            self.theme = data.get("theme", self.theme)

    def register_domain(
        self, code: str, name: str = "", color: Optional[str] = None
    ) -> str:
        """Bind a domain/subsystem code to a deterministic accent color."""
        if code in self.domains:
            if name and not self.domains[code].get("name"):
                self.domains[code]["name"] = name
            return self.domains[code]["color"]
        if color is None:
            color = DOMAIN_ACCENTS[len(self.domains) % len(DOMAIN_ACCENTS)]
        self.domains[code] = {"name": name or code, "color": color}
        return color

    def color_for(self, code: str) -> str:
        return self.register_domain(code)

    def save(self, path: Optional[Union[str, Path]] = None) -> None:
        target = Path(path) if path else self.path
        if not target:
            raise ValueError("Provide a path to save SeriesRegistry.")
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "theme": self.theme,
            "status_labels": self.status_labels,
            "domains": self.domains,
        }
        target.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )


# ---------------------------------------------------------------------------
# Main Canvas & Component Engine
# ---------------------------------------------------------------------------
class InfographicCanvas(DiagramEnginesMixin):
    """Programmatic vector canvas locked to Infographic Studio design tokens."""

    def __init__(
        self,
        width: int = LAYOUT["width_standard"],
        height: int = 1000,
        theme: str = "executive-navy",
        registry: Optional[SeriesRegistry] = None,
    ):
        self.width = int(width)
        self.height = int(height)
        self.theme_name = theme if theme in THEMES else "executive-navy"
        self.theme = THEMES[self.theme_name]
        self.registry = registry or SeriesRegistry()
        self.elements: List[str] = []
        self.extra_defs: List[str] = []
        self.cursor_y: float = float(LAYOUT["pad_top"])
        self.pad_x: float = float(LAYOUT["pad_x"])
        self.content_w: float = float(self.width - 2 * LAYOUT["pad_x"])
        self._max_y: float = 0.0
        self._layer_bands: List[Tuple[float, float, float, float, str]] = []

    # --- Low-level primitives ------------------------------------------------
    def _track_y(self, y: float) -> None:
        if y > self._max_y:
            self._max_y = y

    def raw(self, svg_snippet: str) -> None:
        self.elements.append(svg_snippet)

    def add_def(self, def_snippet: str) -> None:
        self.extra_defs.append(def_snippet)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str = "#FFFFFF",
        stroke: Optional[str] = None,
        stroke_width: float = 1.0,
        rx: float = 0.0,
        fill_opacity: Optional[float] = None,
        stroke_opacity: Optional[float] = None,
        stroke_dasharray: Optional[str] = None,
        shadow: bool = False,
    ) -> None:
        attrs = [
            f'x="{fmt(x)}"',
            f'y="{fmt(y)}"',
            f'width="{fmt(w)}"',
            f'height="{fmt(h)}"',
        ]
        if rx > 0:
            attrs.append(f'rx="{fmt(rx)}"')
        attrs.append(f'fill="{fill}"')
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fmt(fill_opacity)}"')
        if stroke:
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{fmt(stroke_width)}"')
        if stroke_opacity is not None:
            attrs.append(f'stroke-opacity="{fmt(stroke_opacity)}"')
        if stroke_dasharray:
            attrs.append(f'stroke-dasharray="{stroke_dasharray}"')
        if shadow:
            attrs.append('filter="url(#cardShadow)"')
        self.elements.append(f'<rect {" ".join(attrs)}/>')
        self._track_y(y + h)

    def path(
        self,
        d: str,
        fill: str = "none",
        stroke: Optional[str] = None,
        stroke_width: float = 1.0,
        fill_opacity: Optional[float] = None,
        stroke_dasharray: Optional[str] = None,
        marker_end: Optional[str] = None,
        marker_start: Optional[str] = None,
    ) -> None:
        attrs = [f'd="{d}"', f'fill="{fill}"']
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fmt(fill_opacity)}"')
        if stroke:
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{fmt(stroke_width)}"')
        if stroke_dasharray:
            attrs.append(f'stroke-dasharray="{stroke_dasharray}"')
        if marker_start:
            attrs.append(f'marker-start="url(#{marker_start})"')
        if marker_end:
            attrs.append(f'marker-end="url(#{marker_end})"')
        self.elements.append(f'<path {" ".join(attrs)}/>')

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str = SURFACES["divider"],
        stroke_width: float = 1.0,
        stroke_dasharray: Optional[str] = None,
        marker_end: Optional[str] = None,
        marker_start: Optional[str] = None,
    ) -> None:
        attrs = [
            f'x1="{fmt(x1)}"',
            f'y1="{fmt(y1)}"',
            f'x2="{fmt(x2)}"',
            f'y2="{fmt(y2)}"',
            f'stroke="{stroke}"',
            f'stroke-width="{fmt(stroke_width)}"',
        ]
        if stroke_dasharray:
            attrs.append(f'stroke-dasharray="{stroke_dasharray}"')
        if marker_start:
            attrs.append(f'marker-start="url(#{marker_start})"')
        if marker_end:
            attrs.append(f'marker-end="url(#{marker_end})"')
        self.elements.append(f'<line {" ".join(attrs)}/>')
        self._track_y(max(y1, y2))

    def circle(
        self,
        cx: float,
        cy: float,
        r: float,
        fill: str,
        stroke: Optional[str] = None,
        stroke_width: float = 1.0,
    ) -> None:
        attrs = [f'cx="{fmt(cx)}"', f'cy="{fmt(cy)}"', f'r="{fmt(r)}"', f'fill="{fill}"']
        if stroke:
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{fmt(stroke_width)}"')
        self.elements.append(f'<circle {" ".join(attrs)}/>')
        self._track_y(cy + r)

    def text(
        self,
        x: float,
        y: float,
        content: str,
        size: float = 12.0,
        weight: int = 400,
        fill: str = TEXT["primary"],
        anchor: str = "start",
        opacity: Optional[float] = None,
        mono: bool = False,
        max_width: Optional[float] = None,
    ) -> None:
        txt = str(content)
        if max_width is not None:
            txt = truncate_text(txt, max_width, size, weight)
        ff = FONT_MONO if mono else FONT_FAMILY
        attrs = [
            f'x="{fmt(x)}"',
            f'y="{fmt(y)}"',
            f'fill="{fill}"',
            f'font-family="{ff}"',
            f'font-size="{fmt(size)}"',
        ]
        if weight != 400:
            attrs.append(f'font-weight="{weight}"')
        if anchor != "start":
            attrs.append(f'text-anchor="{anchor}"')
        if opacity is not None:
            attrs.append(f'fill-opacity="{fmt(opacity)}"')
        self.elements.append(f'<text {" ".join(attrs)}>{esc(txt)}</text>')
        self._track_y(y + 4)

    def text_wrapped(
        self,
        x: float,
        y: float,
        content: str,
        max_width: float,
        size: float = 11.5,
        weight: int = 400,
        fill: str = TEXT["muted"],
        line_height: Optional[float] = None,
        anchor: str = "start",
        max_lines: Optional[int] = None,
    ) -> float:
        """Draw multi-line wrapped text and return bottom Y coordinate."""
        lh = line_height if line_height is not None else round(size * 1.48, 2)
        lines = wrap_text(content, max_width, size, weight, max_lines=max_lines)
        cur_y = y
        for ln in lines:
            self.text(x, cur_y, ln, size=size, weight=weight, fill=fill, anchor=anchor)
            cur_y += lh
        return cur_y

    def draw_logo(
        self,
        name: str,
        x: float,
        y: float,
        size: float = 16.0,
    ) -> bool:
        """Render an official multi-color vector tech stack / platform logo from TECH_LOGOS."""
        resolved = resolve_visual_mark(f"logo:{name}") or resolve_visual_mark(name)
        if not resolved or resolved[0] != "logo":
            return False
        key = resolved[1]
        shapes = TECH_LOGOS.get(key)
        if not shapes:
            return False
        scale = size / 24.0
        inner = "".join(shapes)
        self.elements.append(
            f'<g data-logo="{esc(key)}" transform="translate({fmt(x)},{fmt(y)}) scale({fmt(scale)})">{inner}</g>'
        )
        self._track_y(y + size)
        return True

    def draw_icon(
        self,
        name: str,
        x: float,
        y: float,
        size: float = 16.0,
        color: str = TEXT["navy"],
        stroke_width: float = 1.6,
    ) -> bool:
        """Render a crisp geometric icon (UI_ICONS) or official brand logo (TECH_LOGOS)."""
        resolved = resolve_visual_mark(name)
        if not resolved:
            return False
        kind, key = resolved
        if kind == "logo":
            return self.draw_logo(key, x, y, size=size)
        shapes = UI_ICONS.get(key)
        if not shapes:
            return False
        scale = size / 16.0
        inner = "".join(s.replace("currentColor", color) for s in shapes)
        self.elements.append(
            f'<g data-icon="{esc(key)}" transform="translate({fmt(x)},{fmt(y)}) scale({fmt(scale)})" '
            f'fill="none" stroke="{color}" stroke-width="{fmt(stroke_width)}" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</g>'
        )
        self._track_y(y + size)
        return True

    def _find_layer_theme(self, x: float, y: float) -> Optional[str]:
        """Return enclosing layer band theme key if `(x, y)` sits inside a drawn layer band."""
        for bx1, by1, bx2, by2, th_key in reversed(self._layer_bands):
            if bx1 <= x <= bx2 and by1 <= y <= by2:
                return th_key
        return None

    # --- Master Layout Helpers -----------------------------------------------
    def advance(self, delta: float) -> float:
        self.cursor_y += delta
        return self.cursor_y

    def set_y(self, y: float) -> None:
        self.cursor_y = y

    def col_rects(
        self,
        ratios: Sequence[float],
        gap: float = LAYOUT["card_gap"],
        x: Optional[float] = None,
        width: Optional[float] = None,
    ) -> List[Tuple[float, float]]:
        """Split a horizontal span into [(col_x, col_w), ...] by weight ratios."""
        x0 = self.pad_x if x is None else x
        total_w = self.content_w if width is None else width
        n = len(ratios)
        usable = total_w - gap * (n - 1)
        s = float(sum(ratios))
        out: List[Tuple[float, float]] = []
        cx = x0
        for i, r in enumerate(ratios):
            w = usable * (r / s) if i < n - 1 else (x0 + total_w - cx)
            out.append((cx, w))
            cx += w + gap
        return out

    # --- 1. Master Header Banner ---------------------------------------------
    def draw_header(
        self,
        title: str,
        subtitle: str = "",
        badges: Optional[Sequence[Dict[str, Any]]] = None,
        counters: Optional[Sequence[Dict[str, Any]]] = None,
        height: float = LAYOUT["header_h"],
    ) -> float:
        """Draw the signature executive navy gradient top header banner.

        - `badges`: glass-style translucent pills on right, e.g.
          [{"text": "9 大子系统", "color": "#3B82F6"}, {"text": "4 横 + 1 纵", "color": "#0EA5E9"}]
        - `counters`: optional solid summary count chips on right, e.g.
          [{"text": "P0 12", "status": "rose"}, {"text": "P1 18", "status": "amber"}]
        """
        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        self.rect(
            x, y, w, height, fill="url(#hdrGrad)", rx=LAYOUT["header_rx"], shadow=True
        )

        # Compute right-side reserved width for badges/counters so title never collides
        right_edge = x + w - 22
        reserved_right = 0.0

        if counters:
            rx_cursor = right_edge
            for item in reversed(counters):
                st = resolve_semantic(item.get("status", "baseline"))
                lbl = str(item["text"])
                bw = max(64.0, measure_text(lbl, 12.0, 700) + 22.0)
                bx = rx_cursor - bw
                by = y + (height - 30.0) / 2.0
                self.rect(bx, by, bw, 30.0, fill=st.fill, stroke=st.stroke, stroke_width=1.2, rx=6)
                self.text(bx + bw / 2.0, by + 19.5, lbl, size=12.0, weight=700, fill=st.text, anchor="middle")
                rx_cursor = bx - 8.0
            reserved_right = (right_edge - rx_cursor) + 16.0

        elif badges:
            rx_cursor = right_edge
            for item in reversed(badges):
                lbl = str(item["text"])
                col = item.get("color", "#3B82F6")
                bw = max(84.0, measure_text(lbl, 12.5, 600) + 28.0)
                bx = rx_cursor - bw
                by = y + (height - 32.0) / 2.0
                self.rect(
                    bx, by, bw, 32.0,
                    fill=col, fill_opacity=0.22,
                    stroke=col, stroke_width=1.2,
                    rx=16,
                )
                self.text(bx + bw / 2.0, by + 20.5, lbl, size=12.5, weight=600, fill="#FFFFFF", anchor="middle")
                rx_cursor = bx - 10.0
            reserved_right = (right_edge - rx_cursor) + 16.0

        title_max_w = w - 48.0 - reserved_right
        if subtitle:
            self.text(x + 24, y + 34, title, size=24.0, weight=700, fill="#FFFFFF", max_width=title_max_w)
            self.text(x + 24, y + 59, subtitle, size=13.0, weight=400, fill=TEXT["on_dark_sub"], max_width=title_max_w)
        else:
            self.text(x + 24, y + height / 2.0 + 8, title, size=24.0, weight=700, fill="#FFFFFF", max_width=title_max_w)

        self.cursor_y = y + height + LAYOUT["section_gap"]
        return self.cursor_y

    # --- 2. Footers ----------------------------------------------------------
    def draw_dark_footer(
        self,
        title: str,
        body: str = "",
        legend: Optional[Sequence[Union[str, Tuple[str, str]]]] = None,
        legend_label: str = "图例：",
        height: float = 72.0,
        tech_items: Optional[Sequence[Union[str, Dict[str, Any]]]] = None,
    ) -> float:
        """Draw dark slate bottom infrastructure/notes bar with optional custom legend or tech-logo chips.

        Pass `legend=None` (default) for pure structural diagrams with no status legend.
        Pass `tech_items=[{"label": "Kubernetes", "logo": "kubernetes"}, ...]` to render
        crisp dark-mode official tech stack chips inside the infrastructure bar.
        """
        x = self.pad_x
        y = max(self.cursor_y, self._max_y + LAYOUT["section_gap"]) if self._max_y > 0 else self.cursor_y
        w = self.content_w
        if tech_items and body:
            height = max(height, 102.0)
        elif tech_items:
            height = max(height, 78.0)
        self.rect(x, y, w, height, fill=SURFACES["dark_footer"], rx=10, shadow=True)

        reserved_right = 0.0
        if legend:
            rx_cursor = x + w - 20
            chip_y = y + (height - 28.0) / 2.0
            for item in reversed(legend):
                if isinstance(item, tuple):
                    st_key, lbl = item
                else:
                    st_key = item
                    lbl = resolve_semantic(st_key).default_label
                st = resolve_semantic(st_key)
                cw = max(78.0, measure_text(lbl, 12.0, 700) + 22.0)
                cx = rx_cursor - cw
                self.rect(cx, chip_y, cw, 28.0, fill=st.fill, stroke=st.stroke, stroke_width=1.0, rx=5)
                self.text(cx + cw / 2.0, chip_y + 18.5, lbl, size=12.0, weight=700, fill=st.text, anchor="middle")
                rx_cursor = cx - 10.0
            if legend_label:
                self.text(rx_cursor - 4, chip_y + 18.5, legend_label, size=12.0, fill=TEXT["meta"], anchor="end")
                reserved_right = (x + w - rx_cursor) + measure_text(legend_label, 12.0) + 32.0
            else:
                reserved_right = (x + w - rx_cursor) + 20.0

        text_max_w = w - 40.0 - reserved_right
        self.text(x + 20, y + 26, title, size=12.5, weight=700, fill=SURFACES["dark_footer_title"], max_width=text_max_w)
        if body:
            self.text(x + 20, y + 48, body, size=12.0, weight=400, fill=SURFACES["dark_footer_body"], max_width=text_max_w)

        if tech_items:
            chip_y = y + (61.0 if body else 38.0)
            chip_h = 28.0
            cx = x + 20.0
            max_x = x + w - 20.0 - reserved_right
            for raw_item in tech_items:
                if isinstance(raw_item, str):
                    lbl, icon_name = raw_item, None
                else:
                    lbl = str(raw_item.get("label") or raw_item.get("text") or "")
                    icon_name = raw_item.get("logo") or raw_item.get("icon")
                has_mark = bool(icon_name and resolve_visual_mark(str(icon_name)))
                tw = measure_text(lbl, 11.5, 600)
                cw = tw + (36.0 if has_mark else 20.0)
                if cx + cw > max_x + 1.0:
                    break
                self.rect(cx, chip_y, cw, chip_h, fill="#334155", stroke="#475569", stroke_width=1.0, rx=6)
                if has_mark:
                    # Crisp white logo plate so dark/colored official logos pop cleanly on dark slate
                    self.rect(cx + 5.0, chip_y + 4.0, 20.0, 20.0, fill="#FFFFFF", rx=4)
                    self.draw_icon(str(icon_name), cx + 7.5, chip_y + 6.5, size=15.0, color="#1E3A5F")
                    self.text(cx + 30.0, chip_y + 18.2, lbl, size=11.5, weight=600, fill="#E2E8F0")
                else:
                    self.text(cx + cw / 2.0, chip_y + 18.2, lbl, size=11.5, weight=600, fill="#E2E8F0", anchor="middle")
                cx += cw + 8.0

        self.cursor_y = y + height + 16.0
        return self.cursor_y

    def draw_footnote(self, left_text: str, right_text: str = "") -> float:
        """Draw clean light footnote row at canvas bottom (always below lowest element)."""
        base_y = max(self.cursor_y, self._max_y + 10.0) if self._max_y > 0 else self.cursor_y
        y = base_y + 12.0
        max_left = self.content_w - (measure_text(right_text, 11.5) + 24.0 if right_text else 0.0)
        self.text(self.pad_x, y, left_text, size=11.5, fill=TEXT["caption"], max_width=max_left)
        if right_text:
            self.text(self.pad_x + self.content_w, y, right_text, size=11.5, fill=TEXT["caption"], anchor="end")
        self.cursor_y = y + 14.0
        return self.cursor_y

    # --- 3. Semantic Pills & Chip Engines ------------------------------------
    def measure_pill_width(
        self,
        label: str,
        status: str = "default",
        badge_text: Optional[str] = None,
        font_size: float = 12.0,
        min_width: float = 78.0,
        icon: Optional[str] = None,
    ) -> float:
        fw = 600 if resolve_semantic(status).key != "default" else 500
        tw = measure_text(label, font_size, fw)
        icon_extra = 21.0 if (icon and resolve_visual_mark(icon)) else 0.0
        if badge_text:
            bw = max(28.0, measure_text(badge_text, 10.0, 700) + 8.0)
            return max(min_width, tw + icon_extra + 9.0 + 9.0 + bw + 7.0)
        return max(min_width, tw + icon_extra + 20.0)

    def draw_pill(
        self,
        x: float,
        y: float,
        w: float,
        label: str,
        status: str = "default",
        h: float = LAYOUT["pill_h"],
        badge_text: Optional[str] = None,
        font_size: float = 12.0,
        rx: float = LAYOUT["pill_rx"],
        icon: Optional[str] = None,
        default_surface: Optional[Tuple[str, str, str]] = None,
        icon_color: Optional[str] = None,
    ) -> None:
        """Draw a single pill with optional leading vector icon/official logo and right mini-badge."""
        st = resolve_semantic(status)
        if st.key == "default" and default_surface is not None:
            fill_col, stroke_col, text_col = default_surface
        else:
            fill_col, stroke_col, text_col = st.fill, st.stroke, st.text
        fw = 600 if st.key != "default" else 500
        self.rect(x, y, w, h, fill=fill_col, stroke=stroke_col, stroke_width=1.0, rx=rx)
        ty = y + h * 0.66
        has_mark = bool(icon and resolve_visual_mark(icon))
        icon_sz = min(15.0, max(12.0, h - 9.0))
        icon_gap = 6.0
        ic_col = icon_color or text_col

        if badge_text:
            bw = max(28.0, measure_text(badge_text, 10.0, 700) + 8.0)
            bx = x + w - bw - 5.0
            bh = min(18.0, h - 8.0)
            by = y + (h - bh) / 2.0
            tx = x + 9.0
            if has_mark and icon:
                self.draw_icon(icon, x + 8.0, y + (h - icon_sz) / 2.0, size=icon_sz, color=ic_col)
                tx = x + 8.0 + icon_sz + icon_gap
            avail_text_w = max(20.0, bx - tx - 5.0)
            self.text(tx, ty, label, size=font_size, weight=fw, fill=text_col, max_width=avail_text_w)
            self.rect(bx, by, bw, bh, fill="#FFFFFF", fill_opacity=0.82, rx=3)
            self.text(bx + bw / 2.0, by + bh * 0.72, badge_text, size=10.0, weight=700, fill=text_col, anchor="middle")
        elif has_mark and icon:
            avail_tw = max(16.0, w - icon_sz - icon_gap - 16.0)
            shown_tw = min(measure_text(label, font_size, fw), avail_tw)
            content_w = icon_sz + icon_gap + shown_tw
            ix = max(x + 8.0, x + (w - content_w) / 2.0)
            iy = y + (h - icon_sz) / 2.0
            self.draw_icon(icon, ix, iy, size=icon_sz, color=ic_col)
            tx = ix + icon_sz + icon_gap
            self.text(tx, ty, label, size=font_size, weight=fw, fill=text_col, max_width=max(16.0, (x + w - 6.0) - tx))
        else:
            self.text(
                x + w / 2.0, ty, label, size=font_size, weight=fw, fill=text_col,
                anchor="middle", max_width=w - 10.0,
            )

    def draw_pill_grid(
        self,
        x: float,
        y: float,
        w: float,
        items: Sequence[Union[str, Tuple[str, ...], Dict[str, Any]]],
        cols: int = 2,
        pill_h: float = 26.0,
        gap_x: float = 8.0,
        gap_y: float = 7.0,
        font_size: float = 11.8,
        show_badge: bool = False,
        default_surface: Optional[Tuple[str, str, str]] = None,
        icon_color: Optional[str] = None,
    ) -> float:
        """Draw uniform-column grid of semantic/icon-equipped pills."""
        if not items:
            return y
        pw = (w - gap_x * (cols - 1)) / cols
        cur_y = y
        for idx, raw_item in enumerate(items):
            r = idx // cols
            c = idx % cols
            px = x + c * (pw + gap_x)
            py = y + r * (pill_h + gap_y)
            label, status, badge, icon = self._normalize_pill_item(raw_item, show_badge)
            self.draw_pill(
                px, py, pw, label, status=status, h=pill_h, badge_text=badge, font_size=font_size,
                icon=icon, default_surface=default_surface, icon_color=icon_color,
            )
            cur_y = py + pill_h
        return cur_y

    def measure_pill_flow_height(
        self,
        w: float,
        items: Sequence[Union[str, Tuple[str, ...], Dict[str, Any]]],
        pill_h: float = LAYOUT["pill_h"],
        gap_x: float = LAYOUT["pill_gap_x"],
        gap_y: float = LAYOUT["pill_gap_y"],
        font_size: float = 12.0,
        min_width: float = 78.0,
        show_badge: bool = False,
    ) -> float:
        if not items:
            return 0.0
        rows = 1
        cx = 0.0
        for raw_item in items:
            label, status, badge, icon = self._normalize_pill_item(raw_item, show_badge)
            pw = min(w, self.measure_pill_width(label, status, badge, font_size, min_width, icon=icon))
            if cx > 0 and cx + pw > w + 0.5:
                rows += 1
                cx = pw + gap_x
            else:
                cx += pw + gap_x
        return rows * pill_h + (rows - 1) * gap_y

    def draw_pill_flow(
        self,
        x: float,
        y: float,
        w: float,
        items: Sequence[Union[str, Tuple[str, ...], Dict[str, Any]]],
        pill_h: float = LAYOUT["pill_h"],
        gap_x: float = LAYOUT["pill_gap_x"],
        gap_y: float = LAYOUT["pill_gap_y"],
        font_size: float = 12.0,
        min_width: float = 78.0,
        show_badge: bool = False,
        rx: float = LAYOUT["pill_rx"],
        default_surface: Optional[Tuple[str, str, str]] = None,
        icon_color: Optional[str] = None,
    ) -> float:
        """Draw naturally flowing wrapped pills with automatic row breaks and icon/logo support."""
        if not items:
            return y
        cx = x
        cy = y
        right_limit = x + w
        for raw_item in items:
            label, status, badge, icon = self._normalize_pill_item(raw_item, show_badge)
            pw = min(w, self.measure_pill_width(label, status, badge, font_size, min_width, icon=icon))
            if cx > x + 0.5 and cx + pw > right_limit + 0.5:
                cx = x
                cy += pill_h + gap_y
            self.draw_pill(
                cx, cy, pw, label, status=status, h=pill_h, badge_text=badge, font_size=font_size,
                rx=rx, icon=icon, default_surface=default_surface, icon_color=icon_color,
            )
            cx += pw + gap_x
        return cy + pill_h

    @staticmethod
    def _normalize_pill_item(
        item: Union[str, Tuple[str, ...], Dict[str, Any]], show_badge: bool
    ) -> Tuple[str, str, Optional[str], Optional[str]]:
        if isinstance(item, str):
            return item, "default", None, None
        if isinstance(item, tuple):
            label = str(item[0])
            status = str(item[1]) if len(item) > 1 else "default"
            st = resolve_semantic(status)
            badge = (
                item[2]
                if len(item) > 2
                else (st.short_badge if (show_badge and st.short_badge) else None)
            )
            icon = str(item[3]) if len(item) > 3 and item[3] else None
            return label, status, badge, icon
        label = str(item.get("label") or item.get("text") or "")
        status = str(item.get("status", "default"))
        st = resolve_semantic(status)
        if "badge" in item:
            badge = item["badge"]
        elif show_badge and st.short_badge:
            badge = st.short_badge
        else:
            badge = None
        raw_logo = item.get("logo")
        raw_icon = item.get("icon")
        icon = (f"logo:{raw_logo}" if raw_logo else (str(raw_icon) if raw_icon else None))
        return label, status, badge, icon

    # --- 4. KPI Summary Strip ------------------------------------------------
    def draw_kpi_strip(
        self,
        metrics: Sequence[Dict[str, Any]],
        height: float = 82.0,
        gap: float = 12.0,
    ) -> float:
        """Draw horizontal row of executive KPI summary cards.

        Each metric dict:
          {"label": "平台总模块", "value": "84", "sub": "覆盖 9 大子系统",
           "status": "baseline" | "new" | "upgrade" | "special" | "neutral",
           "accent": optional hex override, "border": optional hex override}
        """
        y = self.cursor_y
        cols = self.col_rects([1] * len(metrics), gap=gap)
        border_map = {
            "default": ("#1E3A5F", "#BFDBFE"),
            "rose": ("#9B1C1C", "#FECACA"),
            "emerald": ("#03543F", "#A7F3D0"),
            "amber": ("#92400E", "#FDE68A"),
            "slate": ("#334155", "#CBD5E1"),
            "violet": ("#4F46E5", "#C7D2FE"),
            "teal": ("#0F766E", "#99F6E4"),
        }
        for (cx, cw), m in zip(cols, metrics):
            st_key = resolve_semantic(m.get("status", "default")).key
            default_accent, default_border = border_map.get(st_key, ("#1E3A5F", "#BFDBFE"))
            accent = m.get("accent", default_accent)
            border = m.get("border", default_border)

            self.rect(cx, y, cw, height, fill="#FFFFFF", stroke=border, stroke_width=1.3, rx=10, shadow=True)
            self.rect(cx, y, 6, height, fill=accent, rx=3)
            self.text(cx + 20, y + 24, str(m["label"]), size=12.5, weight=600, fill=TEXT["muted"], max_width=cw - 110)

            val_str = str(m["value"])
            val_size = 30.0 if len(val_str) <= 6 else (24.0 if len(val_str) <= 10 else 20.0)
            self.text(cx + cw - 18, y + 48, val_str, size=val_size, weight=800, fill=accent, anchor="end")

            if m.get("sub"):
                self.text(cx + 20, y + height - 14, str(m["sub"]), size=11.0, fill=TEXT["caption"], max_width=cw - 34)
            if m.get("delta"):
                d_st = resolve_semantic(m.get("delta_status", "upgrade"))
                d_txt = str(m["delta"])
                dw = measure_text(d_txt, 10.5, 700) + 14.0
                self.rect(cx + 20, y + 34, dw, 20, fill=d_st.fill, stroke=d_st.stroke, rx=10)
                self.text(cx + 20 + dw / 2.0, y + 48, d_txt, size=10.5, weight=700, fill=d_st.text, anchor="middle")

        self.cursor_y = y + height + LAYOUT["section_gap"]
        return self.cursor_y

    # --- 5. Actor Strip ------------------------------------------------------
    def _draw_actor_card(
        self,
        cx: float,
        y: float,
        cw: float,
        height: float,
        act: Dict[str, Any],
        accent: str,
        arrow_len: float,
        arrow_stroke: str,
    ) -> None:
        self.rect(cx, y, cw, height, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=8, shadow=True)
        self.rect(cx, y, 6, height, fill=accent, rx=3)
        icon_name = act.get("logo") or act.get("icon")
        tx = cx + 18.0
        if icon_name and resolve_visual_mark(str(icon_name)):
            plate_sz = 30.0
            py = y + (height - plate_sz) / 2.0
            self.rect(cx + 14.0, py, plate_sz, plate_sz, fill=accent, fill_opacity=0.10, rx=7)
            self.draw_icon(str(icon_name), cx + 14.0 + 7.0, py + 7.0, size=16.0, color=accent)
            tx = cx + 52.0

        # Optional mini row of channel/device icons on top-right (e.g. ["pc", "mobile", "wechat", "miniprogram"])
        right_reserved = 10.0
        channel_icons = act.get("channel_icons") or []
        if channel_icons:
            valid_ch = [str(ci) for ci in channel_icons if resolve_visual_mark(str(ci))]
            if valid_ch:
                ch_sz = 14.0
                ch_gap = 5.0
                total_ch_w = len(valid_ch) * ch_sz + (len(valid_ch) - 1) * ch_gap
                ix = cx + cw - 10.0 - total_ch_w
                iy = y + 9.0
                for ci in valid_ch:
                    self.draw_icon(ci, ix, iy, size=ch_sz, color=accent)
                    ix += ch_sz + ch_gap
                right_reserved = total_ch_w + 18.0

        title_max_w = max(40.0, (cx + cw - right_reserved) - tx)
        sub_max_w = max(40.0, (cx + cw - 10.0) - tx)
        self.text(tx, y + 22, str(act["title"]), size=13.0, weight=700, fill=TEXT["primary"], max_width=title_max_w)
        if act.get("sub"):
            self.text(tx, y + 41, str(act["sub"]), size=11.0, fill=TEXT["subtle"], max_width=sub_max_w)
        if arrow_len > 0:
            mid = cx + cw / 2.0
            self.line(mid, y + height, mid, y + height + arrow_len, stroke=arrow_stroke, stroke_width=1.5, marker_end="arrNavy")

    def draw_actor_strip(
        self,
        actors: Sequence[Dict[str, Any]],
        main_w: Optional[float] = None,
        right_actor: Optional[Dict[str, Any]] = None,
        right_w: float = 224.0,
        height: float = 52.0,
        arrow_len: float = 15.0,
    ) -> float:
        """Draw top user/role actor strip with left accent bars, optional icons/channel badges, and downward arrows."""
        y = self.cursor_y
        mw = (self.content_w - right_w - 14.0) if (right_actor and main_w is None) else (main_w or self.content_w)
        cols = self.col_rects([1] * len(actors), gap=12.0, x=self.pad_x, width=mw)
        for idx, ((cx, cw), act) in enumerate(zip(cols, actors)):
            accent = act.get("color", DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)])
            self._draw_actor_card(cx, y, cw, height, act, accent, arrow_len, "#64748B")

        if right_actor:
            rx = self.pad_x + mw + 14.0
            accent = right_actor.get("color", "#334155")
            self._draw_actor_card(rx, y, right_w, height, right_actor, accent, arrow_len, "#334155")

        self.cursor_y = y + height + arrow_len + 3.0
        return self.cursor_y

    # --- 6. Layered Architecture Band & Right Vertical Pillar ----------------
    def draw_layer_band(
        self,
        y: float,
        h: float,
        overline: str,
        title_lines: Sequence[str],
        caption: str = "",
        x: Optional[float] = None,
        w: Optional[float] = None,
        spine_w: float = LAYOUT["layer_spine_w"],
        theme: str = "navy",
        icon: Optional[str] = None,
    ) -> Tuple[float, float, float, float]:
        """Draw a horizontal architecture layer container + color-themed left spine.

        - `theme`: `"navy"` (default), `"sky"`, `"blue"`, `"indigo"`, `"teal"`, `"emerald"`, `"slate"`, `"amber"`.
        - `icon`: optional vector icon name rendered cleanly at the top of the spine.

        Returns inner content box `(inner_x, inner_y, inner_w, inner_h)`.
        """
        bx = self.pad_x if x is None else x
        bw = self.content_w if w is None else w
        lt = resolve_layer_theme(theme)
        grad_id = "layerGrad" if lt.key == "navy" else f"layerGrad_{lt.key}"
        self.rect(bx, y, bw, h, fill="#FFFFFF", stroke=lt.band_border, stroke_width=1.2, rx=10, shadow=True)
        sx, sy, sh = bx + 10, y + 10, h - 20
        self.rect(sx, sy, spine_w, sh, fill=f"url(#{grad_id})", rx=8)

        # Register spatial band so nested draw_sub_panel() calls auto-inherit the layer theme
        self._layer_bands.append((bx, y, bx + bw, y + h, lt.key))

        # Center stack of optional icon + overline + title_lines + caption vertically inside spine
        has_icon = bool(icon and resolve_visual_mark(icon))
        icon_block = 24.0 if (has_icon and sh >= 96.0) else 0.0
        block_h = icon_block + 16.0 + len(title_lines) * 20.0 + (16.0 if caption else 0.0)
        scx = sx + spine_w / 2.0
        top_y = sy + (sh - block_h) / 2.0
        if icon_block > 0 and icon:
            resolved = resolve_visual_mark(icon)
            if resolved and resolved[0] == "logo":
                self.rect(scx - 11.0, top_y - 1.0, 22.0, 22.0, fill="#FFFFFF", rx=5)
                self.draw_logo(resolved[1], scx - 8.0, top_y + 2.0, size=16.0)
            else:
                self.draw_icon(icon, scx - 9.0, top_y + 1.0, size=18.0, color="#FFFFFF", stroke_width=1.6)
            top_y += icon_block
        ty = top_y + 11.0
        self.text(scx, ty, overline, size=10.5, weight=600, fill=lt.spine_overline, anchor="middle")
        ty += 22.0
        for tl in title_lines:
            self.text(scx, ty, tl, size=15.0, weight=700, fill="#FFFFFF", anchor="middle")
            ty += 20.0
        if caption:
            self.text(scx, ty - 1.0, caption, size=10.5, fill=lt.spine_caption, anchor="middle", max_width=spine_w - 8)

        return (sx + spine_w + 12.0, sy, bw - spine_w - 32.0, sh)

    def draw_sub_panel(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        items: Sequence[Any],
        cols: int = 2,
        tone: str = "default",
        code: Optional[str] = None,
        accent: Optional[str] = None,
        subtitle: str = "",
        flow: bool = False,
        show_badge: bool = False,
        icon: Optional[str] = None,
        layer_theme: Optional[str] = None,
        tint_domain: bool = True,
    ) -> None:
        """Draw an inner architecture sub-panel (supports layer-themed, domain-tinted, or semantic panels)."""
        st = resolve_semantic(tone)
        if code and accent:
            # Domain card style with top accent bar, solid code badge, and optional whisper-soft domain tint
            if tint_domain:
                ds = resolve_domain_surface(accent)
                card_bg, card_bd = ds.panel_fill, ds.panel_border
                pill_surf: Optional[Tuple[str, str, str]] = (ds.pill_fill, ds.pill_stroke, ds.pill_text)
                pill_ic_col: Optional[str] = accent
            else:
                card_bg, card_bd = SURFACES["subpanel_alt"], SURFACES["subpanel_border"]
                pill_surf = None
                pill_ic_col = accent

            self.rect(x, y, w, h, fill=card_bg, stroke=card_bd, rx=8)
            self.rect(x, y, w, 4, fill=accent, rx=2)
            bw = max(36.0, measure_text(code, 11.0, 700) + 14.0)
            self.rect(x + 10, y + 12, bw, 20, fill=accent, rx=4)
            self.text(x + 10 + bw / 2.0, y + 26, code, size=11.0, weight=700, fill="#FFFFFF", anchor="middle")

            right_icon_w = 0.0
            if icon and resolve_visual_mark(icon):
                self.rect(x + w - 32.0, y + 11.0, 22.0, 22.0, fill=accent, fill_opacity=0.10, rx=5)
                self.draw_icon(icon, x + w - 28.5, y + 14.5, size=15.0, color=accent)
                right_icon_w = 28.0

            self.text(
                x + 17 + bw, y + 27, title, size=13.5, weight=700, fill=TEXT["primary"],
                max_width=w - bw - 26 - right_icon_w,
            )
            cur_y = y + 47
            if subtitle:
                self.text(x + 10, cur_y, subtitle, size=11.0, fill=TEXT["subtle"], max_width=w - 20)
                cur_y += 11
            else:
                cur_y -= 6
            if flow:
                self.draw_pill_flow(
                    x + 10, cur_y, w - 20, items, pill_h=24, gap_x=6, gap_y=6, font_size=11.5,
                    show_badge=show_badge, default_surface=pill_surf, icon_color=pill_ic_col,
                )
            else:
                n_rows = max(1, math.ceil(len(items) / max(1, cols)))
                avail_h = (y + h - 8.0) - cur_y
                gap_y = 6.0 if n_rows <= 3 else 4.0
                ph = min(24.0, max(18.0, (avail_h - gap_y * (n_rows - 1)) / n_rows))
                fs = 11.5 if ph >= 22.0 else 10.8
                self.draw_pill_grid(
                    x + 10, cur_y, w - 20, items, cols=cols, pill_h=ph, gap_x=6, gap_y=gap_y, font_size=fs,
                    show_badge=show_badge, default_surface=pill_surf, icon_color=pill_ic_col,
                )
        else:
            # Standard, layer-themed, or explicitly tinted sub-panel
            inferred_lt_key = layer_theme or self._find_layer_theme(x + 4.0, y + 4.0) or "navy"
            lt = resolve_layer_theme(inferred_lt_key)
            if st.key != "default":
                panel_bg, panel_bd, title_col = st.panel_fill, st.panel_stroke, st.text
                pill_surf = None
                pill_ic_col = st.text
            elif accent:
                ds = resolve_domain_surface(accent)
                panel_bg, panel_bd, title_col = ds.panel_fill, ds.panel_border, ds.pill_text
                pill_surf = (ds.pill_fill, ds.pill_stroke, ds.pill_text)
                pill_ic_col = accent
            elif lt.key != "navy":
                panel_bg, panel_bd, title_col = lt.subpanel_fill, lt.subpanel_border, lt.subpanel_title
                pill_surf = (lt.pill_fill, lt.pill_stroke, lt.pill_text)
                pill_ic_col = lt.spine_stops[1][1]
            else:
                panel_bg, panel_bd, title_col = SURFACES["subpanel"], SURFACES["subpanel_border"], TEXT["navy"]
                pill_surf = None
                pill_ic_col = TEXT["navy"]

            self.rect(x, y, w, h, fill=panel_bg, stroke=panel_bd, rx=8)
            if accent:
                self.rect(x, y, w, 3.5, fill=accent, rx=2)
            title_x = x + 12.0
            title_y = y + (22.0 if accent else 21.0)
            if icon and resolve_visual_mark(icon):
                self.draw_icon(icon, x + 12.0, title_y - 12.5, size=15.0, color=accent or title_col)
                title_x = x + 32.0
            self.text(title_x, title_y, title, size=13.0, weight=700, fill=title_col, max_width=w - (title_x - x) - 12.0)
            pill_y = y + (32.0 if accent else 31.0)
            if flow:
                pill_h = 28.0 if h >= 102 else 25.0
                gap_y = 8.0 if h >= 102 else 7.0
                self.draw_pill_flow(
                    x + 12, pill_y, w - 24, items, pill_h=pill_h, gap_x=8, gap_y=gap_y, font_size=12.0,
                    show_badge=show_badge, default_surface=pill_surf, icon_color=pill_ic_col,
                )
            else:
                n_rows = max(1, math.ceil(len(items) / max(1, cols)))
                avail_h = (y + h - 8.0) - pill_y
                base_h = 28.0 if h >= 102 else 25.0
                gap_y = 8.0 if (n_rows <= 2 and h >= 102) else (5.0 if n_rows == 3 else 4.0)
                pill_h = min(base_h, max(18.0, (avail_h - gap_y * (n_rows - 1)) / n_rows))
                fs = 12.0 if pill_h >= 24.0 else 11.0
                self.draw_pill_grid(
                    x + 12, pill_y, w - 24, items, cols=cols, pill_h=pill_h, gap_x=8, gap_y=gap_y, font_size=fs,
                    show_badge=show_badge, default_surface=pill_surf, icon_color=pill_ic_col,
                )

    def draw_vertical_pillar(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        overline: str,
        title: str,
        caption: str,
        sections: Sequence[Dict[str, Any]],
        theme: str = "ops",
        icon: Optional[str] = None,
    ) -> None:
        """Draw right-side cross-cutting vertical pillar (e.g. Ops / Security / DevOps)."""
        use_lt = theme in LAYER_THEMES and theme != "ops"
        lt = resolve_layer_theme(theme) if use_lt else None
        card_bd = lt.band_border if lt else SURFACES["card_border"]
        hdr_grad = f"layerGrad_{lt.key}" if (lt and lt.key != "navy") else "opsGrad"
        ov_col = lt.spine_overline if lt else "#93C5FD"
        cap_col = lt.spine_caption if lt else "#CBD8EC"
        sub_bg = lt.subpanel_fill if lt else SURFACES["subpanel"]
        sub_bd = lt.subpanel_border if lt else SURFACES["subpanel_border"]
        sub_title = lt.subpanel_title if lt else TEXT["navy"]
        pill_surf: Optional[Tuple[str, str, str]] = (
            (lt.pill_fill, lt.pill_stroke, lt.pill_text) if (lt and lt.key != "navy") else None
        )
        pill_ic_col = lt.spine_stops[1][1] if lt else TEXT["navy"]

        self.rect(x, y, w, h, fill="#FFFFFF", stroke=card_bd, stroke_width=1.2, rx=10, shadow=True)
        has_icon = bool(icon and resolve_visual_mark(icon))
        hdr_h = 84.0 if has_icon else 74.0
        self.rect(x + 10, y + 10, w - 20, hdr_h, fill=f"url(#{hdr_grad})", rx=8)
        cx = x + w / 2.0
        if has_icon and icon:
            self.draw_icon(icon, cx - 8.5, y + 17.0, size=17.0, color="#FFFFFF", stroke_width=1.6)
            self.text(cx, y + 46, overline, size=10.5, weight=600, fill=ov_col, anchor="middle")
            self.text(cx, y + 67, title, size=15.5, weight=700, fill="#FFFFFF", anchor="middle", max_width=w - 28)
            self.text(cx, y + 84, caption, size=10.8, fill=cap_col, anchor="middle", max_width=w - 28)
        else:
            self.text(cx, y + 32, overline, size=11.0, weight=600, fill=ov_col, anchor="middle")
            self.text(cx, y + 55, title, size=16.0, weight=700, fill="#FFFFFF", anchor="middle", max_width=w - 28)
            self.text(cx, y + 74, caption, size=11.0, fill=cap_col, anchor="middle", max_width=w - 28)

        # Distribute remaining height proportionally by item counts
        avail_h = h - hdr_h - 32.0 - 10.0 * max(0, len(sections) - 1)
        weights = [max(1.5, len(sec.get("items", [])) + 0.8) for sec in sections]
        total_wt = sum(weights)
        cy = y + hdr_h + 22.0
        for sec, wt in zip(sections, weights):
            sh = avail_h * (wt / total_wt)
            self.rect(x + 10, cy, w - 20, sh, fill=sub_bg, stroke=sub_bd, rx=8)
            sec_tx = x + 20.0
            sec_icon = sec.get("icon") or sec.get("logo")
            if sec_icon and resolve_visual_mark(str(sec_icon)):
                self.draw_icon(str(sec_icon), x + 19.0, cy + 12.0, size=14.0, color=sub_title)
                sec_tx = x + 38.0
            self.text(sec_tx, cy + 23.5, str(sec["title"]), size=12.5, weight=700, fill=sub_title, max_width=(x + w - 18.0) - sec_tx)
            self.line(x + 20, cy + 33, x + w - 20, cy + 33, stroke=SURFACES["divider_dashed"], stroke_dasharray="3 2")

            items = sec.get("items", [])
            n_items = len(items)
            if n_items:
                area_top = cy + 41
                area_h = sh - 49
                pill_h = min(34.0, max(23.0, (area_h - 8.0 * (n_items - 1)) / n_items))
                step = max(4.0, (area_h - pill_h * n_items) / (n_items + 1))
                py = area_top + step
                for raw_item in items:
                    label, status, badge, it_icon = self._normalize_pill_item(raw_item, False)
                    self.draw_pill(
                        x + 18, py, w - 36, label, status=status, h=pill_h, badge_text=badge,
                        font_size=11.8, rx=6, icon=it_icon, default_surface=pill_surf, icon_color=pill_ic_col,
                    )
                    py += pill_h + step
            cy += sh + 10.0

    # --- 7. Domain Module Catalog Card ---------------------------------------
    def measure_domain_card_height(
        self,
        w: float,
        groups: Sequence[Dict[str, Any]],
        has_footer: bool = True,
        show_badge: bool = False,
    ) -> float:
        """Exact content height for a domain catalog card."""
        inner_w = w - 28.0
        h = 56.0  # top header + divider
        for g in groups:
            h += 24.0  # group heading row
            fh = self.measure_pill_flow_height(
                inner_w, g.get("items", []), pill_h=28.0, gap_x=7.0, gap_y=7.0, show_badge=show_badge
            )
            h += fh + 12.0
        if has_footer:
            h += 24.0
        else:
            h += 8.0
        return h

    def draw_domain_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        code: str,
        title: str,
        groups: Sequence[Dict[str, Any]],
        count_label: Optional[str] = None,
        accent: Optional[str] = None,
        footer_meta: str = "",
        show_badge: bool = False,
    ) -> float:
        """Draw full Domain/Subsystem catalog card with code badge, sub-groups, and chips."""
        col = accent or self.registry.color_for(code)
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        # Tinted header band clipped to top rounded corners
        self.path(top_rounded_rect_path(x, y, w, 48.0, 10.0), fill=col, fill_opacity=0.08)
        self.rect(x, y, w, 4.0, fill=col, rx=2)

        # Code badge
        code_w = max(40.0, measure_text(code, 12.0, 700) + 16.0)
        self.rect(x + 14, y + 14, code_w, 24, fill=col, rx=5)
        self.text(x + 14 + code_w / 2.0, y + 30.5, code, size=12.0, weight=700, fill="#FFFFFF", anchor="middle")

        # Count badge on right
        right_reserved = 18.0
        if count_label is None:
            total_items = sum(len(g.get("items", [])) for g in groups)
            count_label = f"{total_items} 项"
        if count_label:
            cnt_w = max(46.0, measure_text(count_label, 11.5, 700) + 18.0)
            self.rect(x + w - 14 - cnt_w, y + 15, cnt_w, 22, fill=col, fill_opacity=0.14, rx=11)
            self.text(x + w - 14 - cnt_w / 2.0, y + 30, count_label, size=11.5, weight=700, fill=col, anchor="middle")
            right_reserved = cnt_w + 26.0

        self.text(
            x + 14 + code_w + 8, y + 31, title, size=14.5, weight=700, fill=TEXT["primary"],
            max_width=w - code_w - right_reserved - 26,
        )
        self.line(x + 14, y + 48, x + w - 14, y + 48, stroke=SURFACES["divider"])

        cy = y + 57.0
        inner_w = w - 28.0
        for g in groups:
            self.rect(x + 14, cy, 3.5, 13, fill=col, rx=1.5)
            self.text(x + 23, cy + 11, str(g["title"]), size=12.0, weight=700, fill=TEXT["secondary"], max_width=inner_w - 10)
            cy += 22.0
            cy = self.draw_pill_flow(
                x + 14, cy, inner_w, g.get("items", []),
                pill_h=28.0, gap_x=7.0, gap_y=7.0, show_badge=show_badge,
            )
            cy += 10.0

        if footer_meta:
            self.text(x + w - 14, y + h - 10, footer_meta, size=10.5, fill=TEXT["meta"], anchor="end")
        return y + h

    # --- 8. Gradient Column Checklist Card -----------------------------------
    def measure_gradient_column_height(
        self, w: float, sections: Sequence[Dict[str, Any]]
    ) -> float:
        inner_w = w - 32.0
        h = 70.0
        for sec in sections:
            h += 21.0
            fh = self.measure_pill_flow_height(
                inner_w, sec.get("items", []), pill_h=27.0, gap_x=8.0, gap_y=7.0, min_width=88.0, show_badge=False
            )
            h += fh + 14.0
        return h + 8.0

    def draw_gradient_column_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        status: str,
        sections: Sequence[Dict[str, Any]],
    ) -> float:
        """Draw full-gradient header column card with bullet-grouped semantic pills."""
        st = resolve_semantic(status)
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.path(top_rounded_rect_path(x, y, w, 58.0, 10.0), fill=f"url(#{st.header_grad})")
        self.text(x + 16, y + 27, title, size=16.0, weight=700, fill="#FFFFFF", max_width=w - 32)
        self.text(x + 16, y + 47, subtitle, size=11.5, fill="#FFFFFF", opacity=0.88, max_width=w - 32)

        cy = y + 72.0
        inner_w = w - 32.0
        for sec in sections:
            self.circle(x + 20, cy - 2, 3.5, fill=st.text)
            self.text(x + 30, cy + 2, str(sec["title"]), size=12.5, weight=700, fill=TEXT["heading"], max_width=inner_w - 16)
            cy += 11.0
            pill_items = [
                (it, status) if isinstance(it, str) else it for it in sec.get("items", [])
            ]
            cy = self.draw_pill_flow(
                x + 16, cy, inner_w, pill_items,
                pill_h=27.0, gap_x=8.0, gap_y=7.0, min_width=88.0, show_badge=False, rx=6,
            )
            cy += 18.0
        return y + h

    # --- 9. End-to-End Swimlane Flow Section ---------------------------------
    def draw_swimlane_section(
        self,
        title: str,
        subtitle: str,
        lanes: Sequence[Dict[str, Any]],
        lane_h: float = 112.0,
        lane_gap: float = 14.0,
    ) -> float:
        """Draw multi-swimlane horizontal process flow card.

        Each lane dict:
          {"tag": "流程 1", "title": ["需求接入与", "智能编排"], "theme": "blue",
           "steps": [{"head": "D01 入口网关", "title": "统一鉴权与路由", "desc": "策略校验与流量分发"}, ...]}
        """
        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        card_h = 64.0 + len(lanes) * lane_h + max(0, len(lanes) - 1) * lane_gap + 16.0
        self.rect(x, y, w, card_h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 30, title, size=16.0, weight=700, fill=TEXT["navy"], max_width=w * 0.58)
        if subtitle:
            self.text(x + w - 20, y + 30, subtitle, size=12.0, fill=TEXT["caption"], anchor="end", max_width=w * 0.42)

        ly = y + 48.0
        lane_x = x + 20.0
        lane_w = w - 40.0
        label_w = 120.0
        for lane in lanes:
            th = SWIMLANE_THEMES.get(lane.get("theme", "blue"), SWIMLANE_THEMES["blue"])
            self.rect(lane_x, ly, lane_w, lane_h, fill=th["bg"], stroke=th["border"], stroke_width=1.0, rx=8)
            # Left colored tag block
            self.rect(lane_x + 8, ly + 10, label_w, lane_h - 20, fill=th["accent"], rx=7)
            t_lines = lane["title"] if isinstance(lane["title"], (list, tuple)) else [str(lane["title"])]
            lcx = lane_x + 8 + label_w / 2.0
            blk_h = (18 if lane.get("tag") else 0) + len(t_lines) * 19
            ty = ly + (lane_h - blk_h) / 2.0 + 12
            if lane.get("tag"):
                self.text(lcx, ty, str(lane["tag"]), size=11.5, weight=600, fill="#FFFFFF", opacity=0.85, anchor="middle")
                ty += 22
            for tl in t_lines:
                self.text(lcx, ty, tl, size=13.5, weight=700, fill="#FFFFFF", anchor="middle", max_width=label_w - 10)
                ty += 19

            # Step cards across remaining horizontal width
            steps = lane.get("steps", [])
            n_steps = len(steps)
            if n_steps:
                arrow_gap = 34.0
                steps_x0 = lane_x + 8 + label_w + 14.0
                steps_area_w = (lane_x + lane_w - 10.0) - steps_x0
                step_w = (steps_area_w - arrow_gap * (n_steps - 1)) / n_steps
                step_h = lane_h - 28.0
                step_y = ly + 14.0
                for idx, stp in enumerate(steps):
                    sx = steps_x0 + idx * (step_w + arrow_gap)
                    self.rect(sx, step_y, step_w, step_h, fill="#FFFFFF", stroke=th["accent"], stroke_width=1.2, rx=8)
                    self.path(top_rounded_rect_path(sx, step_y, step_w, 26.0, 7.0), fill=th["accent"], fill_opacity=0.12)
                    self.text(sx + 12, step_y + 18, str(stp["head"]), size=12.5, weight=700, fill=th["accent"], max_width=step_w - 20)
                    self.text(sx + 12, step_y + 47, str(stp["title"]), size=12.0, weight=600, fill=TEXT["primary"], max_width=step_w - 20)
                    if stp.get("desc"):
                        self.text(sx + 12, step_y + 69, str(stp["desc"]), size=11.0, fill=TEXT["caption"], max_width=step_w - 20)
                    if idx < n_steps - 1:
                        ax1 = sx + step_w + 3.0
                        ax2 = sx + step_w + arrow_gap - 5.0
                        ay = step_y + step_h / 2.0
                        self.line(ax1, ay, ax2, ay, stroke=th["accent"], stroke_width=2.0, marker_end=th["arrow"])
            ly += lane_h + lane_gap

        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    # --- 10. Tier / Governance Stack & Rule Lookup Cards ---------------------
    def draw_tier_stack_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        tiers: Sequence[Dict[str, Any]],
    ) -> float:
        """Draw defense-in-depth / maturity tier stack inside a white card."""
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 30, title, size=15.5, weight=700, fill=TEXT["navy"], max_width=w - 40)
        if subtitle:
            self.text(x + 20, y + 50, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40)

        n = len(tiers)
        if not n:
            return y + h
        top_y = y + (66.0 if subtitle else 46.0)
        gap = 12.0
        tier_h = min(74.0, (h - (top_y - y) - 18.0 - gap * (n - 1)) / n)
        cy = top_y
        tw = w - 40.0
        for idx, tier in enumerate(tiers):
            status = tier.get("status", "slate")
            st = resolve_semantic(status)
            accent = tier.get("color", st.solid if st.key != "default" else "#2563EB")
            bg = tier.get("bg", st.fill if st.key != "default" else "#EFF6FF")
            self.rect(x + 20, cy, tw, tier_h, fill=bg, stroke=accent, stroke_opacity=0.35, stroke_width=1.2, rx=8)
            self.rect(x + 20, cy, 8, tier_h, fill=accent, rx=3)

            badge_w = 0.0
            if tier.get("badge"):
                btxt = str(tier["badge"])
                badge_w = measure_text(btxt, 11.0, 700) + 22.0
                bx = x + 20 + tw - badge_w - 12.0
                self.rect(bx, cy + 10, badge_w, 22, fill="#FFFFFF", stroke=accent, stroke_width=1.0, rx=11)
                self.text(bx + badge_w / 2.0, cy + 25, btxt, size=11.0, weight=700, fill=accent, anchor="middle")

            self.text(
                x + 40, cy + 24, str(tier["title"]), size=13.0, weight=700, fill=TEXT["primary"],
                max_width=tw - badge_w - 48,
            )
            if tier.get("desc"):
                self.text_wrapped(
                    x + 40, cy + 48, str(tier["desc"]), max_width=tw - 32,
                    size=11.8, fill=TEXT["secondary"], max_lines=2, line_height=16.5,
                )
            if idx < n - 1:
                self.line(x + 96, cy + tier_h, x + 96, cy + tier_h + gap, stroke="#94A3B8", stroke_width=1.5)
            cy += tier_h + gap
        return y + h

    def draw_rule_list_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        rules: Sequence[Dict[str, Any]],
    ) -> float:
        """Draw boundary ruling / decision / mapping lookup card."""
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 30, title, size=15.5, weight=700, fill=TEXT["navy"], max_width=w - 40)
        if subtitle:
            self.text(x + 20, y + 50, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40)

        n = len(rules)
        if not n:
            return y + h
        top_y = y + (66.0 if subtitle else 46.0)
        gap = 8.0
        row_h = min(64.0, (h - (top_y - y) - 18.0 - gap * (n - 1)) / n)
        cy = top_y
        rw = w - 40.0
        for idx, r in enumerate(rules):
            col = r.get("color", DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)])
            self.rect(x + 20, cy, rw, row_h, fill=SURFACES["well"], stroke=SURFACES["well_border"], rx=7)
            tag = str(r["tag"])
            bw = max(76.0, measure_text(tag, 11.0, 700) + 18.0)
            self.rect(x + 28, cy + 9, bw, 22, fill=col, rx=5)
            self.text(x + 28 + bw / 2.0, cy + 24, tag, size=11.0, weight=700, fill="#FFFFFF", anchor="middle")
            self.text(
                x + 28 + bw + 10, cy + 24, str(r["title"]), size=12.5, weight=700,
                fill=TEXT["primary"], max_width=rw - bw - 32,
            )
            if r.get("desc"):
                self.text_wrapped(
                    x + 28, cy + 45, str(r["desc"]), max_width=rw - 20,
                    size=11.3, fill=TEXT["muted"], max_lines=2, line_height=15.5,
                )
            cy += row_h + gap
        return y + h

    # --- 11. Charts: Stacked Bar, Horizontal Bar, Donut Ring -----------------
    def draw_stacked_bar_chart(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        categories: Sequence[Dict[str, Any]],
        series: Sequence[Dict[str, Any]],
        unit_suffix: str = "项",
    ) -> float:
        """Draw vertical stacked bar chart inside a white card.

        - `series`: bottom-to-top list, e.g.
          [{"key": "base", "label": "核心基座", "status": "default"},
           {"key": "focus", "label": "重点演进", "status": "amber"}, ...]
        - `categories`:
          [{"code": "D01", "name": "核心交易", "sub": "模块分布",
            "values": {"base": 12, "focus": 4}}]
        """
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 28, title, size=15.0, weight=700, fill=TEXT["navy"], max_width=w * 0.65)

        # Top-right legend
        lx = x + w - 20
        for ser in reversed(series):
            st = resolve_semantic(ser.get("status", ser["key"]))
            lbl = ser.get("label", st.default_label)
            lw = measure_text(lbl, 11.5, 600)
            lx -= lw
            self.text(lx, y + 26.5, lbl, size=11.5, weight=600, fill=TEXT["muted"])
            lx -= 17
            self.rect(lx, y + 16, 12, 12, fill=st.solid, rx=3)
            lx -= 16

        # Plot area
        plot_l = x + 48
        plot_r = x + w - 32
        plot_t = y + 56
        plot_b = y + h - 66
        plot_h = plot_b - plot_t

        totals = [sum(c["values"].get(s["key"], 0) for s in series) for c in categories]
        max_total = max(totals) if totals else 1
        y_max, y_step = nice_axis_max(max_total, tick_count=4)
        ticks = int(round(y_max / y_step))

        for t in range(ticks + 1):
            val = t * y_step
            ty = plot_b - (val / y_max) * plot_h
            dash = None if t == 0 else "4 3"
            self.line(plot_l, ty, plot_r, ty, stroke=SURFACES["divider"], stroke_dasharray=dash)
            lbl = f"{int(val)}" if float(val).is_integer() else f"{val:.1f}"
            self.text(plot_l - 10, ty + 4, lbl, size=11.0, fill=TEXT["caption"], anchor="end")

        n = len(categories)
        if n == 0:
            return y + h
        slot_w = (plot_r - plot_l) / n
        bar_w = min(64.0, max(28.0, slot_w * 0.42))

        for i, cat in enumerate(categories):
            cx = plot_l + slot_w * (i + 0.5)
            bx = cx - bar_w / 2.0
            cur_bottom = plot_b
            total_val = 0.0
            for ser in series:
                v = float(cat["values"].get(ser["key"], 0))
                if v <= 0:
                    continue
                total_val += v
                sh = (v / y_max) * plot_h
                st = resolve_semantic(ser.get("status", ser["key"]))
                sy = cur_bottom - sh
                self.rect(bx, sy, bar_w, sh, fill=st.solid, rx=2)
                if sh >= 13.5:
                    v_str = f"{int(v)}" if v.is_integer() else f"{v:.1f}"
                    self.text(cx, sy + sh / 2.0 + 3.8, v_str, size=10.5, weight=700, fill=st.on_solid, anchor="middle")
                cur_bottom = sy

            t_str = (f"{int(total_val)}" if total_val.is_integer() else f"{total_val:.1f}") + unit_suffix
            self.text(cx, cur_bottom - 7, t_str, size=12.5, weight=700, fill=TEXT["primary"], anchor="middle")
            self.text(cx, plot_b + 18, str(cat.get("code", "")), size=12.5, weight=700, fill="#1E3A5F", anchor="middle", max_width=slot_w - 8)
            if cat.get("name"):
                self.text(cx, plot_b + 35, str(cat["name"]), size=11.0, fill=TEXT["muted"], anchor="middle", max_width=slot_w - 6)
            if cat.get("sub"):
                self.text(cx, plot_b + 51, str(cat["sub"]), size=10.5, fill=TEXT["meta"], anchor="middle", max_width=slot_w - 4)
        if abs(w - self.content_w) < 2.0:
            self.cursor_y = max(self.cursor_y, y + h + LAYOUT["section_gap"])
        return y + h

    def draw_horizontal_bar_chart(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        rows: Sequence[Dict[str, Any]],
        unit: str = "人天",
    ) -> float:
        """Draw ranked horizontal bar chart (ideal for effort, budget, SLA comparison)."""
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 28, title, size=15.0, weight=700, fill=TEXT["navy"], max_width=w - 40)
        if subtitle:
            self.text(x + 20, y + 47, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40)

        n = len(rows)
        if not n:
            return y + h
        top_y = y + (62.0 if subtitle else 46.0)
        avail_h = h - (top_y - y) - 18.0
        row_step = avail_h / n
        bar_h = min(24.0, max(14.0, row_step * 0.56))

        label_w = min(195.0, max(110.0, max(measure_text(str(r["label"]), 12.0, 600) for r in rows) + 16.0))
        formatted_vals: List[str] = []
        for r in rows:
            val = float(r["value"])
            v_txt = (f"{int(val)}" if val.is_integer() else f"{val:.1f}") + (f" {unit}" if unit else "")
            if r.get("pct"):
                v_txt = f"{v_txt} ({r['pct']})"
            formatted_vals.append(v_txt)
        val_col_w = max(84.0, max(measure_text(v, 11.5, 700) for v in formatted_vals) + 16.0)
        bar_x = x + 20.0 + label_w
        bar_max_w = max(80.0, w - 40.0 - label_w - val_col_w)
        max_v = max(float(r["value"]) for r in rows) or 1.0
        y_ceil, _ = nice_axis_max(max_v, 4)

        # Subtle vertical gridlines
        for frac in (0.25, 0.5, 0.75, 1.0):
            gx = bar_x + bar_max_w * frac
            self.line(gx, top_y - 4, gx, top_y + avail_h - 6, stroke=SURFACES["divider"], stroke_dasharray="3 3")

        for idx, (r, v_txt) in enumerate(zip(rows, formatted_vals)):
            cy = top_y + idx * row_step + row_step / 2.0
            by = cy - bar_h / 2.0
            val = float(r["value"])
            st = resolve_semantic(r.get("status", "baseline"))
            color = r.get("color", DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)] if "status" not in r else st.solid)

            self.text(x + 20, cy + 4, str(r["label"]), size=12.0, weight=600, fill=TEXT["secondary"], max_width=label_w - 10)
            self.rect(bar_x, by, bar_max_w, bar_h, fill="#F1F5F9", rx=4)
            bw = max(4.0, (val / y_ceil) * bar_max_w)
            self.rect(bar_x, by, bw, bar_h, fill=color, rx=4)

            self.text(bar_x + bar_max_w + 10, cy + 4, v_txt, size=11.5, weight=700, fill=TEXT["primary"])
        return y + h

    def draw_donut_chart(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        slices: Sequence[Dict[str, Any]],
        center_value: str = "",
        center_label: str = "",
    ) -> float:
        """Draw vector donut/ring proportion chart with center KPI and right-aligned legend."""
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 28, title, size=15.0, weight=700, fill=TEXT["navy"], max_width=w - 40)
        if subtitle:
            self.text(x + 20, y + 47, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40)

        top_y = y + (62.0 if subtitle else 46.0)
        avail_h = h - (top_y - y) - 18.0
        r_outer = min(avail_h * 0.45, w * 0.21, 96.0)
        r_inner = r_outer * 0.58
        cx = x + 28.0 + r_outer
        cy = top_y + avail_h / 2.0

        total = sum(float(s["value"]) for s in slices) or 1.0
        angle = -math.pi / 2.0
        for idx, sl in enumerate(slices):
            val = float(sl["value"])
            if val <= 0:
                continue
            frac = val / total
            st = resolve_semantic(sl.get("status", "baseline"))
            col = sl.get("color", st.solid if "status" in sl else DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)])
            if frac >= 0.9999:
                self.circle(cx, cy, (r_outer + r_inner) / 2.0, fill="none", stroke=col, stroke_width=r_outer - r_inner)
            else:
                sweep = frac * 2.0 * math.pi
                a1, a2 = angle, angle + sweep
                large = 1 if sweep > math.pi else 0
                x1_o, y1_o = cx + r_outer * math.cos(a1), cy + r_outer * math.sin(a1)
                x2_o, y2_o = cx + r_outer * math.cos(a2), cy + r_outer * math.sin(a2)
                x2_i, y2_i = cx + r_inner * math.cos(a2), cy + r_inner * math.sin(a2)
                x1_i, y1_i = cx + r_inner * math.cos(a1), cy + r_inner * math.sin(a1)
                d = (
                    f"M {fmt(x1_o)},{fmt(y1_o)} "
                    f"A {fmt(r_outer)},{fmt(r_outer)} 0 {large} 1 {fmt(x2_o)},{fmt(y2_o)} "
                    f"L {fmt(x2_i)},{fmt(y2_i)} "
                    f"A {fmt(r_inner)},{fmt(r_inner)} 0 {large} 0 {fmt(x1_i)},{fmt(y1_i)} Z"
                )
                self.path(d, fill=col, stroke="#FFFFFF", stroke_width=2.0)
                angle = a2

        # Center KPI
        if center_value:
            self.text(cx, cy + (2 if center_label else 7), center_value, size=22.0, weight=800, fill=TEXT["navy"], anchor="middle")
        if center_label:
            self.text(cx, cy + 20, center_label, size=11.0, fill=TEXT["caption"], anchor="middle")

        # Right-hand legend
        leg_x = cx + r_outer + 28.0
        leg_w = (x + w - 20.0) - leg_x
        n = len(slices)
        row_h = min(30.0, avail_h / max(1, n))
        ly = cy - (n * row_h) / 2.0 + row_h / 2.0
        for idx, sl in enumerate(slices):
            val = float(sl["value"])
            pct = (val / total) * 100.0
            st = resolve_semantic(sl.get("status", "baseline"))
            col = sl.get("color", st.solid if "status" in sl else DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)])
            self.rect(leg_x, ly - 6, 11, 11, fill=col, rx=3)
            self.text(leg_x + 18, ly + 4, str(sl["label"]), size=12.0, weight=600, fill=TEXT["secondary"], max_width=leg_w - 92)
            v_str = sl.get("display") or (f"{int(val)}" if val.is_integer() else f"{val:.1f}")
            self.text(x + w - 22, ly + 4, f"{v_str} · {pct:.1f}%", size=11.5, weight=700, fill=TEXT["primary"], anchor="end")
            ly += row_h
        return y + h

    # --- 12. Comparison / Evaluation Table with Inline Heatbars --------------
    def draw_comparison_table(
        self,
        x: float,
        y: float,
        w: float,
        title: str,
        subtitle: str,
        columns: Sequence[Dict[str, Any]],
        rows: Sequence[Sequence[Any]],
        row_h: float = 38.0,
    ) -> float:
        """Draw enterprise comparison / workload matrix table inside a white card.

        - `columns`: [{"title": "子系统", "ratio": 1.6, "align": "start"}, ...]
        - Cell values may be:
            - plain string
            - {"pill": "P0", "status": "rose"}  -> opt-in semantic status pill
            - {"bar": 75, "max": 100, "label": "75 人天", "status": "default"} -> inline heatbar
            - {"text": "主标题", "bold": True, "color": "#1E3A5F"}
        """
        hdr_bar_h = 34.0
        top_offset = 62.0 if subtitle else 46.0
        card_h = top_offset + hdr_bar_h + len(rows) * row_h + 18.0
        self.rect(x, y, w, card_h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 28, title, size=15.5, weight=700, fill=TEXT["navy"], max_width=w - 40)
        if subtitle:
            self.text(x + 20, y + 48, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40)

        tx = x + 20.0
        tw = w - 40.0
        ty = y + top_offset
        col_spans = self.col_rects([c.get("ratio", 1.0) for c in columns], gap=0.0, x=tx, width=tw)

        # Navy table header
        self.path(top_rounded_rect_path(tx, ty, tw, hdr_bar_h, 6.0), fill="#1B365D")
        for (cx, cw), col in zip(col_spans, columns):
            align = col.get("align", "start")
            anchor = "middle" if align == "center" else ("end" if align == "end" else "start")
            px = cx + cw / 2.0 if align == "center" else (cx + cw - 12 if align == "end" else cx + 12)
            self.text(px, ty + 22, str(col["title"]), size=12.0, weight=700, fill="#FFFFFF", anchor=anchor, max_width=cw - 16)

        ry = ty + hdr_bar_h
        for r_idx, row in enumerate(rows):
            bg = "#FFFFFF" if r_idx % 2 == 0 else "#F8FBFF"
            self.rect(tx, ry, tw, row_h, fill=bg)
            self.line(tx, ry + row_h, tx + tw, ry + row_h, stroke=SURFACES["divider"])
            for (cx, cw), col, cell in zip(col_spans, columns, row):
                align = col.get("align", "start")
                if isinstance(cell, dict) and "pill" in cell:
                    st = resolve_semantic(cell.get("status", "baseline"))
                    pw = min(cw - 16, max(58.0, measure_text(str(cell["pill"]), 11.5, 600) + 18.0))
                    px = cx + (cw - pw) / 2.0 if align == "center" else (cx + cw - pw - 10 if align == "end" else cx + 10)
                    self.draw_pill(px, ry + (row_h - 24) / 2.0, pw, str(cell["pill"]), status=st.key, h=24.0, font_size=11.5)
                elif isinstance(cell, dict) and "bar" in cell:
                    val = float(cell["bar"])
                    mx = float(cell.get("max", 100.0)) or 1.0
                    st = resolve_semantic(cell.get("status", "default"))
                    col_fill = cell.get("color", st.solid if st.key != "default" else "#2563EB")
                    lbl = str(cell.get("label", f"{val:g}"))
                    lbl_w = max(56.0, measure_text(lbl, 11.5, 700) + 10.0)
                    bar_w = max(30.0, cw - lbl_w - 24.0)
                    bx = cx + 10.0
                    by = ry + (row_h - 10.0) / 2.0
                    self.rect(bx, by, bar_w, 10.0, fill="#E2E8F0", rx=5)
                    self.rect(bx, by, max(4.0, min(1.0, val / mx) * bar_w), 10.0, fill=col_fill, rx=5)
                    self.text(bx + bar_w + 8, ry + row_h / 2.0 + 4, lbl, size=11.5, weight=700, fill=TEXT["primary"])
                elif isinstance(cell, dict):
                    anchor = "middle" if align == "center" else ("end" if align == "end" else "start")
                    px = cx + cw / 2.0 if align == "center" else (cx + cw - 12 if align == "end" else cx + 12)
                    self.text(
                        px, ry + row_h / 2.0 + 4, str(cell.get("text", "")),
                        size=12.0, weight=700 if cell.get("bold") else 400,
                        fill=cell.get("color", TEXT["primary"]), anchor=anchor, max_width=cw - 20,
                    )
                else:
                    anchor = "middle" if align == "center" else ("end" if align == "end" else "start")
                    px = cx + cw / 2.0 if align == "center" else (cx + cw - 12 if align == "end" else cx + 12)
                    self.text(px, ry + row_h / 2.0 + 4, str(cell), size=12.0, fill=TEXT["secondary"], anchor=anchor, max_width=cw - 20)
            ry += row_h

        # Outer border around table
        self.rect(tx, ty, tw, hdr_bar_h + len(rows) * row_h, fill="none", stroke=SURFACES["card_border"], rx=6)
        if abs(w - self.content_w) < 2.0:
            self.cursor_y = max(self.cursor_y, y + card_h + LAYOUT["section_gap"])
        return y + card_h

    # --- 13. Roadmap / Milestone Timeline ------------------------------------
    def draw_roadmap(
        self,
        title: str,
        subtitle: str,
        phases: Sequence[Dict[str, Any]],
        tracks: Sequence[Dict[str, Any]],
        track_h: float = 76.0,
    ) -> float:
        """Draw multi-track phased delivery roadmap with bars and milestone diamonds.

        - `phases`: [{"label": "Q1 · 底座夯实", "sub": "1月–3月"}, ...]
        - `tracks`: [{"label": "核心交易", "sub": "D01 / D02", "color": "#1D4ED8",
                      "items": [{"start": 0.0, "end": 1.6, "label": "核心引擎交付", "status": "emerald", "milestone": True}]}]
          where `start`/`end` are in phase units (0 .. len(phases)).
        """
        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        n_phases = len(phases)
        header_row_h = 46.0
        card_h = 64.0 + header_row_h + len(tracks) * (track_h + 10.0) + 14.0
        self.rect(x, y, w, card_h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        self.text(x + 20, y + 30, title, size=15.5, weight=700, fill=TEXT["navy"], max_width=w * 0.6)
        if subtitle:
            self.text(x + w - 20, y + 30, subtitle, size=12.0, fill=TEXT["caption"], anchor="end", max_width=w * 0.4)

        left_col_w = 176.0
        grid_x = x + 20.0 + left_col_w + 10.0
        grid_w = (x + w - 20.0) - grid_x
        phase_w = grid_w / max(1, n_phases)
        py = y + 50.0

        # Phase chevron/header strip
        self.rect(x + 20, py, left_col_w, header_row_h, fill="#1B365D", rx=7)
        self.text(x + 20 + left_col_w / 2.0, py + 28, "建设泳道 / 阶段", size=12.5, weight=700, fill="#FFFFFF", anchor="middle")
        for idx, ph in enumerate(phases):
            px = grid_x + idx * phase_w
            bg = "#1E4273" if idx % 2 == 0 else "#285894"
            self.rect(px + 2, py, phase_w - 4, header_row_h, fill=bg, rx=7)
            self.text(px + phase_w / 2.0, py + 20, str(ph["label"]), size=12.5, weight=700, fill="#FFFFFF", anchor="middle", max_width=phase_w - 14)
            if ph.get("sub"):
                self.text(px + phase_w / 2.0, py + 37, str(ph["sub"]), size=10.5, fill="#CBD8EC", anchor="middle")

        # Pass 1: Track label boxes & lane backgrounds
        tracks_top = py + header_row_h + 10.0
        tracks_bot = tracks_top + len(tracks) * (track_h + 10.0) - 10.0
        ty = tracks_top
        for t_idx, tr in enumerate(tracks):
            col = tr.get("color", DOMAIN_ACCENTS[t_idx % len(DOMAIN_ACCENTS)])
            self.rect(x + 20, ty, left_col_w, track_h, fill=SURFACES["subpanel"], stroke=SURFACES["subpanel_border"], rx=7)
            self.rect(x + 20, ty, 5, track_h, fill=col, rx=2.5)
            self.text(x + 34, ty + track_h / 2.0 - (3 if tr.get("sub") else -4), str(tr["label"]), size=13.0, weight=700, fill=TEXT["primary"], max_width=left_col_w - 22)
            if tr.get("sub"):
                self.text(x + 34, ty + track_h / 2.0 + 16, str(tr["sub"]), size=11.0, fill=TEXT["caption"], max_width=left_col_w - 22)
            lane_bg = SURFACES["well"] if t_idx % 2 == 0 else SURFACES["subpanel"]
            self.rect(grid_x, ty, grid_w, track_h, fill=lane_bg, stroke=SURFACES["divider"], rx=7)
            ty += track_h + 10.0

        # Pass 2: Full-height dashed vertical phase guide lines on top of lane backgrounds
        for idx in range(1, n_phases):
            gx = grid_x + idx * phase_w
            self.line(gx, tracks_top, gx, tracks_bot, stroke="#CBD5E1", stroke_dasharray="4 3")

        # Pass 3: Deliverable bars & milestone diamonds on top of guides
        ty = tracks_top
        for tr in tracks:
            items = sorted(tr.get("items", []), key=lambda it: float(it["start"]))
            lanes_end: List[float] = []
            placed: List[Tuple[int, Dict[str, Any]]] = []
            for it in items:
                s0 = float(it["start"])
                slot = None
                for li, end_pos in enumerate(lanes_end):
                    if s0 >= end_pos - 0.02:
                        slot = li
                        lanes_end[li] = float(it["end"])
                        break
                if slot is None:
                    slot = len(lanes_end)
                    lanes_end.append(float(it["end"]))
                placed.append((slot, it))

            n_sub = max(1, len(lanes_end))
            bar_h = min(30.0, (track_h - 14.0 - 6.0 * (n_sub - 1)) / n_sub)
            start_sub_y = ty + (track_h - (n_sub * bar_h + (n_sub - 1) * 6.0)) / 2.0

            for slot, it in placed:
                s0 = max(0.0, float(it["start"]))
                e0 = min(float(n_phases), float(it["end"]))
                bx = grid_x + s0 * phase_w + 5.0
                bw = max(40.0, (e0 - s0) * phase_w - 10.0)
                by = start_sub_y + slot * (bar_h + 6.0)
                st = resolve_semantic(it.get("status", "baseline"))
                self.rect(bx, by, bw, bar_h, fill=st.fill, stroke=st.stroke, stroke_width=1.2, rx=6)
                self.rect(bx, by, 4, bar_h, fill=st.solid, rx=2)
                self.text(bx + 11, by + bar_h * 0.67, str(it["label"]), size=11.5, weight=600, fill=st.text, max_width=bw - 20)
                if it.get("milestone"):
                    mx = bx + bw - 2.0
                    my = by + bar_h / 2.0
                    r = 6.5
                    self.path(
                        f"M {fmt(mx)},{fmt(my - r)} L {fmt(mx + r)},{fmt(my)} L {fmt(mx)},{fmt(my + r)} L {fmt(mx - r)},{fmt(my)} Z",
                        fill=st.solid, stroke="#FFFFFF", stroke_width=1.5,
                    )
            ty += track_h + 10.0

        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    # --- 14. Topology Nodes & Smart Connectors -------------------------------
    def draw_topology_node(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str = "",
        badge: str = "",
        accent: str = "#2563EB",
        icon: Optional[str] = None,
        status: Optional[str] = None,
    ) -> Dict[str, Tuple[float, float]]:
        """Draw a crisp topology/architecture node and return anchor ports."""
        if status:
            st = resolve_semantic(status)
            bg, bd, fg = st.panel_fill, st.stroke, st.text
            bar_col = st.solid
        else:
            bg, bd, fg = "#FFFFFF", accent, TEXT["primary"]
            bar_col = accent

        self.rect(x, y, w, h, fill=bg, stroke=bd, stroke_width=1.3, rx=8, shadow=True)
        self.rect(x, y, w, 4, fill=bar_col, rx=2)
        tx = x + 12.0
        if icon:
            self.draw_icon(icon, x + 11, y + 14, size=16.0, color=bar_col)
            tx = x + 33.0
        badge_w = 0.0
        if badge:
            badge_w = measure_text(badge, 10.0, 700) + 12.0
            self.rect(x + w - badge_w - 8, y + 12, badge_w, 18, fill=bar_col, fill_opacity=0.14, rx=9)
            self.text(x + w - badge_w / 2.0 - 8, y + 24.5, badge, size=10.0, weight=700, fill=bar_col, anchor="middle")
        self.text(tx, y + 26, title, size=12.5, weight=700, fill=fg, max_width=w - (tx - x) - badge_w - 14)
        if subtitle:
            self.text_wrapped(x + 12, y + 45, subtitle, max_width=w - 24, size=11.0, fill=TEXT["caption"], max_lines=2, line_height=15.0)
        return {
            "top": (x + w / 2.0, y),
            "bottom": (x + w / 2.0, y + h),
            "left": (x, y + h / 2.0),
            "right": (x + w, y + h / 2.0),
        }

    def draw_connector(
        self,
        p1: Tuple[float, float],
        p2: Tuple[float, float],
        color: str = "#2563EB",
        arrow: str = "arrBlue",
        style: str = "bezier",  # "straight" | "bezier" | "elbow"
        label: str = "",
        dashed: bool = False,
        stroke_width: float = 1.8,
    ) -> None:
        """Draw crisp labeled connector arrow between two topology anchors."""
        x1, y1 = p1
        x2, y2 = p2
        dash = "5 3" if dashed else None
        if style == "straight":
            self.line(x1, y1, x2, y2, stroke=color, stroke_width=stroke_width, stroke_dasharray=dash, marker_end=arrow)
            mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        elif style == "elbow":
            mid_x = (x1 + x2) / 2.0
            d = f"M {fmt(x1)},{fmt(y1)} H {fmt(mid_x)} V {fmt(y2)} H {fmt(x2)}"
            self.path(d, stroke=color, stroke_width=stroke_width, stroke_dasharray=dash, marker_end=arrow)
            mx, my = mid_x, (y1 + y2) / 2.0
        else:
            dx = (x2 - x1) * 0.45
            d = f"M {fmt(x1)},{fmt(y1)} C {fmt(x1 + dx)},{fmt(y1)} {fmt(x2 - dx)},{fmt(y2)} {fmt(x2)},{fmt(y2)}"
            self.path(d, stroke=color, stroke_width=stroke_width, stroke_dasharray=dash, marker_end=arrow)
            mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0

        if label:
            lw = measure_text(label, 10.5, 600) + 14.0
            self.rect(mx - lw / 2.0, my - 10.0, lw, 20.0, fill="#FFFFFF", stroke=color, stroke_width=1.0, rx=10)
            self.text(mx, my + 3.5, label, size=10.5, weight=600, fill=color, anchor="middle")

    # --- 14b. General Section Card & Before/After Evolution Panel ------------
    def draw_section_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str = "",
        right_text: str = "",
        accent: Optional[str] = None,
        icon: Optional[str] = None,
    ) -> Tuple[float, float, float, float]:
        """Draw a standard elevated white section card and return inner box `(ix, iy, iw, ih)`."""
        self.rect(x, y, w, h, fill="#FFFFFF", stroke=SURFACES["card_border"], stroke_width=1.2, rx=10, shadow=True)
        if accent:
            self.rect(x, y, w, 4.0, fill=accent, rx=2)
        tx = x + 20.0
        if icon:
            self.draw_icon(icon, x + 20.0, y + 16.0, size=18.0, color=accent or TEXT["navy"])
            tx = x + 44.0
        right_w = measure_text(right_text, 12.0) + 16.0 if right_text else 0.0
        self.text(tx, y + 30.0, title, size=15.5, weight=700, fill=TEXT["navy"], max_width=w - (tx - x) - 20.0 - right_w)
        if right_text:
            self.text(x + w - 20.0, y + 30.0, right_text, size=12.0, fill=TEXT["caption"], anchor="end")
        top_offset = 46.0
        if subtitle:
            self.text(x + 20.0, y + 50.0, subtitle, size=11.5, fill=TEXT["caption"], max_width=w - 40.0)
            top_offset = 64.0
        return (x + 20.0, y + top_offset, w - 40.0, h - top_offset - 18.0)

    def draw_before_after(
        self,
        title: str,
        subtitle: str,
        before: Dict[str, Any],
        after: Dict[str, Any],
        bridge_label: str = "演进方向",
        height: float = 280.0,
    ) -> float:
        """Draw Before/After (现状 vs 目标) transformation comparison card.

        `before` / `after`:
          {"title": "现状痛点（改造前）", "status": "new"|"neutral"|"upgrade"|"baseline",
           "items": [{"tag": "痛点1", "title": "...", "desc": "..."}, ...]}
        """
        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        ix, iy, iw, ih = self.draw_section_card(x, y, w, height, title, subtitle)
        bridge_w = 88.0
        panel_w = (iw - bridge_w) / 2.0

        for side_idx, (px, panel) in enumerate([(ix, before), (ix + panel_w + bridge_w, after)]):
            st = resolve_semantic(panel.get("status", "neutral" if side_idx == 0 else "upgrade"))
            self.rect(px, iy, panel_w, ih, fill=st.panel_fill, stroke=st.panel_stroke, stroke_width=1.2, rx=8)
            self.path(top_rounded_rect_path(px, iy, panel_w, 36.0, 8.0), fill=f"url(#{st.header_grad})")
            self.text(px + 14, iy + 23, str(panel["title"]), size=13.5, weight=700, fill="#FFFFFF", max_width=panel_w - 28)

            items = panel.get("items", [])
            if items:
                gap = 8.0
                row_h = min(54.0, (ih - 48.0 - gap * (len(items) - 1)) / len(items))
                ry = iy + 44.0
                for it in items:
                    self.rect(px + 12, ry, panel_w - 24, row_h, fill="#FFFFFF", stroke=st.stroke, stroke_width=1.0, rx=6)
                    tag = str(it.get("tag", ""))
                    tx = px + 22.0
                    if tag:
                        tw = max(48.0, measure_text(tag, 10.5, 700) + 14.0)
                        self.rect(px + 20, ry + 8, tw, 20, fill=st.fill, stroke=st.stroke, rx=4)
                        self.text(px + 20 + tw / 2.0, ry + 22, tag, size=10.5, weight=700, fill=st.text, anchor="middle")
                        tx = px + 20 + tw + 10.0
                    self.text(tx, ry + 22, str(it["title"]), size=12.2, weight=700, fill=TEXT["primary"], max_width=(px + panel_w - 22) - tx)
                    if it.get("desc"):
                        self.text(px + 20, ry + row_h - 10, str(it["desc"]), size=11.0, fill=TEXT["muted"], max_width=panel_w - 40)
                    ry += row_h + gap

        # Center transformation bridge arrow + pill
        bx_mid = ix + panel_w + bridge_w / 2.0
        by_mid = iy + ih / 2.0
        self.line(ix + panel_w + 8, by_mid, ix + panel_w + bridge_w - 10, by_mid, stroke="#1E4273", stroke_width=3.0, marker_end="arrNavy")
        if bridge_label:
            bw = min(bridge_w - 8, max(64.0, measure_text(bridge_label, 11.0, 700) + 14.0))
            self.rect(bx_mid - bw / 2.0, by_mid - 26, bw, 22, fill="#1E4273", rx=11)
            self.text(bx_mid, by_mid - 11.5, bridge_label, size=10.5, weight=700, fill="#FFFFFF", anchor="middle")

        self.cursor_y = y + height + LAYOUT["section_gap"]
        return self.cursor_y

    # --- 15. Finalize & Export SVG -------------------------------------------
    def finalize(self, bottom_pad: float = LAYOUT["pad_bottom"]) -> int:
        """Auto-fit canvas height cleanly to rendered content so nothing clips."""
        target = int(math.ceil(max(self._max_y, self.cursor_y) + bottom_pad))
        self.height = target
        return self.height

    def _build_defs(self) -> str:
        lines = ["<defs>"]
        # Theme master gradients
        lines.append('  <linearGradient id="hdrGrad" x1="0%" y1="0%" x2="100%" y2="0%">')
        for off, col in self.theme.hdr_stops:
            lines.append(f'    <stop offset="{off}" stop-color="{col}"/>')
        lines.append("  </linearGradient>")

        lines.append('  <linearGradient id="layerGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
        for off, col in self.theme.layer_stops:
            lines.append(f'    <stop offset="{off}" stop-color="{col}"/>')
        lines.append("  </linearGradient>")

        for lt_key, lt in LAYER_THEMES.items():
            if lt_key == "navy":
                continue
            lines.append(f'  <linearGradient id="layerGrad_{lt_key}" x1="0%" y1="0%" x2="0%" y2="100%">')
            for off, col in lt.spine_stops:
                lines.append(f'    <stop offset="{off}" stop-color="{col}"/>')
            lines.append("  </linearGradient>")

        lines.append('  <linearGradient id="opsGrad" x1="0%" y1="0%" x2="0%" y2="100%">')
        for off, col in self.theme.ops_stops:
            lines.append(f'    <stop offset="{off}" stop-color="{col}"/>')
        lines.append("  </linearGradient>")

        # Semantic column banner gradients
        for gid, (c0, c1) in BANNER_GRADIENTS.items():
            lines.append(f'  <linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%">')
            lines.append(f'    <stop offset="0%" stop-color="{c0}"/>')
            lines.append(f'    <stop offset="100%" stop-color="{c1}"/>')
            lines.append("  </linearGradient>")

        # Standard soft shadow
        lines.append('  <filter id="cardShadow" x="-2%" y="-2%" width="104%" height="108%">')
        lines.append(
            f'    <feDropShadow dx="0" dy="2" stdDeviation="3" '
            f'flood-color="{SURFACES["shadow_color"]}" flood-opacity="{SURFACES["shadow_opacity"]}"/>'
        )
        lines.append("  </filter>")

        # Arrow markers
        for mid, col in ARROW_MARKERS.items():
            lines.append(
                f'  <marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" '
                f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            )
            lines.append(f'    <path d="M 0 1 L 9 5 L 0 9 z" fill="{col}"/>')
            lines.append("  </marker>")

        for extra in self.extra_defs:
            lines.append("  " + extra)
        lines.append("</defs>")
        return "\n".join(lines)

    def to_svg(self) -> str:
        header = (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}">'
        )
        bg = f'<rect width="{self.width}" height="{self.height}" fill="{self.theme.canvas_bg}"/>'
        return "\n".join([header, self._build_defs(), bg, *self.elements, "</svg>"])

    def save(self, svg_path: Union[str, Path], auto_height: bool = True) -> Path:
        if auto_height:
            self.finalize()
        out = Path(svg_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(self.to_svg(), encoding="utf-8")
        return out
