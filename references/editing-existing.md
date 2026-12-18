# Modifying Existing Infographics — 3-Tier Editing Protocol

When the user asks to modify, update, or modernize an existing infographic (文案修改、状态切换、增删模块、重排结构、旧图翻新), follow this strict 3-tier decision tree so visual style consistency never degrades over iterations.

---

## Decision Matrix

| Tier | Available Source Asset | Change Scope | Mandatory Strategy |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Preferred)** | Existing `.py` generator script | Any (text, status, add/remove modules, restructure, chart numbers) | Edit `.py` directly → re-run → `render_and_verify.py --strict --inspect-layout` |
| **Tier 2A (Surgical Patch)** | `.svg` only (no `.py`) | Local text/number tweaks, semantic tone recoloring (`default` ↔ `rose`/`emerald`/`amber`) | Use `scripts/svg_editor.py` (`inspect` → `replace-text` / `set-status` / `batch`) → `render_and_verify.py --strict --inspect-layout` |
| **Tier 2B (Structured Upgrade)** | `.svg` only (no `.py`) | Add/remove modules, split/merge rows, change chart values, refactor layout, or `svg_editor.py` reports `[COLLISION_RISK]` | Run `svg_editor.py extract-outline <old.svg>` to recover 100% of original copy & statuses → rebuild via `infographic_kit.py` and archive the new `.py` + `.svg` + `.png` |
| **Tier 3 (Bitmap Modernization)** | `.png` / `.jpg` / screenshot only | Any | Vision model reads bitmap & extracts structured inventory (text-only models request structured text from user) → rebuild cleanly via `infographic_kit.py` as maintainable `.py + .svg + 2x .png` |

> **Golden Rule**: NEVER hand-edit raw hex colors or coordinates inside a complex `.svg` when adding/removing blocks — raw XML edits break alignment, drop shadow clip paths, and cause silent text overlaps. Always use `svg_editor.py` for surgical patches and `infographic_kit.py` for structural changes.

---

## Tier 1: Source-First Workflow (Best Practice)

Whenever you create a new infographic, **always save its clean `.py` generator script** alongside the `.svg` and `.png` (or in a sibling `src/` directory if the user wants a clean export folder).

To update later:
1. Edit the data/items in `<diagram>.py` (update counters/KPIs to match exact item totals!).
2. Re-run `python3 <diagram>.py`.
3. Re-render & verify: `python3 "<skill-dir>/scripts/render_and_verify.py" "<diagram>.svg" --strict --inspect-layout`.

---

## Tier 2A: Surgical SVG Patching (`scripts/svg_editor.py`)

### 1. Inspect the SVG first (works identically on text-only and vision models)
```bash
python3 "<skill-dir>/scripts/svg_editor.py" inspect path/to/diagram.svg
# Optional keyword filter or machine-readable JSON:
python3 "<skill-dir>/scripts/svg_editor.py" inspect path/to/diagram.svg --filter "网关" --json
```
Output gives every text node's `#idx`, `role` (`pill`, `tagged-pill`, `kpi-value`, `section-title`, ...), current semantic `status`, coordinates, and pixel headroom (`headroom=+18px`).

### 2. Replace text safely (with CJK-calibrated auto-resize & collision guard)
```bash
# By exact/unique substring:
python3 "<skill-dir>/scripts/svg_editor.py" replace-text path/to/diagram.svg \
  --old "旧模块名称" --new "新模块名称"

# Or target a specific element by #idx from `inspect`:
python3 "<skill-dir>/scripts/svg_editor.py" replace-text path/to/diagram.svg \
  --index 14 --new "总计 1,560 人天"
```
- If the new label fits inside the pill, geometry stays untouched.
- If it needs extra width and free space exists to the right, `svg_editor.py` expands the pill, re-centers text, and shifts any inner mini-badge automatically.
- If expanding would collide with a neighboring pill or card border, `svg_editor.py` exits with code `2` and prints `[COLLISION_RISK]` — either shorten wording or switch to **Tier 2B**.

### 3. Switch a module's semantic tone atomically
```bash
python3 "<skill-dir>/scripts/svg_editor.py" set-status path/to/diagram.svg \
  --match "订单状态机" --status emerald --badge "已完成"
```
Atomically updates fill, stroke, text color, font-weight, and optional inline mini-badge text/color from `design_tokens.py` (`default` / `rose` / `emerald` / `amber` / `slate` / `violet` / `teal`). Pass `--remove-badge-on-default` to strip an inline badge when resetting a module to neutral `default`.

### 4. Apply multiple edits atomically via `batch`
Create a JSON array `ops.json`:
```json
[
  {"op": "replace-text", "old": "旧标题", "new": "新标题"},
  {"op": "set-status", "match": "实时标签中心", "status": "rose", "badge": "P0"},
  {"op": "set-status", "match": "多语言国际站", "status": "default", "remove_badge_on_baseline": true}
]
```
Run:
```bash
python3 "<skill-dir>/scripts/svg_editor.py" batch path/to/diagram.svg --ops ops.json
```

### 5. Mandatory re-render & strict audit
```bash
python3 "<skill-dir>/scripts/render_and_verify.py" path/to/diagram.svg --strict --inspect-layout
```
*(Remember to also update any header/KPI total counts if changing a module's status alters summary numbers!)*

---

## Tier 2B: Structured Upgrade from Legacy `.svg` (When Layout Changes)

When adding/removing modules, changing chart data, or hitting `[COLLISION_RISK]`:

```bash
python3 "<skill-dir>/scripts/svg_editor.py" extract-outline path/to/old.svg
```
This groups every text element and its semantic status spatially under its parent card, giving you a lossless structured inventory to rebuild cleanly in `infographic_kit.py` (with a preserved `.py` source script for all future edits).

---

## Tier 3: Modernizing `.png` / `.jpg` Bitmaps

1. **Vision-capable agent**: Read the bitmap image, extract all sections, titles, items, relationships, status semantics, and numerical figures into a clean structured outline.
2. **Text-only agent**: Do NOT attempt to read binary `.png`/`.jpg` files; ask the user for the text/table source or confirm the items to include.
3. Rebuild from scratch using `infographic_kit.py` under the frozen `executive-navy` tokens so the refurbished diagram seamlessly matches the rest of the user's infographic suite, saving `.py` + `.svg` + 2× `.png`.
