# Component SDK API Reference (`scripts/infographic_kit.py`)

## Portable Import Pattern

Run your diagram script with `PYTHONPATH="<skill-dir>/scripts"`, or resolve `<skill-dir>` dynamically via environment variable / relative path:

```python
import os
import sys
from pathlib import Path

skill_dir = os.environ.get("INFOGRAPHIC_SKILL_DIR")
if skill_dir:
    sys.path.insert(0, str(Path(skill_dir) / "scripts"))

from design_tokens import DOMAIN_ACCENTS, SURFACES, TEXT, resolve_semantic
from infographic_kit import InfographicCanvas, SeriesRegistry, measure_text, wrap_text
```

---

## 1. Canvas & Series Registry

### `SeriesRegistry(path=None)`
Locks domain/subsystem colors across a multi-diagram suite.
- `reg.register_domain("D01", "核心交易域", color="#1D4ED8") -> str`
- `reg.color_for("D01") -> str` *(auto-assigns next color in `DOMAIN_ACCENTS` if unregistered)*
- `reg.save("series_registry.json")`

### `InfographicCanvas(width=1600, height=1000, theme="executive-navy", registry=None)`
- `c.cursor_y`: Current vertical flow cursor (updated automatically by full-width `draw_*` methods).
- `c.pad_x`, `c.content_w`: Outer padding (`24`) and usable width (`width - 48`).
- `c.col_rects(ratios, gap=12, x=None, width=None) -> [(col_x, col_w), ...]`: Splits span cleanly by weights.
- `c.advance(delta)` / `c.set_y(y)`: Manual vertical positioning.
- `c.finalize(bottom_pad=22) -> int`: Auto-snaps SVG height to lowest drawn element.
- `c.save(svg_path, auto_height=True) -> Path`: Writes well-formed SVG file.

---

## 2. Headers & Footers

### `c.draw_header(title, subtitle="", badges=None, counters=None, height=74) -> next_y`
- `badges`: `[{"text": "9 大业务域", "color": "#3B82F6"}, {"text": "4 横 + 1 纵", "color": "#0EA5E9"}]`
- `counters` *(opt-in only when user specifies categories)*: `[{"text": "P0 12", "status": "rose"}, {"text": "已完成 18", "status": "emerald"}]`

### `c.draw_dark_footer(title, body="", legend=None, legend_label="图例：", height=72, tech_items=None) -> next_y`
- `legend`: `None` by default (pure structural mode). When semantic tones are used, always pass explicit `(tone, label)` tuples matching user data: `[("emerald", "已完成"), ("amber", "进行中"), ("default", "规划中")]`.
- `tech_items`: optional horizontal row of dark-mode official tech-logo chips with crisp white logo plates, e.g. `[{"label": "Kubernetes", "logo": "kubernetes"}, {"label": "Docker", "logo": "docker"}, {"label": "Redis", "logo": "redis"}]`.

### `c.draw_footnote(left_text, right_text="") -> next_y`

---

## 3. Pills & Chips

Every pill accepts items in 3 flexible formats:
- `"标准模块"` *(defaults to clean neutral `default` tone — or crisp white hue-bordered chip inside a color-themed layer/domain panel!)*
- `("重点模块", "rose")` or `("高优模块", "rose", "P0")` or `("移动端 App", "default", None, "mobile")` *(opt-in tone + optional mini-badge + optional icon)*
- `{"label": "微信小程序", "logo": "miniprogram"}` or `{"label": "PC Web 门户", "icon": "pc"}` or `{"label": "某模块", "status": "emerald", "badge": "已完成", "icon": "check"}`

| Method | Behavior |
|---|---|
| `c.draw_pill(x, y, w, label, status="baseline", h=28, badge_text=None, font_size=12, rx=5)` | Single pill (centered, or left-aligned + white right mini-badge when `badge_text` set) |
| `c.draw_pill_grid(x, y, w, items, cols=2, pill_h=26, gap_x=8, gap_y=7, font_size=11.8, show_badge=False) -> bottom_y` | Uniform column grid (Architecture layers) |
| `c.draw_pill_flow(x, y, w, items, pill_h=28, gap_x=7, gap_y=7, font_size=12, min_width=78, show_badge=False) -> bottom_y` | Natural auto-wrapping flow (Module catalogs & Panorama checklists) |
| `c.measure_pill_flow_height(w, items, ...) -> height` | Dry-run height calculation for aligned card rows |

---

## 4. Executive Sections & Cards

### `c.draw_kpi_strip(metrics, height=82, gap=12) -> next_y`
```python
c.draw_kpi_strip([
    {"label": "系统总模块", "value": "84", "sub": "覆盖 9 大业务域", "status": "default"},
    {"label": "核心交付占比", "value": "38%", "sub": "重点能力优先上线", "status": "emerald", "delta": "+12% YoY", "delta_status": "emerald"},
])
```

### `c.draw_actor_strip(actors, main_w=None, right_actor=None, right_w=224, height=52, arrow_len=15) -> next_y`
- `actors`: `[{"title": "个人终端用户", "sub": "PC Web / App / 微信 / 小程序", "color": "#0284C7", "icon": "users", "channel_icons": ["pc", "mobile", "wechat", "miniprogram"]}, ...]`
  - `icon` *(optional)*: renders a soft-tinted `30×30` icon badge on the left.
  - `channel_icons` *(optional)*: renders a mini row of 2–4 crisp `14px` device/tech icons on the top-right.

### `c.draw_layer_band(y, h, overline, title_lines, caption="", x=None, w=None, spine_w=114, theme="navy", icon=None) -> (ix, iy, iw, ih)`
Draws horizontal layer container + color-themed spine (`theme`: `"navy"`, `"sky"`, `"blue"`, `"indigo"`, `"teal"`, `"emerald"`, `"slate"`, `"amber"`) with optional top spine `icon`. Nested `draw_sub_panel(...)` calls inside this band automatically inherit the harmonious layer wash and crisp white chips.

### `c.draw_sub_panel(x, y, w, h, title, items, cols=2, tone="default", code=None, accent=None, subtitle="", flow=False, show_badge=False, icon=None, layer_theme=None, tint_domain=True)`
- Pass `code="D01", accent="#1D4ED8", icon="cart"` for a top-accented domain card with whisper-soft domain tint (`tint_domain=True`) and top-right icon badge.
- Omit `code` for a clean sub-panel that automatically inherits its enclosing `draw_layer_band(..., theme=...)` palette (or override with `layer_theme="teal"` / `accent="..."` / `icon="web"`).

### `c.draw_vertical_pillar(x, y, w, h, overline, title, caption, sections, theme="ops", icon=None)`
- `theme`: `"ops"` (classic) or any `LAYER_THEMES` key (e.g., `"slate"`, `"teal"`, `"indigo"`).
- `sections`: `[{"title": "监控与可观测", "icon": "eye", "items": [{"label": "Prometheus", "logo": "prometheus"}, ...]}]`

### `c.draw_domain_card(x, y, w, h, code, title, groups, count_label=None, accent=None, footer_meta="", show_badge=False)`
Companion height helper: `c.measure_domain_card_height(w, groups, has_footer=True, show_badge=False)`.
- `groups`: `[{"title": "D01-1 应用触点", "items": ["Web 门户", "移动 App", "小程序"]}]`

### `c.draw_gradient_column_card(x, y, w, h, title, subtitle, status, sections)`
Companion height helper: `c.measure_gradient_column_height(w, sections)`.
- `sections`: `[{"title": "D01 核心交易域（2 项）", "items": ["订单编排", "清分对账"]}]`

### `c.draw_swimlane_section(title, subtitle, lanes, lane_h=112, lane_gap=14) -> next_y`
- `lanes`: `[{"tag": "链路 1", "title": ["需求接入与", "智能编排"], "theme": "blue"|"teal"|"indigo"|"amber"|"emerald"|"slate"|"rose", "steps": [{"head": "...", "title": "...", "desc": "..."}]}]`

### `c.draw_tier_stack_card(x, y, w, h, title, subtitle, tiers)`
- `tiers`: `[{"title": "第 1 层 · 网络与接入防线", "badge": "入口层 · WAF", "desc": "...", "status": "neutral"|"special"|"upgrade"|"baseline"}]`

### `c.draw_rule_list_card(x, y, w, h, title, subtitle, rules)`
- `rules`: `[{"tag": "D01 ↔ D04", "title": "主数据 vs 特征标签", "desc": "...", "color": "#2563EB"}]`

### `c.draw_before_after(title, subtitle, before, after, bridge_label="升级演进", height=280) -> next_y`
- `before`/`after`: `{"title": "改造前现状", "status": "neutral", "items": [{"tag": "痛点1", "title": "...", "desc": "..."}]}`

### `c.draw_section_card(x, y, w, h, title, subtitle="", right_text="", accent=None, icon=None) -> (ix, iy, iw, ih)`
General-purpose white elevated container for custom compositions.

---

## 5. Data Visualizations & Tables

### `c.draw_stacked_bar_chart(x, y, w, h, title, categories, series, unit_suffix="项")`
- `series` (bottom to top): `[{"key": "base", "label": "已上线", "status": "default"}, {"key": "wip", "label": "进行中", "status": "amber"}, ...]`
- `categories`: `[{"code": "D01", "name": "核心交易", "sub": "共 16 项", "values": {"base": 12, "wip": 4}}]`

### `c.draw_horizontal_bar_chart(x, y, w, h, title, subtitle, rows, unit="人天")`
- `rows`: `[{"label": "D01 核心交易域", "value": 320, "pct": "25.0%", "color": "#1D4ED8"}]`

### `c.draw_donut_chart(x, y, w, h, title, subtitle, slices, center_value="", center_label="")`
- `slices`: `[{"label": "核心研发", "value": 486, "display": "486人天", "status": "rose"}]`

### `c.draw_comparison_table(x, y, w, title, subtitle, columns, rows, row_h=38) -> bottom_y`
- `columns`: `[{"title": "业务域", "ratio": 1.6, "align": "start"}, ...]`
- Cell supports: plain string, `{"pill": "P0", "status": "rose"}`, `{"bar": 75, "max": 100, "label": "75 人天", "status": "amber"}`, or `{"text": "...", "bold": True, "color": "..."}`.

---

## 6. Roadmaps & Topologies

### `c.draw_roadmap(title, subtitle, phases, tracks, track_h=76) -> next_y`
- `phases`: `[{"label": "Q1 · 底座夯实", "sub": "1月–3月"}, ...]`
- `tracks`: `[{"label": "核心交易", "sub": "D01 / D02", "color": "#1D4ED8", "items": [{"start": 0.0, "end": 1.5, "label": "...", "status": "new", "milestone": True}]}]`

### `c.draw_topology_node(x, y, w, h, title, subtitle="", badge="", accent="#2563EB", icon=None, status=None) -> ports`
Returns `{"top": (x,y), "bottom": (x,y), "left": (x,y), "right": (x,y)}`. `icon` accepts ANY monochrome UI icon OR official multi-color tech logo from `scripts/icon_library.py`!

### `c.draw_icon(name, x, y, size=16.0, color=TEXT["navy"])` & `c.draw_logo(name, x, y, size=16.0)`
- **UI & Channel Icons (`UI_ICONS`, 36 marks)**: `pc` (`desktop`/`monitor`), `web` (`browser`), `globe`, `mobile` (`phone`/`app`), `tablet`, `sdk` (`code`), `dashboard`, `layout`, `ai` (`bot`/`sparkle`), `gateway` (`api`), `queue` (`stream`), `cart` (`order`), `wallet` (`pay`), `megaphone` (`marketing`), `headset` (`support`), `partner` (`building`), `lock` (`key`), `eye` (`observe`), `settings` (`wrench`), `search` (`graph`), `bell` (`notify`), `cube`, `bolt`, `server`, `cloud`, `shield`, `database`, `cpu`, `users`, `chart`, `layers`, `check`, `alert`, `clock`, `rocket`, `target`, `doc`, `link`.
- **Official Tech Stack & Platform Logos (`TECH_LOGOS`, 50+ marks)**:
  - *Channels & Frontend*: `wechat` (`wx`), `miniprogram` (`mp`), `ios` (`apple`), `android`, `harmonyos`, `html5` (`h5`), `react`, `vue`, `typescript` (`ts`), `nextjs`, `flutter`, `vite`
  - *Backend & RPC*: `java`, `spring` (`springboot`), `go` (`golang`), `python` (`py`), `nodejs` (`node`), `rust`, `grpc`, `graphql`
  - *Gateway & Mesh*: `nginx`, `kong`, `apisix`, `istio`, `envoy`, `nacos`
  - *Messaging & Streaming*: `kafka`, `rocketmq` (`rmq`), `rabbitmq`, `flink`, `spark`
  - *Databases & Search*: `postgresql` (`pg`), `mysql`, `redis`, `mongodb`, `elasticsearch` (`es`), `clickhouse`, `milvus`, `minio`
  - *Cloud-Native & DevOps*: `kubernetes` (`k8s`), `docker`, `helm`, `terraform`, `linux`, `prometheus`, `grafana`, `opentelemetry` (`otel`), `jenkins`, `gitlab`, `github`
  - *AI / LLM*: `pytorch`, `langchain`, `openai`, `llm`, `vllm`, `mcp`

### `c.draw_connector(p1, p2, color="#2563EB", arrow="arrBlue", style="bezier"|"elbow"|"straight", label="", dashed=False)`
Available arrows: `arrNavy`, `arrSlate`, `arrBlue`, `arrSky`, `arrTeal`, `arrGreen`, `arrIndigo`, `arrAmber`, `arrRed`.

---

## 7. Sequence, Flowchart, BPMN Cross-Swimlane & Tree Engines

All 4 mainstream diagram engines are mixed directly into `InfographicCanvas` (implemented in `scripts/diagram_engines.py`).

### `c.draw_sequence_diagram(title, subtitle, participants, steps, groups=None, activations=None, right_text="", row_h=50, mirror_bottom=True) -> next_y`
- `participants`: `[{"id": "web", "title": "多端客户端", "sub": "Web / App", "color": "#2563EB", "icon": "users"}, ...]`
- `steps` (1-indexed for `groups` & `activations`):
  `[{"from": "web", "to": "gw", "label": "POST /orders", "kind": "sync"|"async"|"return", "status": "baseline"|"new"|"upgrade"|"special", "num": 1, "note": "P99 < 30ms"}, ...]`
  - Self-call supported automatically when `from == to`.
- `groups`: `[{"kind": "alt"|"opt"|"loop"|"par", "label": "库存充足", "from_step": 3, "to_step": 6, "status": "upgrade", "divider_before": 5, "else_label": "余额不足回退"}]`
- `activations`: `[{"actor": "order", "from_step": 2, "to_step": 7}]`

### `c.draw_flowchart(title, subtitle, nodes, edges, cols=None, rows=None, right_text="", cell_h=116, node_h=70) -> next_y`
- `nodes`: `[{"id": "n1", "col": 0, "row": 0, "kind": "start"|"process"|"decision"|"subprocess"|"end", "title": "...", "sub": "...", "status": optional, "color": optional, "icon": optional, "badge": optional}, ...]`
- `edges`: `[{"from": "n1", "to": "n2", "label": "通过", "status": "upgrade", "from_port": optional, "to_port": optional, "route": "auto"|"loop_top"|"loop_bottom", "dashed": False}, ...]`

### `c.draw_cross_swimlane(title, subtitle, lanes, nodes, edges, phases=None, lane_h=122, lane_gap=12, right_text="") -> next_y`
- `lanes`: `[{"id": "biz", "tag": "角色 1", "title": ["业务发起方"], "theme": "blue"}, ...]`
- `phases`: optional top column stage headers `["1. 申请受理", "2. 审核校验", ...]`
- `nodes`: `[{"id": "n1", "lane": "biz", "col": 0, "kind": "start"|"process"|"decision"|"end", "title": "...", "sub": "...", "status": optional}, ...]`
- `edges`: same format as `draw_flowchart` — supports vertical cross-lane handoffs, branch pills, and retry loops.

### `c.draw_tree_diagram(title, subtitle, root, orientation="LR"|"TB", right_text="") -> next_y`
- `root` (recursive dict): `{"title": "平台能力体系", "sub": "4 大方向", "code": optional, "status": optional, "color": optional, "children": [...]}`
- `orientation="LR"`: Left-to-right capability mindmap / WBS tree with smooth colored Bezier branches.
- `orientation="TB"`: Top-down organization chart / WBS breakdown tree with orthogonal elbow brackets.
