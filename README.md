# Infographic Studio

**English** | [简体中文](./README-CN.md)

A portable, zero-dependency Agent Skill for generating **publication-grade, style-consistent vector infographics** (`SVG` + 2×/3× Retina `PNG` + optional vector `PDF`).

Built on a frozen corporate design system (`executive-navy`), a pure Python 3 programmatic layout SDK, and a 7-point machine-enforced QA pipeline — eliminating visual drift, text clipping, and off-palette colors across both single diagrams and multi-diagram executive report suites.

---

## Key Features

- **100% Locked Design System (`scripts/design_tokens.py`)**: Single source of truth for canvas `#F3F6FB`, deep navy master banners, soft card shadows, CJK/Latin-calibrated typography, cool corporate domain accents, **pure neutral structural defaults**, and opt-in semantic visual tones (no unsolicited status tags!).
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
│   ├── design_tokens.py          # Frozen visual tokens & approved palette allowlist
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
    ├── showcase_suite.py         # Runnable 13-diagram complete archetype showcase generator
    └── output/                   # Pre-rendered full gallery (01–13 SVGs + 2x Retina PNGs)
```

---

## Included Showcase Gallery (`examples/output/`)

| # | File | Archetype Covered |
|---|---|---|
| 01 | `01_system_architecture` | Layered Architecture (Pure Structural Default, 4H + 1V + Dark Footer) |
| 02 | `02_resource_dashboard` | Data & Resource Dashboard (KPI + Horizontal Bar + Donut + Heatbar Table) |
| 03 | `03_delivery_roadmap` | Phased Delivery Roadmap (Gantt + Milestones) + `As-Is → To-Be` Evolution |
| 04 | `04_ai_pipeline_topology` | Multi-Zone System Topology + 4-Layer Safety Guardrails + SLA Redlines |
| 05 | `05_sequence_diagram` | UML / System Interaction Sequence Diagram (`ALT` + Self-Call + SLA Notes) |
| 06 | `06_decision_flowchart` | Conditional Branching Flowchart (Diamonds + Semantic Pills + Retry Loop) |
| 07 | `07_cross_swimlane_bpmn` | BPMN Cross-Lane Swimlane Flowchart (Role Lanes × Phase Columns) |
| 08 | `08_wbs_capability_tree` | Left-to-Right Capability WBS / Mindmap Tree (`orientation="LR"`, Pure Structural) |
| 09 | `09_module_catalog_matrix` | 1680px Weighted 3×3 Module / Capability Matrix (`draw_domain_card`, Pure Structural) |
| 10 | `10_executive_panorama` | Executive Panorama (KPI Strip + 3 Gradient Columns + Stacked Bar Chart) |
| 11 | `11_swimlane_governance` | End-to-End Business Swimlanes + Defense-in-Depth Stack + Boundary Rulings |
| 12 | `12_org_wbs_tree_tb` | Top-Down Organization & Delivery Team Tree (`orientation="TB"`) + KPI Strip |
| 13 | `13_comparison_hybrid_onepager` | Multi-Scheme Comparison Matrix + TCO Donut + ARB Rulings (Hybrid One-Pager) |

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
