# 14 Infographic Layout Archetypes & Hybrid Composition Guide

Every infographic request maps cleanly to one of these 14 proven structural blueprints — or a **Hybrid Canvas** combining any primitives seamlessly. Because every primitive shares `design_tokens.py`, even wildly different layouts look like they came from the exact same principal design team.

---

## Quick Selection Matrix

| User Intent / Content Type | Recommended Archetype | Canvas Width | Primary SDK Methods |
|---|---|---|---|
| System / Technical / Business Architecture (N横+M纵) | **1. Layered Architecture** | `1600` | `draw_actor_strip`, `draw_layer_band`, `draw_sub_panel`, `draw_vertical_pillar`, `draw_dark_footer` |
| Full Module / Capability / Feature Catalog (30–100+ items) | **2. Module Matrix** | `1680` | `draw_header(counters=...)`, `measure_domain_card_height`, `draw_domain_card`, `draw_footnote` |
| Annual Plan / Scope Summary / Upgrade Panorama | **3. Executive Panorama** | `1600` | `draw_kpi_strip`, `draw_gradient_column_card`, `draw_stacked_bar_chart` |
| End-to-End Business Process + Risk/Governance Rules | **4. Swimlane & Governance** | `1600` | `draw_swimlane_section`, `draw_tier_stack_card`, `draw_rule_list_card` |
| Effort / Budget / Resource / KPI Breakdown | **5. Data & Effort Dashboard** | `1600` | `draw_kpi_strip`, `draw_horizontal_bar_chart`, `draw_donut_chart`, `draw_comparison_table` |
| Quarterly Delivery / Milestone / Project Schedule | **6. Phased Roadmap** | `1600` | `draw_kpi_strip`, `draw_roadmap`, `draw_rule_list_card` / `draw_dark_footer` |
| Legacy vs Target / Vendor or Scheme Evaluation | **7. Before/After & Comparison** | `1600` | `draw_before_after`, `draw_comparison_table`, `draw_kpi_strip` |
| Microservice / Data Pipeline / Network Integration | **8. System Topology** | `1600` | `draw_section_card`, `draw_topology_node`, `draw_connector`, `draw_dark_footer` |
| Security Defense / Capability Maturity / Org Layers | **9. Layered Governance Stack** | `1600` | `draw_tier_stack_card`, `draw_rule_list_card`, `draw_donut_chart` |
| API / Microservice / Payment Call Trace (UML 时序图) | **10. Sequence Diagram** | `1600` | `draw_sequence_diagram`, `draw_rule_list_card`, `draw_dark_footer` |
| Approval / Risk / State Decision Workflow (条件流程图) | **11. Conditional Flowchart** | `1600` | `draw_flowchart` (start/end/process/decision/subprocess + loops) |
| Cross-Role / Cross-Dept Approval & Fulfillment (BPMN 跨泳道) | **12. BPMN Cross-Lane Swimlane** | `1600` | `draw_cross_swimlane` (role lanes + phase cols + vertical handoffs) |
| Org Structure / WBS / Capability Mindmap (组织图/拆解树) | **13. Hierarchical Tree / Mindmap** | `1600` | `draw_tree_diagram` (`orientation="LR"` or `"TB"`) |
| Executive One-Pager / Custom Multi-Section Poster | **14. Hybrid Canvas** | `1600` | Mix ANY primitives with `c.cursor_y` + `c.col_rects(...)` + `c.finalize()` |

---

## Archetype Blueprints

### 1. Layered Architecture (`layered-arch`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner (Title + Subtitle + 3 Glass Badges)              |
+-----------------------------------------------------------------------+
| [Actor 1]    [Actor 2]    [Actor 3]    [Actor 4]   | [Ops/Sec Actor]  |
|     v            v            v            v       |        v         |
+----------------------------------------------------+------------------+
| [LAYER 01] | [Sub-Panel A] [Sub-Panel B] [Sub-C]   | [Vertical        |
+------------+---------------------------------------+  Cross-Cutting   |
| [LAYER 02] | [D01 Card]  [D02 Card]  [D03 Card]    |  Pillar:         |
|            | [D04 Card]  [D05 Card]  [D06 Card]    |  Ops / Security  |
+------------+---------------------------------------+  / Governance]   |
| [LAYER 03] | [Base Warehouse] [AI Tinted] [Path]   |                  |
+------------+---------------------------------------+                  |
| [LAYER 04] | [Gateway / Bus]  [New Open APIs]      |                  |
+----------------------------------------------------+------------------+
| Dark Infrastructure Bar (Cloud/DB/Middleware + Optional Custom Legend)  |
+-----------------------------------------------------------------------+
```
- **Golden Proportion**: Main layered stack `1314px` + gap `14px` + right vertical pillar `224px` = `1552px` (`1600 - 48`).
- **Harmonious Layer & Module Color Separation**: Give each horizontal layer a distinct, low-saturation `LAYER_THEMES` preset (`sky` for presentation/channels, `blue` for core services/microservices, `indigo` for AI/data storage, `teal` for gateway/mesh) and the right vertical pillar `theme="slate"`. Inside core service/compute layers, pass `code` + `accent` so each domain card receives a whisper-soft pastel wash (`DOMAIN_SURFACE_MAP`) with crisp `#FFFFFF` chips.
- **Icons & Official Tech Stack Logos**: Add client/role icons (`pc`, `mobile`, `wechat`, `miniprogram`, `html5`, `sdk`, `dashboard`, `partner`, `shield`) to actor strips, layer spines, sub-panels, and pills. For **Technical Architecture** diagrams, attach official logos from `TECH_LOGOS` (`react`, `vue`, `ios`, `android`, `harmonyos`, `nginx`, `apisix`, `istio`, `java`, `spring`, `go`, `python`, `kafka`, `redis`, `postgresql`, `milvus`, `kubernetes`, `docker`, `prometheus`, `grafana`, etc.) in pills and in `draw_dark_footer(..., tech_items=[...])`.
- **Default Pure-Structural Discipline**: Keep status pills off and `legend=None` unless the user explicitly provides status/priority dimensions!

### 2. Module / Capability Matrix (`module-matrix`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner (Title + Subtitle + Optional Summary Counters)     |
+-----------------------------------------------------------------------+
| [Domain Card D01 (wider ratio)]  | [Domain D02]     | [Domain D03]    |
| [Domain Card D04]                | [Domain D05]     | [Domain D06]    |
| [Domain Card D07]                | [Domain D08]     | [Domain D09]    |
+-----------------------------------------------------------------------+
| Left Footnote (Classification Rule)           Right Footnote (Source) |
+-----------------------------------------------------------------------+
```
- **Golden Proportion**: Canvas `1680px`. Vary column ratios per row based on item count (e.g. Row 1 `[790, 412, 410]`, Row 2 `[556, 520, 536]`) so dense domains don't tower over sparse ones!
- **Auto-height rule**: Compute `row_h = max(c.measure_domain_card_height(w, groups) for ...)` per row so all 3 cards in a row align to the exact same bottom edge.

### 3. Executive Panorama (`kpi-panorama`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner                                                  |
+-----------------------------------------------------------------------+
| [KPI 1 Total] [KPI 2 Cat A] [KPI 3 Cat B] [KPI 4 Cat C] [KPI 5 Cat D]   |
+-----------------------------------------------------------------------+
| [Red Gradient Header]  | [Green Gradient Header] | [Amber Gradient]   |
|  • Group A + pills     |  • Group A + pills      |  • Group A + pills |
|  • Group B + pills     |  • Group B + pills      |  • Group B + pills |
+------------------------+-------------------------+--------------------+
| Stacked Bar Distribution Chart (By Domain/Subsystem + Top-Right Legend)|
+-----------------------------------------------------------------------+
```
- **Best for**: Annual construction/upgrade summaries, priority backlogs (P0/P1/P2), portfolio audits.

### 4. Swimlane Flow & Governance (`swimlane-governance`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner                                                  |
+-----------------------------------------------------------------------+
| Section 1: End-to-End Business Swimlanes                              |
| [Lane 1 Blue ] [Step 1] -> [Step 2] -> [Step 3] -> [Step 4] -> [Step5]|
| [Lane 2 Teal ] [Step 1] -> [Step 2] -> [Step 3] -> [Step 4] -> [Step5]|
| [Lane 3 Indig] [Step 1] -> [Step 2] -> [Step 3] -> [Step 4] -> [Step5]|
+------------------------------------+----------------------------------+
| Section 2: N-Layer Governance      | Section 3: Boundary Rulings &    |
|  [Layer 1 · Dark Slate + Badge]    |  [Tag] Rule Title & Description  |
|  [Layer 2 · Amber + Badge]         |  [Tag] Rule Title & Description  |
|  [Layer 3 · Emerald + Badge]       |  [Tag] Rule Title & Description  |
|  [Layer 4 · Blue + Badge]          |  [Tag] Rule Title & Description  |
+------------------------------------+----------------------------------+
```
- **Best for**: Cross-team workflows, order/fulfillment lifecycles, defense-in-depth security, RACI / responsibility boundary clarification.

### 5. Data & Effort Dashboard (`data-dashboard`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner (with summary glass badges)                      |
+-----------------------------------------------------------------------+
| [KPI 1]        [KPI 2]        [KPI 3]        [KPI 4]        [KPI 5]   |
+------------------------------------------+----------------------------+
| Horizontal Ranked Bar Chart (Effort/Cost)| Donut Proportion Chart     |
+------------------------------------------+----------------------------+
| Full-Width Matrix Table (Subsystem | Type Pill | Inline Heatbar | Note)|
+-----------------------------------------------------------------------+
| Footnote (Estimation standard / currency / baseline date)             |
+-----------------------------------------------------------------------+
```
- **Best for**: Effort/resource estimation reports, budget breakdowns, capacity planning, SLA & KPI reviews.

### 6. Phased Roadmap & Milestone Timeline (`roadmap-timeline`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner                                                  |
+-----------------------------------------------------------------------+
| [KPI: Total Duration] [KPI: Milestones] [KPI: Parallel Tracks] [Risk] |
+-----------------------------------------------------------------------+
| [Track/Phase] | [Phase 1 Q1] | [Phase 2 Q2] | [Phase 3 Q3] | [Phase 4]|
| Track 1       | [==== Deliverable A ◆ ====]   [== Deliv B ◆ ==]       |
| Track 2       |       [=== Deliverable C ◆ ====]  [=== Deliv D ◆ ===] |
| Track 3       | [== Deliv E ==]  [===== Deliverable F ◆ =======]      |
+-----------------------------------------------------------------------+
| Bottom Split: [Key Risks & Mitigations]  |  [Dependencies & Go-Live]  |
+-----------------------------------------------------------------------+
```

### 7. Before vs After / Comparison Matrix (`before-after`)
- Top: `draw_before_after(...)` contrasting As-Is pain points (`neutral` or `new`) → Center Navy Evolution Bridge → To-Be capabilities (`upgrade` or `baseline`).
- Bottom: `draw_comparison_table(...)` scoring dimensions with semantic pills (`高`/`中`/`低` or `已达标`/`升级中`/`新建`) and inline heatbars.

### 8. System Topology & Data Pipeline (`topology-flow`)
- Divide a large `draw_section_card(...)` into 3–5 vertical Trust/Network Zones (e.g. `接入层 / DMZ` → `网关与总线` → `核心计算与AI` → `数据持久层` → `外部生态`) rendered as subtle tinted dashed rectangles (`rx=8`, `stroke-dasharray="5 3"`).
- Place icon-equipped nodes via `draw_topology_node(...)` and connect their returned anchor ports (`n1["right"] → n2["left"]`) via `draw_connector(..., style="bezier"|"elbow", label="gRPC / MQ")`.

### 9. Layered Governance / Maturity Stack (`layered-stack`)
- Combine `draw_tier_stack_card(...)` on the left with either `draw_rule_list_card(...)` or `draw_donut_chart(...)` + `draw_comparison_table(...)` on the right.

### 10. Sequence Diagram (`sequence-diagram`)
```text
+-----------------------------------------------------------------------+
| Master Header Banner                                                  |
+-----------------------------------------------------------------------+
| [Client]     [API Gateway]    [Order Svc]    [Pay Svc]   | Latency    |
|    |               |               |             |       |            |
|    |---(1) Submit->|               |             |       | [P99<30ms] |
|    |               |---(2) Create->|             |       |            |
|    |               |  +--[ALT: Balance OK]----+  |       |            |
|    |               |  |            |--(3) Pay--->|       |            |
|    |               |  | - - [Else: Fallback] - - |       |            |
|    |               |  |            |<- -Fail- - -|       |            |
|    |               |  +-----------------------+  |       |            |
| [Client]     [API Gateway]    [Order Svc]    [Pay Svc]   |            |
+-----------------------------------------------------------------------+
```
- **Best for**: Distributed transaction flows, OAuth/SSO handshakes, payment callbacks, webhook retries, agent tool-call traces.

### 11. Conditional Flowchart (`decision-flowchart`)
- Grid-aligned nodes `(col, row)` with stadium `start`/`end` capsules, elevated `process` / `subprocess` cards, amber/semantic `decision` diamonds, orthogonal `L`-bend routing, `是/否/重试` semantic pill labels, and top/bottom detour retry loops (`route="loop_top"|"loop_bottom"`).

### 12. BPMN Cross-Lane Swimlane (`cross-swimlane`)
- Combines horizontal Role/Department Swimlanes with optional top Phase Columns and supports both intra-lane and **cross-lane vertical handoffs** plus in-lane `decision` diamonds.

### 13. Hierarchical Tree / WBS / Org Chart (`tree-mindmap`)
- Set `orientation="LR"` for left-to-right capability decomposition / mindmaps (smooth Bezier branches) or `orientation="TB"` for top-down org charts & WBS breakdown trees (crisp orthogonal brackets).

### 14. Hybrid Executive One-Pager (`hybrid-canvas`)
- No limits! Use `c.cursor_y` and `c.col_rects([ratio1, ratio2, ...])` to combine ANY sections vertically or side-by-side:
  - Example: Header → KPI Strip → Sequence Diagram → Bottom Split of Rules + Footnote.
- Call `c.finalize(bottom_pad=22)` at the end and the canvas snaps to the exact pixel height of your hybrid composition!
