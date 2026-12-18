#!/usr/bin/env python3
"""Safe Surgical Editor & Structure Extractor for Infographic Studio SVGs.

Enables lossless, style-consistent modifications to existing `.svg` infographics
even when the original `.py` generator script is unavailable.

Subcommands:
  inspect <svg>          List all text nodes, enclosing pills, semantic statuses & fit margins
  extract-outline <svg>  Group all text & statuses spatially by major card (for structured rebuilds)
  replace-text <svg>     Replace text with CJK-aware pill auto-resizing & neighbor collision guard
  set-status <svg>       Atomically recolor a pill/chip to a frozen semantic status (+ mini-badge sync)
  batch <svg>            Apply multiple replace-text / set-status edits from a JSON ops file

Always run `render_and_verify.py <svg> --strict --inspect-layout` after editing!
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from design_tokens import SEMANTIC_STYLES, resolve_semantic  # noqa: E402
from infographic_kit import fmt, measure_text  # noqa: E402

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def _tag(el: ET.Element) -> str:
    return el.tag.split("}", 1)[-1] if "}" in el.tag else el.tag


def _f(val: Optional[str], default: float = 0.0) -> float:
    if val is None:
        return default
    try:
        return float(str(val).replace("px", "").strip())
    except ValueError:
        return default


def _detect_status(fill: str, stroke: str, text_fill: str) -> str:
    fl, sl, tl = (fill or "").lower(), (stroke or "").lower(), (text_fill or "").lower()
    for key, st in SEMANTIC_STYLES.items():
        if fl == st.fill.lower() and (not sl or sl == st.stroke.lower() or tl == st.text.lower()):
            return key
    for key, st in SEMANTIC_STYLES.items():
        if fl == st.panel_fill.lower() and sl == st.panel_stroke.lower():
            return key
    return "custom"


@dataclass
class TextEntry:
    idx: int
    child_pos: int
    text_el: ET.Element
    text: str
    x: float
    y: float
    fs: float
    fw: int
    anchor: str
    fill: str
    pill_pos: Optional[int] = None
    pill_el: Optional[ET.Element] = None
    badge_rect_pos: Optional[int] = None
    badge_rect_el: Optional[ET.Element] = None
    badge_text_pos: Optional[int] = None
    badge_text_el: Optional[ET.Element] = None
    role: str = "text"
    status: str = "custom"


def _analyze_svg(root: ET.Element) -> Tuple[float, float, List[TextEntry], List[Tuple[int, ET.Element]]]:
    w = _f(root.attrib.get("width"), 1600.0)
    h = _f(root.attrib.get("height"), 1000.0)
    children = list(root)
    rect_list: List[Tuple[int, ET.Element, float, float, float, float]] = []

    for pos, el in enumerate(children):
        if _tag(el) == "rect":
            rx, ry = _f(el.attrib.get("x")), _f(el.attrib.get("y"))
            rw, rh = _f(el.attrib.get("width")), _f(el.attrib.get("height"))
            if rw > 0 and rh > 0 and not (rx == 0 and ry == 0 and abs(rw - w) < 2 and abs(rh - h) < 2):
                rect_list.append((pos, el, rx, ry, rw, rh))

    # Track mini-badge text indices so we attach them to their parent pill instead of listing twice
    consumed_badge_positions: set[int] = set()
    entries: List[TextEntry] = []
    t_idx = 0

    for pos, el in enumerate(children):
        if _tag(el) != "text" or pos in consumed_badge_positions:
            continue
        txt = "".join(el.itertext())
        tx = _f(el.attrib.get("x"))
        ty = _f(el.attrib.get("y"))
        fs = _f(el.attrib.get("font-size"), 12.0)
        fw = int(_f(el.attrib.get("font-weight"), 400))
        anchor = el.attrib.get("text-anchor", "start")
        tfill = el.attrib.get("fill", "")

        entry = TextEntry(
            idx=t_idx,
            child_pos=pos,
            text_el=el,
            text=txt,
            x=tx,
            y=ty,
            fs=fs,
            fw=fw,
            anchor=anchor,
            fill=tfill,
        )

        # Find tightest preceding rect containing this text center
        cy = ty - fs * 0.35
        pill_cand: Optional[Tuple[int, ET.Element, float, float, float, float]] = None
        best_area = 1e18
        for rpos, rel, rx, ry, rw, rh in rect_list:
            if rpos > pos:
                break
            if rx - 2 <= tx <= rx + rw + 2 and ry - 2 <= cy <= ry + rh + 2 and rw >= 24 and rh >= 16:
                area = rw * rh
                if area < best_area:
                    best_area = area
                    pill_cand = (rpos, rel, rx, ry, rw, rh)

        if pill_cand is not None:
            rpos, rel, rx, ry, rw, rh = pill_cand
            if rh <= 44 and rw < w * 0.55:
                entry.pill_pos = rpos
                entry.pill_el = rel
                entry.status = _detect_status(rel.attrib.get("fill", ""), rel.attrib.get("stroke", ""), tfill)
                entry.role = "pill"

                # Check if immediately followed by an inline white mini-badge (rect + text) inside same pill
                if pos + 2 < len(children):
                    nxt1, nxt2 = children[pos + 1], children[pos + 2]
                    if _tag(nxt1) == "rect" and _tag(nxt2) == "text":
                        bx, by = _f(nxt1.attrib.get("x")), _f(nxt1.attrib.get("y"))
                        bw, bh = _f(nxt1.attrib.get("width")), _f(nxt1.attrib.get("height"))
                        if (
                            bx >= rx and bx + bw <= rx + rw + 2
                            and by >= ry and by + bh <= ry + rh + 2
                            and bh <= 22 and bw <= 64
                        ):
                            entry.badge_rect_pos = pos + 1
                            entry.badge_rect_el = nxt1
                            entry.badge_text_pos = pos + 2
                            entry.badge_text_el = nxt2
                            entry.role = "tagged-pill"
                            consumed_badge_positions.add(pos + 2)
            elif ry < 110 and fs >= 20:
                entry.role = "hero-title"
            elif fs >= 22:
                entry.role = "kpi-value"
            elif fs >= 14.5:
                entry.role = "section-title"

        entries.append(entry)
        t_idx += 1

    all_rects = [(p, el) for p, el, *_ in rect_list]
    return w, h, entries, all_rects


def _find_right_neighbor_x(
    pill_el: ET.Element, pill_pos: int, root: ET.Element, canvas_w: float
) -> float:
    """Return left X of the nearest same-row sibling rect to the right of pill_el."""
    rx = _f(pill_el.attrib.get("x"))
    ry = _f(pill_el.attrib.get("y"))
    rw = _f(pill_el.attrib.get("width"))
    rh = _f(pill_el.attrib.get("height"))
    r_right = rx + rw
    nearest = canvas_w - 24.0

    # Also clamp against the enclosing parent container's right edge!
    for pos, el in enumerate(list(root)):
        if _tag(el) != "rect" or pos == pill_pos:
            continue
        ox, oy = _f(el.attrib.get("x")), _f(el.attrib.get("y"))
        ow, oh = _f(el.attrib.get("width")), _f(el.attrib.get("height"))
        if ow <= 0 or oh <= 0:
            continue
        # Enclosing parent container
        if ox <= rx - 2 and oy <= ry - 2 and ox + ow >= r_right + 2 and oh >= rh + 12:
            nearest = min(nearest, ox + ow - 10.0)
        # Same-row sibling rect strictly to the right
        y_overlap = min(ry + rh, oy + oh) - max(ry, oy)
        if y_overlap > min(rh, oh) * 0.4 and ox >= r_right - 1 and oh <= 48:
            nearest = min(nearest, ox - 6.0)
    return nearest


def _apply_replace_text(
    root: ET.Element,
    old: str,
    new: str,
    index: Optional[int] = None,
    replace_all: bool = False,
    auto_resize: bool = True,
) -> Tuple[int, List[str]]:
    w, _, entries, _ = _analyze_svg(root)
    messages: List[str] = []
    targets: List[TextEntry] = []

    if index is not None:
        matched = [e for e in entries if e.idx == index]
        if not matched:
            raise ValueError(f"Text index #{index} not found.")
        targets = matched
    else:
        for e in entries:
            if old in e.text:
                targets.append(e)
        if not targets:
            raise ValueError(f"No text element contains '{old}'.")
        if len(targets) > 1 and not replace_all:
            preview = ", ".join(f"#{e.idx}:'{e.text}'" for e in targets[:5])
            raise ValueError(
                f"Ambiguous match ({len(targets)} hits: {preview}). "
                f"Pass --index N for one target or --all to replace all."
            )

    changed = 0
    for e in targets:
        updated = new if (index is not None and not old) else e.text.replace(old, new)
        if updated == e.text:
            continue
        e.text_el.text = updated
        changed += 1

        # Smart pill width / collision guard
        if e.pill_el is not None:
            rx = _f(e.pill_el.attrib.get("x"))
            rw = _f(e.pill_el.attrib.get("width"))
            new_tw = measure_text(updated, e.fs, e.fw)
            badge_extra = 0.0
            bw = 0.0
            if e.badge_rect_el is not None:
                bw = _f(e.badge_rect_el.attrib.get("width"))
                badge_extra = bw + 14.0
            needed_w = new_tw + 18.0 + badge_extra

            if needed_w > rw - 1.0:
                if not auto_resize:
                    messages.append(
                        f"[WARN] #{e.idx} '{updated}' est_w={needed_w:.1f}px > pill_w={rw:.1f}px (--no-auto-resize)."
                    )
                else:
                    max_right = _find_right_neighbor_x(e.pill_el, e.pill_pos or 0, root, w)
                    avail_w = max_right - rx
                    if needed_w <= avail_w + 0.5:
                        e.pill_el.attrib["width"] = fmt(needed_w)
                        if e.anchor == "middle":
                            e.text_el.attrib["x"] = fmt(rx + needed_w / 2.0)
                        if e.badge_rect_el is not None and e.badge_text_el is not None:
                            new_bx = rx + needed_w - bw - 5.0
                            e.badge_rect_el.attrib["x"] = fmt(new_bx)
                            e.badge_text_el.attrib["x"] = fmt(new_bx + bw / 2.0)
                        messages.append(
                            f"[RESIZED] #{e.idx} pill width {rw:.1f} -> {needed_w:.1f}px cleanly."
                        )
                    else:
                        messages.append(
                            f"[COLLISION_RISK] #{e.idx} '{updated}' needs {needed_w:.1f}px, "
                            f"only {avail_w:.1f}px free before neighbor/border. "
                            f"Shorten wording OR rebuild layout via infographic_kit.py!"
                        )
        messages.append(f"[OK] #{e.idx}: '{e.text}' -> '{updated}'")

    return changed, messages


def _apply_set_status(
    root: ET.Element,
    status: str,
    match: Optional[str] = None,
    index: Optional[int] = None,
    badge: Optional[str] = None,
    remove_badge_on_baseline: bool = False,
) -> Tuple[int, List[str]]:
    _, _, entries, _ = _analyze_svg(root)
    st = resolve_semantic(status)
    messages: List[str] = []

    if index is not None:
        targets = [e for e in entries if e.idx == index]
    elif match:
        targets = [e for e in entries if match in e.text and e.pill_el is not None]
        if not targets:
            targets = [e for e in entries if match in e.text]
    else:
        raise ValueError("Provide either --match or --index.")

    if not targets:
        raise ValueError(f"No matching element found for match='{match}' index={index}.")
    if len(targets) > 1 and index is None:
        # Prefer exact match if one exists
        exact = [e for e in targets if e.text == match]
        if len(exact) == 1:
            targets = exact
        else:
            preview = ", ".join(f"#{e.idx}:'{e.text}'" for e in targets[:5])
            raise ValueError(f"Ambiguous match ({len(targets)} hits: {preview}). Use --index N.")

    changed = 0
    for e in targets:
        if e.pill_el is None:
            raise ValueError(
                f"Element #{e.idx} '{e.text}' is not enclosed by a styled pill/chip rect; "
                f"rebuild via infographic_kit.py for structural changes."
            )
        e.pill_el.attrib["fill"] = st.fill
        e.pill_el.attrib["stroke"] = st.stroke
        e.text_el.attrib["fill"] = st.text
        e.text_el.attrib["font-weight"] = "600" if st.key != "default" else "500"

        if e.badge_rect_el is not None and e.badge_text_el is not None:
            if st.key == "default" and remove_badge_on_baseline and not badge:
                # Remove inline status mini-badge and re-center text inside pill
                root.remove(e.badge_rect_el)
                root.remove(e.badge_text_el)
                rx = _f(e.pill_el.attrib.get("x"))
                rw = _f(e.pill_el.attrib.get("width"))
                e.text_el.attrib["x"] = fmt(rx + rw / 2.0)
                e.text_el.attrib["text-anchor"] = "middle"
                messages.append(f"[BADGE_REMOVED] #{e.idx} converted to clean default pill.")
            else:
                e.badge_text_el.attrib["fill"] = st.text
                if badge is not None:
                    e.badge_text_el.text = badge
                elif st.short_badge:
                    e.badge_text_el.text = st.short_badge

        changed += 1
        messages.append(
            f"[OK] #{e.idx} '{e.text}' status: {e.status} -> {st.key} "
            f"(fill={st.fill}, stroke={st.stroke}, text={st.text})"
        )
    return changed, messages


def cmd_inspect(args: argparse.Namespace) -> int:
    svg_path = Path(args.svg)
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    w, h, entries, _ = _analyze_svg(root)

    if args.filter:
        entries = [e for e in entries if args.filter.lower() in e.text.lower()]

    if args.json:
        payload = {
            "file": svg_path.name,
            "width": w,
            "height": h,
            "count": len(entries),
            "items": [
                {
                    "idx": e.idx,
                    "role": e.role,
                    "status": e.status,
                    "text": e.text,
                    "badge": "".join(e.badge_text_el.itertext()) if e.badge_text_el is not None else None,
                    "x": round(e.x, 1),
                    "y": round(e.y, 1),
                    "font_size": e.fs,
                    "pill_w": round(_f(e.pill_el.attrib.get("width")), 1) if e.pill_el is not None else None,
                }
                for e in entries
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(f"SVG: {svg_path.name} ({w:.0f}x{h:.0f}) | {len(entries)} text elements")
    print("-" * 92)
    for e in entries:
        b_str = f" [{''.join(e.badge_text_el.itertext())}]" if e.badge_text_el is not None else ""
        pw_str = ""
        if e.pill_el is not None:
            pw = _f(e.pill_el.attrib.get("width"))
            est = measure_text(e.text, e.fs, e.fw) + 18.0 + (42.0 if e.badge_rect_el is not None else 0.0)
            pw_str = f" pill_w={pw:.0f} (headroom={pw - est:+.0f}px)"
        print(
            f"#{e.idx:03d} [{e.role:11s} | {e.status:8s}] "
            f"({e.x:6.1f},{e.y:6.1f}) {e.fs:4.1f}px{pw_str}  \"{e.text}\"{b_str}"
        )
    return 0


def cmd_extract_outline(args: argparse.Namespace) -> int:
    svg_path = Path(args.svg)
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    w, h, entries, all_rects = _analyze_svg(root)

    # Identify major shadowed container cards
    cards: List[Tuple[float, float, float, float]] = []
    for _, el in all_rects:
        rw, rh = _f(el.attrib.get("width")), _f(el.attrib.get("height"))
        if el.attrib.get("filter") == "url(#cardShadow)" and rw >= 180 and rh >= 48:
            cards.append((_f(el.attrib.get("x")), _f(el.attrib.get("y")), rw, rh))
    cards.sort(key=lambda c: (round(c[1] / 20.0), c[0]))

    assigned: set[int] = set()
    outline: List[Dict[str, Any]] = []
    for ci, (cx, cy, cw, ch) in enumerate(cards, 1):
        items = []
        for e in entries:
            if e.idx in assigned:
                continue
            if cx - 2 <= e.x <= cx + cw + 2 and cy - 2 <= e.y <= cy + ch + 2:
                assigned.add(e.idx)
                items.append({
                    "idx": e.idx,
                    "role": e.role,
                    "status": e.status,
                    "text": e.text,
                    "badge": "".join(e.badge_text_el.itertext()) if e.badge_text_el is not None else None,
                })
        outline.append({
            "card": ci,
            "bbox": [round(cx), round(cy), round(cw), round(ch)],
            "items": items,
        })

    unassigned = [
        {"idx": e.idx, "role": e.role, "status": e.status, "text": e.text}
        for e in entries if e.idx not in assigned
    ]
    if unassigned:
        outline.append({"card": "canvas_other", "bbox": [0, 0, round(w), round(h)], "items": unassigned})

    if args.json:
        print(json.dumps({"file": svg_path.name, "size": [w, h], "sections": outline}, ensure_ascii=False, indent=2))
        return 0

    print(f"# Extracted Outline: {svg_path.name} ({w:.0f}x{h:.0f})\n")
    for sec in outline:
        print(f"## Card {sec['card']}  bbox={sec['bbox']}")
        for it in sec["items"]:
            st_tag = f" [{it['status']}]" if it["status"] != "custom" else ""
            b_tag = f" ({it['badge']})" if it.get("badge") else ""
            print(f"  - #{it['idx']:03d} {it['role']}{st_tag}: {it['text']}{b_tag}")
        print()
    return 0


def _save_root(root: ET.Element, target: Path) -> None:
    xml_str = ET.tostring(root, encoding="unicode")
    target.write_text(xml_str, encoding="utf-8")


def cmd_replace_text(args: argparse.Namespace) -> int:
    svg_path = Path(args.svg)
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    try:
        changed, msgs = _apply_replace_text(
            root,
            old=args.old or "",
            new=args.new,
            index=args.index,
            replace_all=args.all,
            auto_resize=not args.no_auto_resize,
        )
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    for m in msgs:
        print(m)
    has_collision = any("[COLLISION_RISK]" in m for m in msgs)
    if args.dry_run:
        print(f"[DRY-RUN] {changed} text node(s) would be modified.")
        return 2 if has_collision else 0

    out = Path(args.out) if args.out else svg_path
    _save_root(root, out)
    print(f"[SAVED] {out} ({changed} change(s)). Re-render with render_and_verify.py --strict!")
    return 2 if has_collision else 0


def cmd_set_status(args: argparse.Namespace) -> int:
    svg_path = Path(args.svg)
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    try:
        changed, msgs = _apply_set_status(
            root,
            status=args.status,
            match=args.match,
            index=args.index,
            badge=args.badge,
            remove_badge_on_baseline=args.remove_badge_on_baseline,
        )
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    for m in msgs:
        print(m)
    if args.dry_run:
        print(f"[DRY-RUN] {changed} element(s) would be recolored.")
        return 0

    out = Path(args.out) if args.out else svg_path
    _save_root(root, out)
    print(f"[SAVED] {out} ({changed} change(s)). Re-render with render_and_verify.py --strict!")
    return 0


def cmd_batch(args: argparse.Namespace) -> int:
    svg_path = Path(args.svg)
    root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
    ops = json.loads(Path(args.ops).read_text(encoding="utf-8"))
    total = 0
    collision = False
    for idx, op in enumerate(ops, 1):
        kind = op.get("op")
        try:
            if kind == "replace-text":
                c, msgs = _apply_replace_text(
                    root,
                    old=op.get("old", ""),
                    new=op["new"],
                    index=op.get("index"),
                    replace_all=bool(op.get("all", False)),
                    auto_resize=bool(op.get("auto_resize", True)),
                )
            elif kind == "set-status":
                c, msgs = _apply_set_status(
                    root,
                    status=op["status"],
                    match=op.get("match"),
                    index=op.get("index"),
                    badge=op.get("badge"),
                    remove_badge_on_baseline=bool(op.get("remove_badge_on_baseline", False)),
                )
            else:
                raise ValueError(f"Unknown op '{kind}' at item #{idx}.")
        except Exception as exc:
            print(f"[ERROR] Op #{idx} failed: {exc}", file=sys.stderr)
            return 1
        total += c
        for m in msgs:
            print(f"  (op#{idx}) {m}")
            if "[COLLISION_RISK]" in m:
                collision = True

    if args.dry_run:
        print(f"[DRY-RUN] {total} total change(s) planned.")
        return 2 if collision else 0

    out = Path(args.out) if args.out else svg_path
    _save_root(root, out)
    print(f"[SAVED] {out} ({total} total change(s)). Re-render with render_and_verify.py --strict!")
    return 2 if collision else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Safe surgical SVG editor & extractor for Infographic Studio.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect", help="List text nodes, pills, statuses, and fit headroom")
    p_ins.add_argument("svg")
    p_ins.add_argument("--filter", help="Filter entries by substring")
    p_ins.add_argument("--json", action="store_true")
    p_ins.set_defaults(func=cmd_inspect)

    p_out = sub.add_parser("extract-outline", help="Extract spatial card-grouped outline for rebuilds")
    p_out.add_argument("svg")
    p_out.add_argument("--json", action="store_true")
    p_out.set_defaults(func=cmd_extract_outline)

    p_rep = sub.add_parser("replace-text", help="Replace text with smart pill auto-resize & collision check")
    p_rep.add_argument("svg")
    p_rep.add_argument("--old", help="Text substring to replace (optional when --index is set)")
    p_rep.add_argument("--new", required=True, help="Replacement text")
    p_rep.add_argument("--index", type=int, help="Target text #idx from `inspect`")
    p_rep.add_argument("--all", action="store_true", help="Replace all matching occurrences")
    p_rep.add_argument("--no-auto-resize", action="store_true", help="Keep pill width fixed")
    p_rep.add_argument("--out", help="Optional output SVG path (defaults to in-place)")
    p_rep.add_argument("--dry-run", action="store_true")
    p_rep.set_defaults(func=cmd_replace_text)

    p_st = sub.add_parser("set-status", help="Atomically change a pill's semantic status colors & badge")
    p_st.add_argument("svg")
    p_st.add_argument("--match", help="Text substring inside the target pill")
    p_st.add_argument("--index", type=int, help="Target text #idx from `inspect`")
    p_st.add_argument("--status", required=True, help="default | rose | emerald | amber | slate | violet | teal (legacy aliases also supported)")
    p_st.add_argument("--badge", help="Optional override text for inline mini-badge")
    p_st.add_argument("--remove-badge-on-default", "--remove-badge-on-baseline", dest="remove_badge_on_baseline", action="store_true", help="Remove inline mini-badge when resetting to default")
    p_st.add_argument("--out", help="Optional output SVG path (defaults to in-place)")
    p_st.add_argument("--dry-run", action="store_true")
    p_st.set_defaults(func=cmd_set_status)

    p_bat = sub.add_parser("batch", help="Apply multiple replace-text / set-status ops from a JSON file")
    p_bat.add_argument("svg")
    p_bat.add_argument("--ops", required=True, help="Path to JSON array of operations")
    p_bat.add_argument("--out", help="Optional output SVG path (defaults to in-place)")
    p_bat.add_argument("--dry-run", action="store_true")
    p_bat.set_defaults(func=cmd_batch)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
