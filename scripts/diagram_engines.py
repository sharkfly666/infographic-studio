"""Extended Diagram Engines Mixin for Infographic Studio.

Adds 4 first-class mainstream diagram engines locked to the exact same frozen
design tokens (`design_tokens.py`) as the rest of `InfographicCanvas`:
  1. `draw_sequence_diagram`  — Standard UML / System Interaction Sequence Diagram
  2. `draw_flowchart`         — Standard Conditional / Branching Flowchart (LR or TB)
  3. `draw_cross_swimlane`    — BPMN Cross-Lane Collaborative Swimlane Flowchart
  4. `draw_tree_diagram`      — Hierarchical Org / WBS / Capability Mindmap Tree (TB or LR)

All methods mix seamlessly into `InfographicCanvas` so callers use a single
unified API with zero extra imports.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence, Tuple

from design_tokens import (
    ARROW_MARKERS,
    DOMAIN_ACCENTS,
    LAYOUT,
    SURFACES,
    SWIMLANE_THEMES,
    TEXT,
    resolve_semantic,
)


def _arrow_for_status(status: str, fallback: str = "arrBlue") -> Tuple[str, str]:
    """Return (stroke_color, marker_id) matched to visual tone / semantic status."""
    st = resolve_semantic(status)
    mapping = {
        "rose": ("#DC2626", "arrRed"),
        "emerald": ("#059669", "arrGreen"),
        "amber": ("#D97706", "arrAmber"),
        "default": ("#2563EB", "arrBlue"),
        "slate": ("#64748B", "arrSlate"),
        "violet": ("#4F46E5", "arrIndigo"),
        "teal": ("#0D9488", "arrTeal"),
    }
    return mapping.get(st.key, ("#2563EB", fallback))


def _nearest_marker(color: str) -> str:
    """Resolve an official marker ID for a given hex color."""
    c = (color or "").lower()
    for mid, mcol in ARROW_MARKERS.items():
        if mcol.lower() == c:
            return mid
    if c in ("#1d4ed8", "#3b82f6", "#1e40af"):
        return "arrBlue"
    if c in ("#0369a1", "#0284c7"):
        return "arrSky"
    if c in ("#0f766e", "#0d9488"):
        return "arrTeal"
    if c in ("#047857", "#10b981", "#03543f"):
        return "arrGreen"
    if c in ("#b45309", "#f59e0b", "#92400e"):
        return "arrAmber"
    if c in ("#b91c1c", "#ef4444", "#9b1c1c"):
        return "arrRed"
    if c in ("#4338ca", "#6366f1", "#7c3aed"):
        return "arrIndigo"
    return "arrNavy"


class DiagramEnginesMixin:
    """Mixin providing sequence, flowchart, cross-swimlane, and tree engines."""

    # =========================================================================
    # 1. STANDARD INTERACTION SEQUENCE DIAGRAM
    # =========================================================================
    def draw_sequence_diagram(
        self,
        title: str,
        subtitle: str,
        participants: Sequence[Dict[str, Any]],
        steps: Sequence[Dict[str, Any]],
        groups: Optional[Sequence[Dict[str, Any]]] = None,
        activations: Optional[Sequence[Dict[str, Any]]] = None,
        right_text: str = "",
        row_h: float = 50.0,
        mirror_bottom: bool = True,
    ) -> float:
        """Draw a publication-grade UML / system interaction sequence diagram.

        - `participants`:
            [{"id": "web", "title": "多端客户端", "sub": "Web / App",
              "color": "#2563EB", "icon": "users"}, ...]
        - `steps` (1-indexed for groups & activations):
            [{"from": "web", "to": "gw", "label": "POST /orders 提交订单",
              "kind": "sync"|"async"|"return", "status": "baseline",
              "num": 1, "note": "P99 < 30ms"}, ...]
        - `groups` (optional alt/opt/loop/par fragments):
            [{"kind": "alt"|"opt"|"loop"|"par", "label": "库存充足",
              "from_step": 3, "to_step": 6, "from_actor": "gw", "to_actor": "pay",
              "status": "upgrade", "divider_before": 5, "else_label": "库存不足回退"}]
        - `activations` (optional explicit activation bars on lifelines):
            [{"actor": "order", "from_step": 2, "to_step": 7}]
        """
        from infographic_kit import fmt, measure_text, top_rounded_rect_path

        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        n_actors = len(participants)
        if n_actors == 0:
            return self.cursor_y

        has_notes = any(bool(s.get("note")) for s in steps)
        note_col_w = 186.0 if has_notes else 0.0
        actor_h = 54.0
        bot_bar_h = 36.0 if mirror_bottom else 0.0
        top_header_h = 64.0 if subtitle else 46.0

        # Pre-compute vertical Y center for each step (reserve headroom for group headers/dividers & self-calls)
        group_starts = {max(1, int(g.get("from_step", 1))) - 1 for g in (groups or [])}
        group_divs = {int(g["divider_before"]) - 1 for g in (groups or []) if g.get("divider_before") is not None}
        step_ys: List[float] = []
        step_heights: List[float] = []
        cur_rel_y = 26.0
        for idx, stp in enumerate(steps):
            if idx in group_starts:
                cur_rel_y += 28.0
            elif idx in group_divs:
                cur_rel_y += 22.0
            is_self = stp["from"] == stp["to"]
            sh = max(row_h + 12.0, 62.0) if is_self else row_h
            step_ys.append(cur_rel_y + sh * 0.58)
            step_heights.append(sh)
            cur_rel_y += sh
        body_h = cur_rel_y + 22.0

        card_h = top_header_h + actor_h + body_h + bot_bar_h + 22.0
        ix, iy, iw, _ = self.draw_section_card(
            x, y, w, card_h, title, subtitle=subtitle, right_text=right_text, icon="link"
        )

        # Compute actor horizontal slots
        actors_w = iw - note_col_w - (14.0 if has_notes else 0.0)
        slot_w = actors_w / n_actors
        box_w = min(192.0, max(124.0, slot_w - 22.0))
        actor_cx: Dict[str, float] = {}
        actor_col: Dict[str, str] = {}
        actor_idx: Dict[str, int] = {}

        for idx, p in enumerate(participants):
            pid = str(p["id"])
            cx = ix + slot_w * (idx + 0.5)
            col = p.get("color", DOMAIN_ACCENTS[idx % len(DOMAIN_ACCENTS)])
            actor_cx[pid] = cx
            actor_col[pid] = col
            actor_idx[pid] = idx

        lifeline_top = iy + actor_h
        lifeline_bot = lifeline_top + body_h

        # Pass 1: Combined fragment boxes (alt / opt / loop / par) behind lifelines
        group_overlays: List[Tuple[float, float, float, float, Any, Dict[str, Any]]] = []
        if groups:
            for grp in groups:
                s1 = max(1, int(grp.get("from_step", 1))) - 1
                s2 = min(len(steps), int(grp.get("to_step", len(steps)))) - 1
                if s1 > s2 or not steps:
                    continue
                g_status = grp.get("status", "baseline")
                st = resolve_semantic(g_status)
                # Horizontal span from leftmost to rightmost actor in group
                if grp.get("from_actor") and grp.get("to_actor"):
                    a_indices = [actor_idx[grp["from_actor"]], actor_idx[grp["to_actor"]]]
                else:
                    involved = set()
                    for si in range(s1, s2 + 1):
                        involved.add(actor_idx[steps[si]["from"]])
                        involved.add(actor_idx[steps[si]["to"]])
                    a_indices = [min(involved), max(involved)]
                gx1 = ix + slot_w * min(a_indices) + 6.0
                gx2 = ix + slot_w * (max(a_indices) + 1) - 6.0
                gy1 = lifeline_top + step_ys[s1] - step_heights[s1] * 0.58 - 28.0
                gy2 = lifeline_top + step_ys[s2] + step_heights[s2] * 0.42 + 8.0
                gw = gx2 - gx1
                gh = gy2 - gy1

                self.rect(
                    gx1, gy1, gw, gh,
                    fill=st.panel_fill, fill_opacity=0.62,
                    stroke=st.stroke, stroke_width=1.3, stroke_dasharray="6 3", rx=8,
                )
                group_overlays.append((gx1, gy1, gx2, gw, st, grp))

        # Pass 2: Dashed vertical lifelines
        for p in participants:
            cx = actor_cx[str(p["id"])]
            self.line(cx, lifeline_top, cx, lifeline_bot, stroke="#CBD5E1", stroke_width=1.5, stroke_dasharray="5 4")

        # Pass 3: Activation bars on lifelines
        act_list = list(activations) if activations is not None else []
        for act in act_list:
            aid = str(act["actor"])
            if aid not in actor_cx or not steps:
                continue
            s1 = max(1, int(act["from_step"])) - 1
            s2 = min(len(steps), int(act["to_step"])) - 1
            ay1 = lifeline_top + step_ys[s1] - 10.0
            ay2 = lifeline_top + step_ys[s2] + 10.0
            col = act.get("color", actor_col[aid])
            self.rect(
                actor_cx[aid] - 5.5, ay1, 11.0, max(20.0, ay2 - ay1),
                fill=col, fill_opacity=0.18, stroke=col, stroke_width=1.3, rx=3,
            )

        # Pass 3b: Fragment operator tags & condition labels ABOVE lifelines/activations (zero line-through!)
        for gx1, gy1, gx2, gw, st, grp in group_overlays:
            s1 = max(1, int(grp.get("from_step", 1))) - 1
            s2 = min(len(steps), int(grp.get("to_step", len(steps)))) - 1
            op = str(grp.get("kind", "alt")).upper()
            op_w = max(46.0, measure_text(op, 10.5, 700) + 18.0)
            self.path(
                f"M {fmt(gx1)},{fmt(gy1 + 6)} Q {fmt(gx1)},{fmt(gy1)} {fmt(gx1 + 6)},{fmt(gy1)} "
                f"H {fmt(gx1 + op_w)} V {fmt(gy1 + 14)} L {fmt(gx1 + op_w - 8)},{fmt(gy1 + 22)} "
                f"H {fmt(gx1)} Z",
                fill=st.solid,
            )
            self.text(
                gx1 + (op_w - 4) / 2.0, gy1 + 15, op,
                size=10.5, weight=700, fill=st.on_solid, anchor="middle",
            )
            if grp.get("label"):
                lbl_txt = f"[{grp['label']}]"
                lw = min(gw - op_w - 14.0, measure_text(lbl_txt, 11.0, 700) + 12.0)
                self.rect(gx1 + op_w + 4, gy1 + 2, lw, 19.0, fill="#FFFFFF", fill_opacity=0.92, rx=4)
                self.text(gx1 + op_w + 10, gy1 + 15, lbl_txt, size=11.0, weight=700, fill=st.text, max_width=lw - 10)

            div_step = grp.get("divider_before")
            if div_step is not None:
                di = int(div_step) - 1
                if s1 < di <= s2:
                    dy = lifeline_top + step_ys[di] - step_heights[di] * 0.58 - 14.0
                    self.line(gx1, dy, gx2, dy, stroke=st.stroke, stroke_width=1.2, stroke_dasharray="5 3")
                    if grp.get("else_label"):
                        elbl = f"[{grp['else_label']}]"
                        ew = measure_text(elbl, 10.5, 600) + 14.0
                        self.rect(gx1 + 10, dy - 10, ew, 18, fill="#FFFFFF", stroke=st.stroke, rx=4)
                        self.text(gx1 + 17, dy + 3, elbl, size=10.5, weight=600, fill=st.text)

        # Pass 4: Top & bottom participant cards
        for p in participants:
            pid = str(p["id"])
            cx = actor_cx[pid]
            col = actor_col[pid]
            bx = cx - box_w / 2.0
            self.rect(bx, iy, box_w, actor_h, fill="#FFFFFF", stroke=col, stroke_width=1.3, rx=8, shadow=True)
            self.rect(bx, iy, box_w, 4.0, fill=col, rx=2)
            tx = bx + 12.0
            if p.get("icon"):
                self.draw_icon(str(p["icon"]), bx + 11, iy + 14, size=16.0, color=col)
                tx = bx + 33.0
                self.text(tx, iy + 27, str(p["title"]), size=12.8, weight=700, fill=TEXT["primary"], max_width=box_w - 42)
                if p.get("sub"):
                    self.text(tx, iy + 44, str(p["sub"]), size=10.8, fill=TEXT["caption"], max_width=box_w - 42)
            else:
                self.text(cx, iy + (27 if p.get("sub") else 34), str(p["title"]), size=12.8, weight=700, fill=TEXT["primary"], anchor="middle", max_width=box_w - 16)
                if p.get("sub"):
                    self.text(cx, iy + 44, str(p["sub"]), size=10.8, fill=TEXT["caption"], anchor="middle", max_width=box_w - 16)

            if mirror_bottom:
                self.rect(bx, lifeline_bot, box_w, bot_bar_h, fill=SURFACES["subpanel"], stroke=col, stroke_width=1.2, rx=7)
                self.text(cx, lifeline_bot + 22.5, str(p["title"]), size=12.0, weight=700, fill=TEXT["navy"], anchor="middle", max_width=box_w - 14)

        # Pass 5: Messages (arrows, numbered badges, self-calls, right-side notes)
        note_x = ix + actors_w + 14.0
        for idx, stp in enumerate(steps):
            sy = lifeline_top + step_ys[idx]
            f_id, t_id = str(stp["from"]), str(stp["to"])
            x1, x2 = actor_cx[f_id], actor_cx[t_id]
            kind = str(stp.get("kind", "sync")).lower()
            status = stp.get("status", "neutral" if kind == "return" else "baseline")
            stroke_col, marker_id = _arrow_for_status(status)
            if stp.get("color"):
                stroke_col = stp["color"]
                marker_id = _nearest_marker(stroke_col)
            dashed = "5 3" if kind == "return" or stp.get("dashed") else None
            sw = 1.5 if kind == "return" else 1.9
            num = stp.get("num", idx + 1)
            lbl = str(stp.get("label", ""))

            if f_id == t_id:
                # Self-call orthogonal loop to the right of lifeline
                loop_w = 42.0
                loop_h = 22.0
                sx_start = x1 + 6.0
                d = (
                    f"M {fmt(sx_start)},{fmt(sy - 8)} "
                    f"H {fmt(sx_start + loop_w)} "
                    f"V {fmt(sy + loop_h - 8)} "
                    f"H {fmt(sx_start + 3)}"
                )
                self.path(d, stroke=stroke_col, stroke_width=sw, stroke_dasharray=dashed, marker_end=marker_id)
                # Label pill to right of loop
                pill_x = sx_start + loop_w + 8.0
                max_lw = max(80.0, (ix + actors_w) - pill_x - 4.0)
                tw = min(max_lw, measure_text(lbl, 11.5, 600) + 28.0)
                self.rect(pill_x, sy - 9, tw, 22, fill="#FFFFFF", fill_opacity=0.95, stroke=SURFACES["divider"], rx=5)
                self.circle(pill_x + 11, sy + 2, 8.0, fill=stroke_col)
                self.text(pill_x + 11, sy + 5.5, str(num), size=9.8, weight=700, fill="#FFFFFF", anchor="middle")
                self.text(pill_x + 23, sy + 6, lbl, size=11.5, weight=600, fill=TEXT["primary"], max_width=tw - 27)
            else:
                # Offset start/end slightly from lifeline center (outside activation bar)
                dir_sign = 1.0 if x2 > x1 else -1.0
                ax1 = x1 + dir_sign * 7.0
                ax2 = x2 - dir_sign * 9.0
                self.line(ax1, sy, ax2, sy, stroke=stroke_col, stroke_width=sw, stroke_dasharray=dashed, marker_end=marker_id)

                # Message label pill centered cleanly ABOVE arrow (never cut by intermediate lifelines)
                span_w = abs(ax2 - ax1)
                mid_x = (ax1 + ax2) / 2.0
                tag_extra = 38.0 if kind == "async" else 0.0
                max_pill_w = max(90.0, span_w - 16.0)
                raw_pw = measure_text(lbl, 11.5, 600) + 30.0 + tag_extra
                pw = min(max_pill_w, raw_pw)
                px = mid_x - pw / 2.0
                py = sy - 25.0
                self.rect(px, py, pw, 21.0, fill="#FFFFFF", fill_opacity=0.95, stroke=SURFACES["divider"], stroke_width=0.9, rx=5)
                self.circle(px + 11, py + 10.5, 8.0, fill=stroke_col)
                self.text(px + 11, py + 14.0, str(num), size=9.8, weight=700, fill="#FFFFFF", anchor="middle")
                if kind == "async":
                    self.rect(px + pw - 34, py + 3, 30, 15, fill="#FEF3C7", stroke="#FCD34D", rx=3)
                    self.text(px + pw - 19, py + 13.5, "异步", size=9.5, weight=700, fill="#92400E", anchor="middle")
                self.text(
                    px + 23, py + 14.5, lbl, size=11.5, weight=600,
                    fill=TEXT["secondary"] if kind == "return" else TEXT["primary"],
                    max_width=pw - 27.0 - tag_extra,
                )

            # Optional right-side SLA / latency / error annotation
            if has_notes and stp.get("note"):
                n_st = resolve_semantic(stp.get("note_status", status))
                self.rect(note_x, sy - 13, note_col_w, 26, fill=n_st.panel_fill, stroke=n_st.stroke, stroke_width=1.0, rx=5)
                self.text(note_x + 10, sy + 4, str(stp["note"]), size=11.0, weight=600, fill=n_st.text, max_width=note_col_w - 16)

        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    # =========================================================================
    # SHARED FLOWCHART NODE & ORTHOGONAL EDGE HELPERS
    # =========================================================================
    def _draw_flow_node(
        self,
        cx: float,
        cy: float,
        w: float,
        h: float,
        node: Dict[str, Any],
    ) -> Dict[str, Tuple[float, float]]:
        """Render start/end/process/decision/subprocess/io node centered at (cx, cy)."""
        from infographic_kit import fmt, measure_text

        kind = str(node.get("kind", "process")).lower()
        title = str(node.get("title", ""))
        sub = str(node.get("sub", ""))
        status = node.get("status")
        st = resolve_semantic(status or ("special" if kind == "decision" else "baseline"))
        accent = node.get("color", st.solid if status else "#2563EB")
        x = cx - w / 2.0
        y = cy - h / 2.0

        if kind in ("start", "end"):
            nh = min(h, 46.0)
            ny = cy - nh / 2.0
            nw = min(w, max(126.0, measure_text(title, 13.0, 700) + 40.0))
            nx = cx - nw / 2.0
            if kind == "start":
                self.rect(nx, ny, nw, nh, fill="url(#hdrGrad)", rx=nh / 2.0, shadow=True)
                fg = "#FFFFFF"
            else:
                end_fill = st.solid if status else "#059669"
                self.rect(nx, ny, nw, nh, fill=end_fill, rx=nh / 2.0, shadow=True)
                fg = st.on_solid if status else "#FFFFFF"
            self.text(cx, cy + 4.5, title, size=13.0, weight=700, fill=fg, anchor="middle", max_width=nw - 20)
            return {
                "top": (cx, ny),
                "bottom": (cx, ny + nh),
                "left": (nx, cy),
                "right": (nx + nw, cy),
                "center": (cx, cy),
            }

        if kind == "decision":
            # Crisp diamond rhombus inscribed in (w, h)
            dw = min(w, 186.0)
            dh = min(h + 12.0, 86.0)
            dx, dy = dw / 2.0, dh / 2.0
            d = (
                f"M {fmt(cx)},{fmt(cy - dy)} "
                f"L {fmt(cx + dx)},{fmt(cy)} "
                f"L {fmt(cx)},{fmt(cy + dy)} "
                f"L {fmt(cx - dx)},{fmt(cy)} Z"
            )
            fill_c = st.fill if status else "#FEF3C7"
            bd_c = st.solid if status else "#D97706"
            fg_c = st.text if status else "#92400E"
            self.path(d, fill=fill_c, stroke=bd_c, stroke_width=1.6)
            # Subtle inner highlight diamond
            if sub:
                self.text(cx, cy - 3, title, size=12.0, weight=700, fill=fg_c, anchor="middle", max_width=dw * 0.68)
                self.text(cx, cy + 14, sub, size=10.5, weight=500, fill=fg_c, anchor="middle", max_width=dw * 0.60)
            else:
                self.text(cx, cy + 4.5, title, size=12.0, weight=700, fill=fg_c, anchor="middle", max_width=dw * 0.72)
            return {
                "top": (cx, cy - dy),
                "bottom": (cx, cy + dy),
                "left": (cx - dx, cy),
                "right": (cx + dx, cy),
                "center": (cx, cy),
            }

        if kind == "subprocess":
            bg = st.panel_fill if status else "#FFFFFF"
            bd = st.stroke if status else accent
            self.rect(x, y, w, h, fill=bg, stroke=bd, stroke_width=1.4, rx=8, shadow=True)
            self.rect(x, y, w, 4.0, fill=accent, rx=2)
            self.line(x + 10, y + 4, x + 10, y + h, stroke=bd, stroke_width=1.2)
            self.line(x + w - 10, y + 4, x + w - 10, y + h, stroke=bd, stroke_width=1.2)
            self.text(cx, cy - (4 if sub else -4.5), title, size=12.3, weight=700, fill=st.text if status else TEXT["primary"], anchor="middle", max_width=w - 30)
            if sub:
                self.text(cx, cy + 15, sub, size=10.8, fill=TEXT["caption"], anchor="middle", max_width=w - 30)
            return {"top": (cx, y), "bottom": (cx, y + h), "left": (x, cy), "right": (x + w, cy), "center": (cx, cy)}

        # Default: process / io card
        bg = st.panel_fill if status else "#FFFFFF"
        bd = st.stroke if status else accent
        fg = st.text if status else TEXT["primary"]
        self.rect(x, y, w, h, fill=bg, stroke=bd, stroke_width=1.3, rx=8, shadow=True)
        self.rect(x, y, w, 4.0, fill=accent, rx=2)
        if node.get("badge"):
            btxt = str(node["badge"])
            bw = measure_text(btxt, 9.8, 700) + 12.0
            self.rect(x + w - bw - 7, y + 9, bw, 17, fill=accent, fill_opacity=0.14, rx=8.5)
            self.text(x + w - bw / 2.0 - 7, y + 20.5, btxt, size=9.8, weight=700, fill=accent, anchor="middle")
        tx = x + 12.0
        if node.get("icon"):
            self.draw_icon(str(node["icon"]), x + 10, y + 13, size=15.0, color=accent)
            tx = x + 30.0
        if sub:
            self.text(tx, y + 25, title, size=12.2, weight=700, fill=fg, max_width=w - (tx - x) - (42 if node.get("badge") else 12))
            self.text_wrapped(x + 12, y + 43, sub, max_width=w - 22, size=10.8, fill=TEXT["caption"], max_lines=2, line_height=14.5)
        else:
            self.text(cx, cy + 4.5, title, size=12.5, weight=700, fill=fg, anchor="middle", max_width=w - 20)
        return {"top": (cx, y), "bottom": (cx, y + h), "left": (x, cy), "right": (x + w, cy), "center": (cx, cy)}

    def _draw_routed_edge(
        self,
        p1_map: Dict[str, Tuple[float, float]],
        p2_map: Dict[str, Tuple[float, float]],
        edge: Dict[str, Any],
        detour_pad: float = 28.0,
    ) -> None:
        """Route a crisp orthogonal/straight edge between two flow nodes with semantic pill label."""
        from infographic_kit import fmt, measure_text

        c1x, c1y = p1_map["center"]
        c2x, c2y = p2_map["center"]
        dx, dy = c2x - c1x, c2y - c1y

        fp = edge.get("from_port")
        tp = edge.get("to_port")
        route = str(edge.get("route", "auto")).lower()

        if not fp or not tp:
            if route == "loop_top":
                fp, tp = fp or "top", tp or "top"
            elif route == "loop_bottom":
                fp, tp = fp or "bottom", tp or "bottom"
            elif abs(dy) < 12.0:
                fp = fp or ("right" if dx >= 0 else "left")
                tp = tp or ("left" if dx >= 0 else "right")
            elif abs(dx) < 12.0:
                fp = fp or ("bottom" if dy >= 0 else "top")
                tp = tp or ("top" if dy >= 0 else "bottom")
            elif dy > 30.0 and dx > 30.0:
                # Diagonal down-right branch: descend from bottom into left port (never overlaps horizontal right branch)
                fp = fp or "bottom"
                tp = tp or "left"
            elif dy > 30.0 and dx < -30.0:
                # Diagonal down-left branch: use bottom -> top Z-bend in the clean row gutter (avoids node directly below)
                fp = fp or "bottom"
                tp = tp or "top"
            elif abs(dx) >= abs(dy):
                fp = fp or ("right" if dx >= 0 else "left")
                tp = tp or ("left" if dx >= 0 else "right")
            else:
                fp = fp or ("bottom" if dy >= 0 else "top")
                tp = tp or ("top" if dy >= 0 else "bottom")

        x1, y1 = p1_map[fp]
        x2, y2 = p2_map[tp]
        status = edge.get("status", "baseline")
        stroke_col, marker_id = _arrow_for_status(status)
        if edge.get("color"):
            stroke_col = edge["color"]
            marker_id = _nearest_marker(stroke_col)
        dashed = "5 3" if edge.get("dashed") else None
        sw = 1.8

        # Build clean orthogonal polyline & pick best unobstructed label point (lx, ly)
        if route == "loop_top" or (fp == "top" and tp == "top"):
            top_y = min(y1, y2) - detour_pad
            d = f"M {fmt(x1)},{fmt(y1)} V {fmt(top_y)} H {fmt(x2)} V {fmt(y2 - 2)}"
            lx, ly = (x1 + x2) / 2.0, top_y
        elif route == "loop_bottom" or (fp == "bottom" and tp == "bottom"):
            bot_y = max(y1, y2) + detour_pad
            d = f"M {fmt(x1)},{fmt(y1)} V {fmt(bot_y)} H {fmt(x2)} V {fmt(y2 + 2)}"
            lx, ly = (x1 + x2) / 2.0, bot_y
        elif abs(x1 - x2) < 2.0 or abs(y1 - y2) < 2.0:
            d = f"M {fmt(x1)},{fmt(y1)} L {fmt(x2)},{fmt(y2)}"
            lx, ly = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        elif fp in ("bottom", "top") and tp in ("left", "right"):
            # Clean L-bend: go vertical from source port to target Y, then horizontal into target
            d = f"M {fmt(x1)},{fmt(y1)} V {fmt(y2)} H {fmt(x2)}"
            lx, ly = x1 + (x2 - x1) * 0.45, y2
        elif fp in ("left", "right") and tp in ("top", "bottom"):
            # Clean L-bend: go horizontal to target X, then vertical into target
            d = f"M {fmt(x1)},{fmt(y1)} H {fmt(x2)} V {fmt(y2)}"
            lx, ly = (x1 + x2) / 2.0, y1
        elif fp in ("left", "right") and tp in ("left", "right"):
            mid_x = (x1 + x2) / 2.0
            d = f"M {fmt(x1)},{fmt(y1)} H {fmt(mid_x)} V {fmt(y2)} H {fmt(x2)}"
            lx, ly = mid_x, (y1 + y2) / 2.0
        else:
            mid_y = (y1 + y2) / 2.0
            d = f"M {fmt(x1)},{fmt(y1)} V {fmt(mid_y)} H {fmt(x2)} V {fmt(y2)}"
            lx, ly = (x1 + x2) / 2.0, mid_y

        self.path(d, stroke=stroke_col, stroke_width=sw, stroke_dasharray=dashed, marker_end=marker_id)

        label = edge.get("label")
        if label:
            st = resolve_semantic(status)
            ltxt = str(label)
            lw = max(36.0, measure_text(ltxt, 10.5, 700) + 14.0)
            bg = st.fill if status != "baseline" else "#FFFFFF"
            bd = st.stroke if status != "baseline" else stroke_col
            fg = st.text if status != "baseline" else stroke_col
            self.rect(lx - lw / 2.0, ly - 10.0, lw, 20.0, fill=bg, stroke=bd, stroke_width=1.0, rx=10.0)
            self.text(lx, ly + 3.8, ltxt, size=10.5, weight=700, fill=fg, anchor="middle")

    # =========================================================================
    # 2. STANDARD CONDITIONAL / BRANCHING FLOWCHART (LR OR TB)
    # =========================================================================
    def draw_flowchart(
        self,
        title: str,
        subtitle: str,
        nodes: Sequence[Dict[str, Any]],
        edges: Sequence[Dict[str, Any]],
        cols: Optional[int] = None,
        rows: Optional[int] = None,
        right_text: str = "",
        cell_h: float = 116.0,
        node_h: float = 70.0,
        top_loop_pad: float = 28.0,
        bot_loop_pad: float = 28.0,
    ) -> float:
        """Draw a grid-aligned conditional flowchart supporting decision diamonds & retry loops.

        - `nodes`:
            [{"id": "n1", "col": 0, "row": 0, "kind": "start"|"process"|"decision"|"subprocess"|"end",
              "title": "...", "sub": "...", "status": "baseline"|"upgrade"|"new"|"special",
              "color": optional, "icon": optional, "badge": optional}, ...]
        - `edges`:
            [{"from": "n1", "to": "n2", "label": "通过", "status": "upgrade",
              "from_port": optional, "to_port": optional, "route": "auto"|"loop_top"|"loop_bottom",
              "dashed": False}, ...]
        """
        if not nodes:
            return self.cursor_y
        n_cols = cols or (max(int(n["col"]) for n in nodes) + 1)
        n_rows = rows or (max(int(n["row"]) for n in nodes) + 1)
        has_top_loop = any(str(e.get("route", "")).lower() == "loop_top" for e in edges)
        has_bot_loop = any(str(e.get("route", "")).lower() == "loop_bottom" for e in edges)

        extra_top = top_loop_pad + 10.0 if has_top_loop else 8.0
        extra_bot = bot_loop_pad + 10.0 if has_bot_loop else 8.0
        top_hdr = 64.0 if subtitle else 46.0
        card_h = top_hdr + extra_top + n_rows * cell_h + extra_bot + 16.0

        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        ix, iy, iw, _ = self.draw_section_card(
            x, y, w, card_h, title, subtitle=subtitle, right_text=right_text, icon="target"
        )

        col_w = iw / n_cols
        node_w = min(210.0, max(132.0, col_w - 58.0))
        ports: Dict[str, Dict[str, Tuple[float, float]]] = {}

        for nd in nodes:
            c_idx = int(nd["col"])
            r_idx = int(nd["row"])
            cx = ix + col_w * (c_idx + 0.5)
            cy = iy + extra_top + cell_h * (r_idx + 0.5)
            nw = float(nd.get("w", node_w))
            nh = float(nd.get("h", node_h))
            ports[str(nd["id"])] = self._draw_flow_node(cx, cy, nw, nh, nd)

        for ed in edges:
            fid, tid = str(ed["from"]), str(ed["to"])
            if fid in ports and tid in ports:
                self._draw_routed_edge(ports[fid], ports[tid], ed, detour_pad=top_loop_pad)

        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    # =========================================================================
    # 3. BPMN CROSS-LANE COLLABORATIVE SWIMLANE FLOWCHART
    # =========================================================================
    def draw_cross_swimlane(
        self,
        title: str,
        subtitle: str,
        lanes: Sequence[Dict[str, Any]],
        nodes: Sequence[Dict[str, Any]],
        edges: Sequence[Dict[str, Any]],
        phases: Optional[Sequence[str]] = None,
        lane_h: float = 122.0,
        lane_gap: float = 12.0,
        right_text: str = "",
    ) -> float:
        """Draw a BPMN-style cross-role swimlane diagram with cross-lane arrows & decisions.

        - `lanes`:
            [{"id": "biz", "tag": "泳道 1", "title": ["业务发起方"], "theme": "blue"}, ...]
        - `phases` (optional column stage header bar):
            ["1. 需求申请", "2. 合规审核", "3. 系统编排", "4. 履约回执"]
        - `nodes`:
            [{"id": "n1", "lane": "biz", "col": 0, "kind": "start"|"process"|"decision"|"end",
              "title": "...", "sub": "...", "status": optional}, ...]
        - `edges`:
            Same shape as `draw_flowchart` (supports vertical cross-lane handoffs & branch labels).
        """
        if not lanes:
            return self.cursor_y
        n_cols = (
            len(phases)
            if phases
            else (max((int(n["col"]) for n in nodes), default=3) + 1)
        )
        phase_hdr_h = 34.0 if phases else 0.0
        top_hdr = 64.0 if subtitle else 46.0
        lanes_total_h = len(lanes) * lane_h + max(0, len(lanes) - 1) * lane_gap
        card_h = top_hdr + phase_hdr_h + (10.0 if phases else 0.0) + lanes_total_h + 20.0

        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        ix, iy, iw, _ = self.draw_section_card(
            x, y, w, card_h, title, subtitle=subtitle, right_text=right_text, icon="layers"
        )

        label_w = 132.0
        grid_x = ix + label_w + 12.0
        grid_w = iw - label_w - 12.0
        col_w = grid_w / max(1, n_cols)

        # Optional phase header bar
        lanes_y0 = iy
        if phases:
            self.rect(ix, iy, label_w, phase_hdr_h, fill="#1B365D", rx=6)
            self.text(ix + label_w / 2.0, iy + 21.5, "角色 / 阶段", size=12.0, weight=700, fill="#FFFFFF", anchor="middle")
            for idx, ph in enumerate(phases):
                px = grid_x + idx * col_w
                bg = "#1E4273" if idx % 2 == 0 else "#285894"
                self.rect(px + 2, iy, col_w - 4, phase_hdr_h, fill=bg, rx=6)
                self.text(px + col_w / 2.0, iy + 21.5, str(ph), size=12.0, weight=700, fill="#FFFFFF", anchor="middle", max_width=col_w - 14)
            lanes_y0 = iy + phase_hdr_h + 10.0

        # Pass 1: Draw swimlane backgrounds & left role tags
        lane_cy: Dict[str, float] = {}
        ly = lanes_y0
        for ln in lanes:
            lid = str(ln["id"])
            th = SWIMLANE_THEMES.get(ln.get("theme", "blue"), SWIMLANE_THEMES["blue"])
            self.rect(ix, ly, iw, lane_h, fill=th["bg"], stroke=th["border"], stroke_width=1.0, rx=8)
            self.rect(ix + 7, ly + 8, label_w - 7, lane_h - 16, fill=th["accent"], rx=7)
            t_lines = ln["title"] if isinstance(ln["title"], (list, tuple)) else [str(ln["title"])]
            lcx = ix + 7 + (label_w - 7) / 2.0
            blk_h = (18 if ln.get("tag") else 0) + len(t_lines) * 18
            ty = ly + (lane_h - blk_h) / 2.0 + 12
            if ln.get("tag"):
                self.text(lcx, ty, str(ln["tag"]), size=11.0, weight=600, fill="#FFFFFF", opacity=0.86, anchor="middle")
                ty += 20
            for tl in t_lines:
                self.text(lcx, ty, tl, size=13.0, weight=700, fill="#FFFFFF", anchor="middle", max_width=label_w - 16)
                ty += 18
            lane_cy[lid] = ly + lane_h / 2.0
            ly += lane_h + lane_gap

        # Subtle vertical phase column dividers across lanes
        for idx in range(1, n_cols):
            gx = grid_x + idx * col_w
            self.line(gx, lanes_y0 + 4, gx, lanes_y0 + lanes_total_h - 4, stroke="#CBD5E1", stroke_dasharray="4 3")

        # Pass 2: Draw nodes inside lanes
        node_w = min(210.0, max(130.0, col_w - 46.0))
        node_h = min(74.0, lane_h - 36.0)
        ports: Dict[str, Dict[str, Tuple[float, float]]] = {}
        for nd in nodes:
            lid = str(nd["lane"])
            if lid not in lane_cy:
                continue
            cx = grid_x + col_w * (int(nd["col"]) + 0.5)
            cy = lane_cy[lid]
            nw = float(nd.get("w", node_w))
            nh = float(nd.get("h", node_h))
            ports[str(nd["id"])] = self._draw_flow_node(cx, cy, nw, nh, nd)

        # Pass 3: Cross-lane & intra-lane connectors
        for ed in edges:
            fid, tid = str(ed["from"]), str(ed["to"])
            if fid in ports and tid in ports:
                self._draw_routed_edge(ports[fid], ports[tid], ed, detour_pad=22.0)

        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    # =========================================================================
    # 4. HIERARCHICAL TREE / ORG CHART / WBS CAPABILITY MINDMAP (TB OR LR)
    # =========================================================================
    def draw_tree_diagram(
        self,
        title: str,
        subtitle: str,
        root: Dict[str, Any],
        orientation: str = "LR",  # "LR" (mindmap / capability WBS) or "TB" (org / top-down tree)
        right_text: str = "",
    ) -> float:
        """Draw an auto-balanced hierarchical tree / org chart / WBS breakdown diagram.

        Tree node structure (recursive):
          {"title": "根节点", "sub": "可选说明", "code": "L0", "status": optional,
           "color": optional, "children": [ ... ]}
        """
        from infographic_kit import fmt, measure_text

        ori = orientation.upper()
        x = self.pad_x
        y = self.cursor_y
        w = self.content_w
        top_hdr = 64.0 if subtitle else 46.0

        # Compute max depth & leaf weights recursively
        def _depth(nd: Dict[str, Any]) -> int:
            ch = nd.get("children") or []
            return 1 if not ch else 1 + max(_depth(c) for c in ch)

        def _leaf_count(nd: Dict[str, Any]) -> int:
            ch = nd.get("children") or []
            return 1 if not ch else sum(_leaf_count(c) for c in ch)

        max_d = _depth(root)
        total_leaves = _leaf_count(root)

        if ori == "TB":
            # Top-down Org / WBS Tree
            level_h = 112.0
            card_h = top_hdr + max_d * level_h + 18.0
            ix, iy, iw, _ = self.draw_section_card(
                x, y, w, card_h, title, subtitle=subtitle, right_text=right_text, icon="layers"
            )
            node_h = 64.0
            slot_w = iw / max(1, total_leaves)
            max_nw = min(220.0, max(116.0, slot_w - 14.0))

            def _place_tb(
                nd: Dict[str, Any],
                depth: int,
                leaf_start: int,
                branch_color: str,
            ) -> Tuple[float, float, float]:
                ch = nd.get("children") or []
                lcnt = _leaf_count(nd)
                cx = ix + (leaf_start + lcnt / 2.0) * slot_w
                cy = iy + depth * level_h + node_h / 2.0 + 8.0
                if depth == 0:
                    nw = min(340.0, max(200.0, measure_text(str(nd["title"]), 14.0, 700) + 48.0))
                elif lcnt >= 2:
                    est_title = measure_text(str(nd["title"]), 12.0, 700) + (68.0 if nd.get("code") else 34.0)
                    nw = min(260.0, slot_w * lcnt - 24.0, max(max_nw, est_title))
                else:
                    nw = min(max_nw, max(110.0, slot_w * lcnt - 16.0))
                nh = 58.0 if depth == 0 else node_h
                bx, by = cx - nw / 2.0, cy - nh / 2.0

                # Draw children first so elbow connectors sit neatly behind cards
                child_pts: List[Tuple[float, float, str]] = []
                cur_leaf = leaf_start
                for c_idx, child in enumerate(ch):
                    ccol = child.get(
                        "color",
                        DOMAIN_ACCENTS[c_idx % len(DOMAIN_ACCENTS)] if depth == 0 else branch_color,
                    )
                    ccx, ctop, _ = _place_tb(child, depth + 1, cur_leaf, ccol)
                    child_pts.append((ccx, ctop, ccol))
                    cur_leaf += _leaf_count(child)

                if child_pts:
                    mid_y = (by + nh + child_pts[0][1]) / 2.0
                    self.line(cx, by + nh, cx, mid_y, stroke="#94A3B8", stroke_width=1.6)
                    self.line(child_pts[0][0], mid_y, child_pts[-1][0], mid_y, stroke="#94A3B8", stroke_width=1.6)
                    for ccx, ctop, _ in child_pts:
                        self.line(ccx, mid_y, ccx, ctop, stroke="#94A3B8", stroke_width=1.6)

                # Draw current node
                self._draw_tree_card(bx, by, nw, nh, nd, depth, branch_color)
                return (cx, by, by + nh)

            _place_tb(root, 0, 0, "#1D4ED8")
            self.cursor_y = y + card_h + LAYOUT["section_gap"]
            return self.cursor_y

        # Left-to-Right Mindmap / Capability Decomposition Tree
        leaf_row_h = 42.0 if total_leaves >= 12 else 48.0
        tree_body_h = max(240.0, total_leaves * leaf_row_h + 16.0)
        card_h = top_hdr + tree_body_h + 18.0
        ix, iy, iw, _ = self.draw_section_card(
            x, y, w, card_h, title, subtitle=subtitle, right_text=right_text, icon="layers"
        )

        # Compute column widths per depth level
        col_gap = 54.0
        usable_w = iw - col_gap * max(0, max_d - 1)
        weights = [1.05 if d == 0 else (1.0 if d < max_d - 1 else 1.25) for d in range(max_d)]
        w_sum = sum(weights)
        col_widths = [usable_w * (wt / w_sum) for wt in weights]
        col_xs: List[float] = []
        acc_x = ix
        for cw in col_widths:
            col_xs.append(acc_x)
            acc_x += cw + col_gap

        def _place_lr(
            nd: Dict[str, Any],
            depth: int,
            leaf_start: int,
            branch_color: str,
        ) -> Tuple[float, float]:
            ch = nd.get("children") or []
            lcnt = _leaf_count(nd)
            cy = iy + 8.0 + (leaf_start + lcnt / 2.0) * leaf_row_h
            bx = col_xs[depth]
            bw = col_widths[depth]
            is_leaf = not ch
            bh = (32.0 if not nd.get("sub") else 40.0) if is_leaf else (62.0 if depth == 0 else 48.0)
            by = cy - bh / 2.0

            child_anchors: List[Tuple[float, float, str]] = []
            cur_leaf = leaf_start
            for c_idx, child in enumerate(ch):
                ccol = child.get(
                    "color",
                    DOMAIN_ACCENTS[c_idx % len(DOMAIN_ACCENTS)] if depth == 0 else branch_color,
                )
                c_left, c_cy = _place_lr(child, depth + 1, cur_leaf, ccol)
                child_anchors.append((c_left, c_cy, ccol))
                cur_leaf += _leaf_count(child)

            # Smooth cubic Bezier branches from parent right to each child left
            p_right = bx + bw
            for c_left, c_cy, ccol in child_anchors:
                dx = (c_left - p_right) * 0.52
                d = (
                    f"M {fmt(p_right)},{fmt(cy)} "
                    f"C {fmt(p_right + dx)},{fmt(cy)} {fmt(c_left - dx)},{fmt(c_cy)} {fmt(c_left)},{fmt(c_cy)}"
                )
                self.path(d, stroke=ccol, stroke_width=1.6)

            self._draw_tree_card(bx, by, bw, bh, nd, depth, branch_color, is_leaf=is_leaf)
            return (bx, cy)

        _place_lr(root, 0, 0, "#1D4ED8")
        self.cursor_y = y + card_h + LAYOUT["section_gap"]
        return self.cursor_y

    def _draw_tree_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        node: Dict[str, Any],
        depth: int,
        branch_color: str,
        is_leaf: bool = False,
    ) -> None:
        from infographic_kit import measure_text

        title = str(node.get("title", ""))
        sub = str(node.get("sub", ""))
        status = node.get("status")
        code = node.get("code")

        if depth == 0:
            self.rect(x, y, w, h, fill="url(#hdrGrad)", rx=10, shadow=True)
            if sub:
                self.text(x + w / 2.0, y + h * 0.44, title, size=14.0, weight=700, fill="#FFFFFF", anchor="middle", max_width=w - 20)
                self.text(x + w / 2.0, y + h * 0.76, sub, size=11.0, fill="#CBD8EC", anchor="middle", max_width=w - 20)
            else:
                self.text(x + w / 2.0, y + h / 2.0 + 5, title, size=14.5, weight=700, fill="#FFFFFF", anchor="middle", max_width=w - 20)
            return

        if is_leaf and status:
            st = resolve_semantic(status)
            badge = node.get("badge") or (st.short_badge or None)
            if not sub:
                # Consistent left-aligned leaf chip across all tones in a tree
                self.rect(x, y, w, h, fill=st.fill, stroke=st.stroke, stroke_width=1.0, rx=6)
                ty = y + h * 0.66
                if badge:
                    bw = max(28.0, measure_text(str(badge), 10.0, 700) + 8.0)
                    bx = x + w - bw - 6.0
                    bh = min(18.0, h - 8.0)
                    by = y + (h - bh) / 2.0
                    self.text(x + 12.0, ty, title, size=11.8, weight=600, fill=st.text, max_width=max(20.0, bx - x - 18.0))
                    self.rect(bx, by, bw, bh, fill="#FFFFFF", fill_opacity=0.82, rx=3)
                    self.text(bx + bw / 2.0, by + bh * 0.72, str(badge), size=10.0, weight=700, fill=st.text, anchor="middle")
                else:
                    fw = 600 if st.key != "default" else 500
                    self.text(x + 12.0, ty, title, size=11.8, weight=fw, fill=st.text, max_width=w - 24.0)
                return

        st = resolve_semantic(status or "default")
        bg = st.panel_fill if status else "#FFFFFF"
        bd = st.stroke if status else SURFACES["card_border"]
        accent = node.get("color", st.solid if status else branch_color)
        self.rect(x, y, w, h, fill=bg, stroke=bd, stroke_width=1.2, rx=7, shadow=(depth <= 1))
        self.rect(x, y, 5.0, h, fill=accent, rx=2.5)

        tx = x + 13.0
        if code:
            cw = max(32.0, measure_text(str(code), 10.5, 700) + 12.0)
            self.rect(tx, y + (h - 19.0) / 2.0 - (6 if sub else 0), cw, 19.0, fill=accent, rx=4)
            self.text(tx + cw / 2.0, y + (h - 19.0) / 2.0 + 13.5 - (6 if sub else 0), str(code), size=10.5, weight=700, fill="#FFFFFF", anchor="middle")
            tx += cw + 7.0

        badge_w = 0.0
        explicit_badge = node.get("badge")
        if explicit_badge:
            bt = str(explicit_badge)
            badge_w = max(28.0, measure_text(bt, 9.8, 700) + 10.0)
            self.rect(x + w - badge_w - 7, y + (h - 18.0) / 2.0, badge_w, 18.0, fill=st.fill, stroke=st.stroke, rx=4)
            self.text(x + w - badge_w / 2.0 - 7, y + h / 2.0 + 3.5, bt, size=9.8, weight=700, fill=st.text, anchor="middle")

        avail_w = w - (tx - x) - badge_w - 14.0
        if sub:
            self.text(tx, y + h * 0.43, title, size=12.0, weight=700, fill=st.text if status else TEXT["primary"], max_width=avail_w)
            self.text(x + 13.0, y + h * 0.78, sub, size=10.5, fill=TEXT["caption"], max_width=w - badge_w - 22.0)
        else:
            self.text(tx, y + h / 2.0 + 4.2, title, size=12.0, weight=700 if depth == 1 else 600, fill=st.text if status else TEXT["primary"], max_width=avail_w)
