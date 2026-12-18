#!/usr/bin/env python3
"""Render SVG infographics to high-DPI PNG (and optional PDF) with automated QA.

Runs a 6-point machine-enforced consistency & layout audit on every SVG:
  1. XML structure & viewBox consistency
  2. Canvas bounds check (zero out-of-frame clipping)
  3. Text-in-container overflow check (calibrated CJK/ASCII width)
  4. Typography & minimum font-size guard
  5. Frozen Design Token palette compliance (flags rogue off-palette colors)
  6. Raster PNG dimension & integrity check

Usage:
  python3 render_and_verify.py path/to/diagram.svg
  python3 render_and_verify.py path/to/folder/ --scale 2 --pdf
  python3 render_and_verify.py path/to/diagram.svg --strict
"""

from __future__ import annotations

import argparse
import re
import shutil
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from design_tokens import get_approved_palette  # noqa: E402
from icon_library import get_brand_logo_colors  # noqa: E402
from infographic_kit import measure_text  # noqa: E402

HEX_RE = re.compile(r"#[0-9a-fA-F]{6}\b")
LOGO_GROUP_RE = re.compile(r'<g\b[^>]*\bdata-logo="[^"]+"[^>]*>.*?</g>', re.DOTALL)


@dataclass
class AuditReport:
    svg_path: Path
    width: float = 0.0
    height: float = 0.0
    png_path: Optional[Path] = None
    pdf_path: Optional[Path] = None
    png_size: Optional[Tuple[int, int]] = None
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    rogue_colors: List[str] = field(default_factory=list)
    text_count: int = 0
    rect_count: int = 0
    min_font: float = 999.0
    max_font: float = 0.0
    max_content_y: float = 0.0
    major_cards: List[Tuple[float, float, float, float]] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


def _strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def _parse_float(val: Optional[str], default: float = 0.0) -> float:
    if val is None:
        return default
    try:
        return float(str(val).replace("px", "").strip())
    except ValueError:
        return default


def _read_png_dimensions(png_path: Path) -> Optional[Tuple[int, int]]:
    """Read PNG (width, height) directly from IHDR chunk (zero external deps)."""
    try:
        with png_path.open("rb") as f:
            sig = f.read(24)
            if len(sig) < 24 or sig[:8] != b"\x89PNG\r\n\x1a\n":
                return None
            w, h = struct.unpack(">II", sig[16:24])
            return (w, h)
    except OSError:
        return None


def audit_svg(svg_path: Path) -> AuditReport:
    report = AuditReport(svg_path=svg_path)
    raw = svg_path.read_text(encoding="utf-8")

    # 1. XML & ViewBox
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        report.errors.append(f"Invalid XML: {exc}")
        return report

    w = _parse_float(root.attrib.get("width"))
    h = _parse_float(root.attrib.get("height"))
    vb = root.attrib.get("viewBox", "")
    if w <= 0 or h <= 0:
        report.errors.append("SVG missing positive numeric width/height attributes.")
        return report
    report.width, report.height = w, h
    if vb:
        parts = [_parse_float(p) for p in vb.replace(",", " ").split()]
        if len(parts) == 4 and (abs(parts[2] - w) > 1 or abs(parts[3] - h) > 1):
            report.warnings.append(f"viewBox ({vb}) differs from width={w}, height={h}.")

    # 2. Signature defs check
    def_ids = {el.attrib.get("id") for el in root.iter() if el.attrib.get("id")}
    if "hdrGrad" not in def_ids:
        report.warnings.append("Missing signature gradient `hdrGrad` (did you use InfographicCanvas?).")
    if "cardShadow" not in def_ids:
        report.warnings.append("Missing signature drop shadow `cardShadow`.")

    # 3. Palette compliance check (brand logo colors allowed strictly inside <g data-logo="...">)
    approved = get_approved_palette()
    brand_allowed = approved | get_brand_logo_colors()
    non_logo_raw = LOGO_GROUP_RE.sub("", raw)
    found_non_logo = {m.group(0).lower() for m in HEX_RE.finditer(non_logo_raw)}
    rogue = sorted(c for c in found_non_logo if c not in approved)
    for m_grp in LOGO_GROUP_RE.finditer(raw):
        for m_hex in HEX_RE.finditer(m_grp.group(0)):
            hx = m_hex.group(0).lower()
            if hx not in brand_allowed and hx not in rogue:
                rogue.append(hx)
    if rogue:
        rogue = sorted(set(rogue))
        report.rogue_colors = rogue
        report.warnings.append(
            f"Off-palette hex colors detected ({len(rogue)}): {', '.join(rogue[:8])}"
            + (" ..." if len(rogue) > 8 else "")
        )

    # 4. Collect rects & check bounds + text overflow + text-to-text collisions
    #    Skip descending into scaled local-coordinate <g data-icon / data-logo> groups.
    rects: List[Tuple[float, float, float, float]] = []
    text_boxes: List[Tuple[float, float, float, float, str]] = []
    out_of_bounds = 0
    tiny_fonts = 0
    overflow_hits: List[str] = []

    def _walk(node: ET.Element) -> None:
        nonlocal out_of_bounds, tiny_fonts
        tag = _strip_ns(node.tag)
        if tag == "g" and ("data-icon" in node.attrib or "data-logo" in node.attrib):
            return
        if tag == "rect":
            rx = _parse_float(node.attrib.get("x"), 0.0)
            ry = _parse_float(node.attrib.get("y"), 0.0)
            rw = _parse_float(node.attrib.get("width"), 0.0)
            rh = _parse_float(node.attrib.get("height"), 0.0)
            if rw > 0 and rh > 0:
                if rx < -2 or ry < -2 or rx + rw > w + 2 or ry + rh > h + 2:
                    out_of_bounds += 1
                if not (rx == 0 and ry == 0 and abs(rw - w) < 2 and abs(rh - h) < 2):
                    rects.append((rx, ry, rw, rh))
                    report.rect_count += 1
                    if ry + rh > report.max_content_y:
                        report.max_content_y = ry + rh
                    if node.attrib.get("filter") == "url(#cardShadow)" and rw >= 200 and rh >= 50:
                        report.major_cards.append((rx, ry, rw, rh))

        elif tag == "text":
            txt = "".join(node.itertext()).strip()
            if txt:
                report.text_count += 1
                tx = _parse_float(node.attrib.get("x"), 0.0)
                ty = _parse_float(node.attrib.get("y"), 0.0)
                fs = _parse_float(node.attrib.get("font-size"), 12.0)
                fw = int(_parse_float(node.attrib.get("font-weight"), 400))
                anchor = node.attrib.get("text-anchor", "start")
                ff = node.attrib.get("font-family", "")

                if fs < report.min_font:
                    report.min_font = fs
                if fs > report.max_font:
                    report.max_font = fs
                if ty + 4 > report.max_content_y:
                    report.max_content_y = ty + 4

                if fs < 9.5:
                    tiny_fonts += 1
                if ff and "PingFang SC" not in ff and "SF Mono" not in ff:
                    report.warnings.append(f"Non-standard font-family on '{txt[:16]}': {ff}")

                tw = measure_text(txt, fs, fw)
                if anchor == "middle":
                    x_left, x_right = tx - tw / 2.0, tx + tw / 2.0
                elif anchor == "end":
                    x_left, x_right = tx - tw, tx
                else:
                    x_left, x_right = tx, tx + tw

                if x_left < -2 or x_right > w + 2 or ty < 0 or ty > h + 2:
                    out_of_bounds += 1
                    overflow_hits.append(f"Canvas edge: '{txt[:18]}' [{x_left:.0f}..{x_right:.0f}] vs W={w:.0f}")
                else:
                    text_boxes.append((x_left, ty - fs * 0.85, x_right, ty + fs * 0.15, txt))
                    cy = ty - fs * 0.35
                    candidates = [
                        r for r in rects
                        if r[0] - 2 <= tx <= r[0] + r[2] + 2
                        and r[1] - 2 <= cy <= r[1] + r[3] + 2
                        and r[2] >= 24
                        and r[3] >= 16
                    ]
                    if candidates:
                        bx, by, bw, bh = min(candidates, key=lambda r: r[2] * r[3])
                        if bw > 14 and (x_left < bx - 6 or x_right > bx + bw + 6):
                            if bh <= 48 and bw < w * 0.6:
                                overflow_hits.append(
                                    f"Pill/box tight fit: '{txt[:20]}' est={tw:.0f}px in box_w={bw:.0f}px"
                                )

        for child in node:
            _walk(child)

    _walk(root)

    # 5. Pairwise text-to-text collision detection
    text_overlaps: List[str] = []
    n_tb = len(text_boxes)
    for i in range(n_tb):
        ax1, ay1, ax2, ay2, atxt = text_boxes[i]
        for j in range(i + 1, n_tb):
            bx1, by1, bx2, by2, btxt = text_boxes[j]
            ox = min(ax2, bx2) - max(ax1, bx1)
            oy = min(ay2, by2) - max(ay1, by1)
            if ox > 3.0 and oy > 3.0:
                text_overlaps.append(f"Text overlap: '{atxt[:16]}' <-> '{btxt[:16]}' ({ox:.0f}x{oy:.0f}px)")

    if out_of_bounds:
        report.errors.append(f"{out_of_bounds} element(s) extend outside SVG canvas bounds ({w:.0f}x{h:.0f}).")
    if text_overlaps:
        report.errors.append(f"{len(text_overlaps)} text-to-text overlap(s): " + "; ".join(text_overlaps[:3]))
    if tiny_fonts:
        report.warnings.append(f"{tiny_fonts} text element(s) have font-size < 9.5px (may look blurry in slides).")
    for hit in overflow_hits[:6]:
        report.warnings.append(hit)
    if len(overflow_hits) > 6:
        report.warnings.append(f"...and {len(overflow_hits) - 6} more tight-fit warnings.")

    return report


def render_svg(
    svg_path: Path,
    png_path: Path,
    scale: float = 2.0,
    pdf_path: Optional[Path] = None,
) -> None:
    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        cmd = [rsvg, "-z", str(scale), str(svg_path), "-o", str(png_path)]
        subprocess.run(cmd, check=True)
        if pdf_path:
            subprocess.run([rsvg, "-f", "pdf", str(svg_path), "-o", str(pdf_path)], check=True)
        return

    # Fallback: Playwright Chromium headless
    try:
        from playwright.sync_api import sync_playwright  # type: ignore

        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        w = int(_parse_float(root.attrib.get("width"), 1600))
        h = int(_parse_float(root.attrib.get("height"), 1000))
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            page.goto(svg_path.resolve().as_uri())
            page.screenshot(path=str(png_path), full_page=True)
            if pdf_path:
                page.pdf(path=str(pdf_path), width=f"{w}px", height=f"{h}px", print_background=True)
            browser.close()
        return
    except Exception as exc:
        raise RuntimeError(
            "Neither `rsvg-convert` (brew install librsvg) nor Playwright Chromium is available."
        ) from exc


def process_file(svg_path: Path, scale: float, export_pdf: bool) -> AuditReport:
    report = audit_svg(svg_path)
    if not report.ok:
        return report

    png_path = svg_path.with_suffix(".png")
    pdf_path = svg_path.with_suffix(".pdf") if export_pdf else None
    try:
        render_svg(svg_path, png_path, scale=scale, pdf_path=pdf_path)
    except Exception as exc:
        report.errors.append(f"Render failed: {exc}")
        return report

    report.png_path = png_path
    report.pdf_path = pdf_path
    if not png_path.exists() or png_path.stat().st_size < 1024:
        report.errors.append("Rendered PNG is missing or suspiciously small (<1KB).")
        return report

    dims = _read_png_dimensions(png_path)
    report.png_size = dims
    expected_w = int(round(report.width * scale))
    expected_h = int(round(report.height * scale))
    if dims and (abs(dims[0] - expected_w) > 2 or abs(dims[1] - expected_h) > 2):
        report.warnings.append(
            f"PNG dimensions {dims[0]}x{dims[1]} differ from expected {expected_w}x{expected_h}."
        )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Render & QA-verify Infographic Studio SVGs.")
    parser.add_argument("target", help="Path to an .svg file or directory containing .svg files")
    parser.add_argument("--scale", type=float, default=2.0, help="PNG zoom scale (default: 2.0 for 2x Retina)")
    parser.add_argument("--pdf", action="store_true", help="Also export vector PDF alongside PNG")
    parser.add_argument("--strict", action="store_true", help="Fail with non-zero exit code on any warning")
    parser.add_argument(
        "--inspect-layout",
        action="store_true",
        help="Print structured text geometry/layout telemetry (ideal for text-only LLM verification)",
    )
    args = parser.parse_args()

    target = Path(args.target)
    if target.is_dir():
        svg_files = sorted(target.glob("*.svg"))
    elif target.is_file():
        svg_files = [target]
    else:
        print(f"[ERROR] Path not found: {target}", file=sys.stderr)
        return 2

    if not svg_files:
        print(f"[ERROR] No .svg files found in {target}", file=sys.stderr)
        return 2

    any_fail = False
    for svg_file in svg_files:
        rep = process_file(svg_file, scale=args.scale, export_pdf=args.pdf)
        status = "PASS" if (rep.ok and (not args.strict or not rep.warnings)) else "FAIL"
        if status == "FAIL":
            any_fail = True
        dim_str = f"{rep.png_size[0]}x{rep.png_size[1]}" if rep.png_size else "N/A"
        kb = (rep.png_path.stat().st_size / 1024.0) if (rep.png_path and rep.png_path.exists()) else 0.0
        print(f"[{status}] {svg_file.name}  SVG={rep.width:.0f}x{rep.height:.0f}  PNG={dim_str} ({kb:.0f} KB)")
        for err in rep.errors:
            print(f"  [ERROR] {err}")
        for warn in rep.warnings:
            print(f"  [WARN]  {warn}")
        if rep.pdf_path and rep.pdf_path.exists():
            print(f"  [PDF]   {rep.pdf_path.name}")
        if args.inspect_layout and rep.width > 0:
            bottom_margin = max(0.0, rep.height - rep.max_content_y)
            fmin = rep.min_font if rep.min_font < 999 else 0.0
            print(
                f"  [LAYOUT] rects={rep.rect_count} texts={rep.text_count} "
                f"fonts={fmin:.1f}..{rep.max_font:.1f}px bottom_margin={bottom_margin:.0f}px "
                f"cards={len(rep.major_cards)} rogue_colors={len(rep.rogue_colors)}"
            )
            for idx, (cx, cy, cw, ch) in enumerate(rep.major_cards[:12], 1):
                print(
                    f"    card[{idx:02d}]: x={cx:.0f}..{cx + cw:.0f} (w={cw:.0f}) "
                    f"y={cy:.0f}..{cy + ch:.0f} (h={ch:.0f})"
                )

    return 1 if any_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
