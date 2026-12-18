# Infographic Studio

**English** | [简体中文](./README-CN.md)

A portable, zero-dependency Agent Skill for generating **publication-grade, style-consistent vector infographics** (`SVG` + 2×/3× Retina `PNG` + optional vector `PDF`).

Built on a frozen corporate design system (`executive-navy`), a pure Python 3 programmatic layout SDK, and a 7-point machine-enforced QA pipeline — eliminating visual drift, text clipping, and off-palette colors across both single diagrams and multi-diagram executive report suites.

---

## Key Features

- **100% Locked Design System (`scripts/design_tokens.py`)**: Single source of truth for canvas `#F3F6FB`, deep navy master banners, soft card shadows, CJK/Latin-calibrated typography, **harmonious low-saturation layer themes (`LAYER_THEMES`)**, **subtle pastel domain companions (`DOMAIN_SURFACE_MAP`)**, **pure neutral structural defaults**, and opt-in semantic visual tones (no unsolicited status tags!).
- **Pure-SVG Client Icons & 50+ Official Tech Stack Logos (`scripts/icon_library.py`)**: Built-in offline vector icon pack for C-end channels & devices (`PC`, `Web`, `Mobile App`, `WeChat`, `Mini Program`, `H5`, `SDK`, `Dashboard`) plus 50+ official multi-color tech stack logos (`React`, `Vue`, `TypeScript`, `iOS`, `Android`, `HarmonyOS`, `NGINX`, `APISIX`, `Istio`, `Java`, `Spring`, `Go`, `Python`, `Kafka`, `Redis`, `PostgreSQL`, `MySQL`, `Milvus`, `Kubernetes`, `Docker`, `Prometheus`, `Grafana`, `PyTorch`, `LangChain`, etc.) — eliminating monotonous text-only architecture walls.
- **Cross-Diagram Series Consistency (`SeriesRegistry`)**: Bind domain/subsystem IDs to deterministic accent colors in a shared `series_registry.json` so multi-diagram decks stay visually unified.
- **14 Composable Layout Archetypes + Freeform Hybrid Canvas (`scripts/infographic_kit.py` + `scripts/diagram_engines.py`)**:
  1. Layered Architecture (Actors + Horizontal Layers + Vertical Cross-Cutting Pillar + Dark Footer)
  2. Module / Capability Catalog Matrix (Weighted Multi-Row Grid + Sub-groups + Flow-wrapped Chips)
  3. Executive Panorama (KPI Strip + Gradient Header Checklists + Stacked Bar Chart)
  4. End-to-End Swimlane Process Flows + Defense-in-Depth Stack + Rule Lookup Cards
  5. **Sequence Diagrams** (UML Participants, Lifelines, Activation Bars, Numbered Sync/Async/Return Arrows, `alt/opt/loop` Fragments, Self-Calls, SLA Notes)
  6. **Conditional Branching Flowcharts** (Start/End Stadium Pills, Process/Subprocess Cards, Decision Diamonds, Semantic Branch Labels & Retry Loops)
  7. **BPMN Cross-Lane Swimlane Flowcharts** (Role Lanes + Phase Columns + Cross-Lane Handoff Arrows & In-Lane Decisions)
  8. **Hierarchical Trees / WBS / Org Charts / Capability Mindmaps** (Auto-Balanced `TB` & `LR` Layouts)
  9. Resource & KPI Dashboards (Ranked Horizontal Bars + Donut Ring + Inline Heatbar Table)
  10. Phased Delivery Roadmaps (Multi-Track Gantt Bars + Milestone Diamonds)
  11. Before vs After Evolution Comparisons (`As-Is → To-Be`)
  12. Multi-Zone System Topologies (Vector Icon Nodes + Labeled Bezier/Elbow Connectors)
  13. Security & Governance Tier Stacks
  14. Unrestricted Hybrid One-Pager Composition with Auto-Fitted Canvas Height
- **Safe Existing-SVG Editor (`scripts/svg_editor.py`)**: Inspect any existing `.svg`, surgically update text (with CJK-aware pill auto-resizing and neighbor collision checks), atomically switch semantic status colors/badges, or extract a card-grouped outline for clean structural rebuilds.
- **Automated 7-Point Style & Geometry Audit (`scripts/render_and_verify.py`)**: Renders crisp high-DPI PNG/PDF via `rsvg-convert` (with Playwright fallback) and verifies XML validity, canvas bounds, text-in-box fit, pairwise text overlaps, typography floors, palette compliance, and PNG output integrity (plus `--inspect-layout` text telemetry for text-only LLMs).

---

## Showcase Gallery (`examples/output/`)

All 14 diagrams below are generated directly from [`examples/showcase_suite.py`](./examples/showcase_suite.py) sharing a single `SeriesRegistry` and verified with `render_and_verify.py --strict`.

| # | Archetype | Vector Source |
| :---: | :--- | :--- |
| 01 | [Layered System Architecture (Harmonious Layer/Domain Colors + Channel Icons)](#01--layered-system-architecture) | [SVG](./examples/output/01_system_architecture.svg) |
| 02 | [Data & Resource Allocation Dashboard](#02--data--resource-allocation-dashboard) | [SVG](./examples/output/02_resource_dashboard.svg) |
| 03 | [Phased Delivery Roadmap & As-Is / To-Be Evolution](#03--phased-delivery-roadmap--evolution) | [SVG](./examples/output/03_delivery_roadmap.svg) |
| 04 | [Multi-Zone AI & Data Pipeline Topology (with Tech Stack Logos)](#04--multi-zone-ai--data-pipeline-topology) | [SVG](./examples/output/04_ai_pipeline_topology.svg) |
| 05 | [UML / System Interaction Sequence Diagram](#05--interaction-sequence-diagram) | [SVG](./examples/output/05_sequence_diagram.svg) |
| 06 | [Conditional Branching Decision Flowchart](#06--conditional-decision-flowchart) | [SVG](./examples/output/06_decision_flowchart.svg) |
| 07 | [BPMN Cross-Lane Collaborative Swimlane](#07--bpmn-cross-lane-swimlane) | [SVG](./examples/output/07_cross_swimlane_bpmn.svg) |
| 08 | [Left-to-Right Capability WBS Mindmap (`LR`)](#08--capability-wbs-mindmap-lr) | [SVG](./examples/output/08_wbs_capability_tree.svg) |
| 09 | [1680px Full Module Catalog Matrix (Pure Structural)](#09--full-module-catalog-matrix) | [SVG](./examples/output/09_module_catalog_matrix.svg) |
| 10 | [Executive Scope Panorama & Stacked Bar Chart](#10--executive-scope-panorama) | [SVG](./examples/output/10_executive_panorama.svg) |
| 11 | [End-to-End Business Swimlanes & Governance Stack](#11--business-swimlanes--governance) | [SVG](./examples/output/11_swimlane_governance.svg) |
| 12 | [Top-Down Organization & Delivery Team Tree (`TB`)](#12--organization--team-tree-tb) | [SVG](./examples/output/12_org_wbs_tree_tb.svg) |
| 13 | [Multi-Scheme Comparison & Hybrid Executive One-Pager](#13--multi-scheme-comparison--hybrid-one-pager) | [SVG](./examples/output/13_comparison_hybrid_onepager.svg) |
| 14 | [Cloud-Native Technical Architecture (35+ Official Tech Stack Logos)](#14--cloud-native-technical-architecture) | [SVG](./examples/output/14_technical_architecture.svg) |

### 01 · Layered System Architecture
*Harmonious multi-layer color themes (`sky`/`blue`/`indigo`/`teal` + `slate` pillar), whisper-soft domain card tints (`D01`–`D06`), client/channel icons (`PC`, `App`, `WeChat`, `Mini Program`, `H5`, `SDK`), and official infra tech logo bar.*
![01 Layered System Architecture](./examples/output/01_system_architecture.png)

### 02 · Data & Resource Allocation Dashboard
*KPI strip + ranked horizontal bars + donut proportion chart + full-width breakdown table with inline heatbars.*
![02 Data & Resource Allocation Dashboard](./examples/output/02_resource_dashboard.png)

### 03 · Phased Delivery Roadmap & Evolution
*4-quarter multi-track Gantt roadmap with milestone diamonds + `As-Is → To-Be` transformation bridge.*
![03 Phased Delivery Roadmap & Evolution](./examples/output/03_delivery_roadmap.png)

### 04 · Multi-Zone AI & Data Pipeline Topology
*4 network trust zones + geometric icon nodes + labeled Bezier/straight connectors + 4-layer safety guardrails + SLA redlines.*
![04 Multi-Zone AI & Data Pipeline Topology](./examples/output/04_ai_pipeline_topology.png)

### 05 · Interaction Sequence Diagram
*Mirrored participants, lifelines, activation bars, numbered sync/async/return messages, self-call loop, `ALT` fragment with `else` divider, and right-side SLA notes.*
![05 Interaction Sequence Diagram](./examples/output/05_sequence_diagram.png)

### 06 · Conditional Decision Flowchart
*Start/end stadium capsules, subprocess & process cards, decision diamonds, orthogonal routing, semantic branch pills, and dashed retry loop.*
![06 Conditional Decision Flowchart](./examples/output/06_decision_flowchart.png)

### 07 · BPMN Cross-Lane Swimlane
*4 role swimlanes × 5 process phases with vertical cross-lane handoff arrows and in-lane decision routing.*
![07 BPMN Cross-Lane Swimlane](./examples/output/07_cross_swimlane_bpmn.png)

### 08 · Capability WBS Mindmap (`LR`)
*Left-to-right auto-balanced capability tree (`orientation="LR"`) with smooth Bezier branches in pure structural default mode.*
![08 Capability WBS Mindmap LR](./examples/output/08_wbs_capability_tree.png)

### 09 · Full Module Catalog Matrix
*1680px weighted 3×3 domain grid (`draw_domain_card`) with auto-equalized row heights and natural flow-wrapped pills.*
![09 Full Module Catalog Matrix](./examples/output/09_module_catalog_matrix.png)

### 10 · Executive Scope Panorama
*5-KPI summary strip + 3 equal-height gradient-header checklists + 9-domain stacked bar distribution chart.*
![10 Executive Scope Panorama](./examples/output/10_executive_panorama.png)

### 11 · Business Swimlanes & Governance
*3 end-to-end horizontal value streams + 4-layer defense-in-depth stack + 5 domain boundary rulings.*
![11 Business Swimlanes & Governance](./examples/output/11_swimlane_governance.png)

### 12 · Organization & Team Tree (`TB`)
*Top-down orthogonal bracket tree (`orientation="TB"`) combined with a 4-KPI engineering efficiency strip.*
![12 Organization & Team Tree TB](./examples/output/12_org_wbs_tree_tb.png)

### 13 · Multi-Scheme Comparison & Hybrid One-Pager
*Decision KPI strip + multi-option scoring matrix with heatbars + 3-year TCO donut chart + ARB landing guardrails.*
![13 Multi-Scheme Comparison & Hybrid One-Pager](./examples/output/13_comparison_hybrid_onepager.png)

### 14 · Cloud-Native Technical Architecture
*Full-stack technical architecture with harmonious layer & compute-cluster color separation plus 35+ pure-vector official tech stack logos (`React`, `Vue`, `iOS`, `Android`, `HarmonyOS`, `WeChat`, `Mini Program`, `NGINX`, `APISIX`, `Istio`, `Java`, `Spring`, `Go`, `Python`, `PyTorch`, `Kafka`, `Redis`, `PostgreSQL`, `Milvus`, `Kubernetes`, `Docker`, `Prometheus`, `Grafana`, etc.).*
![14 Cloud-Native Technical Architecture](./examples/output/14_technical_architecture.png)

---

## Directory Structure

```text
infographic-studio/
├── SKILL.md                      # Agent instructions & mandatory 5-step QA workflow
├── README.md                     # Distribution & quickstart documentation (English)
├── README-CN.md                  # Distribution & quickstart documentation (Simplified Chinese)
├── LICENSE                       # PolyForm Noncommercial License 1.0.0
├── NOTICE                        # Required attribution & commercial licensing notice
├── .gitignore
├── scripts/
│   ├── design_tokens.py          # Frozen visual tokens, layer themes, domain surfaces & palette allowlist
│   ├── icon_library.py           # 36 pure-SVG UI/channel icons + 50+ official vector tech stack logos
│   ├── diagram_engines.py        # Sequence, Flowchart, BPMN Cross-Swimlane & Tree engines
│   ├── infographic_kit.py        # Pure Python 3 stdlib vector layout SDK
│   ├── svg_editor.py             # Safe surgical SVG editor & card outline extractor
│   └── render_and_verify.py      # High-DPI PNG/PDF renderer & 7-point QA auditor (+ --inspect-layout)
├── references/
│   ├── design-system.md          # Complete design token & typography specification
│   ├── layout-archetypes.md      # Blueprints for all 14 archetypes & hybrid layouts
│   ├── component-api.md          # Portable Python SDK API cheat sheet
│   └── editing-existing.md       # 3-tier protocol for modifying existing infographics
└── examples/
    ├── showcase_suite.py         # Runnable 14-diagram complete archetype showcase generator
    └── output/                   # Pre-rendered full gallery (01–14 SVGs + 2x Retina PNGs)
```

---

## Requirements

- **Python 3.9+** (standard library only — zero `pip` dependencies required for SVG generation)
- **SVG-to-PNG Renderer** (either one):
  - `rsvg-convert` *(Recommended — fastest & crispest CJK rendering)*:
    - macOS: `brew install librsvg`
    - Debian/Ubuntu: `sudo apt-get install librsvg2-bin`
  - Or **Playwright** (`pip install playwright && playwright install chromium`) as automatic fallback.

---

## Installation

Copy or symlink the `infographic-studio/` directory into your agent's skills root:

```bash
# Workspace-level (shared via Git with your team)
cp -R infographic-studio /path/to/your-project/.agents/skills/infographic-studio

# User-global (available across all projects)
cp -R infographic-studio ~/.agents/skills/infographic-studio
```

---

## Quick Test

Run the bundled generic showcase suite and strict 7-point QA audit:

```bash
cd infographic-studio
python3 examples/showcase_suite.py
python3 scripts/render_and_verify.py examples/output --strict --inspect-layout
```

Optional 3× ultra-HD PNG + vector PDF export:

```bash
python3 scripts/render_and_verify.py examples/output --scale 3 --pdf --strict
```

---

## License

This project is **dual-licensed**:

- **Noncommercial Use (Free)**: Licensed under the **[PolyForm Noncommercial License 1.0.0](./LICENSE)** (`PolyForm-Noncommercial-1.0.0`). Free for personal study, hobby projects, research, educational institutions, charities, and noncommercial organizations. See [NOTICE](./NOTICE) for required attribution notices.
- **Commercial Use (Commercial License Required)**: Any commercial application — including internal enterprise/company usage, commercial consulting/client deliverables, SaaS platforms, or bundled commercial products — is **not** covered by the PolyForm Noncommercial License and requires a separate **Commercial License** from the copyright holder. Please contact the repository maintainer to obtain commercial licensing terms.
