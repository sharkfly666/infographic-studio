#!/usr/bin/env python3
"""Generic, Public-Safe Showcase Suite for Infographic Studio (Complete 14-Diagram Gallery).

Generates 14 publication-grade infographics for a generic cloud-native enterprise
platform ("Enterprise Cloud-Native Platform") using a shared SeriesRegistry
covering 100% of all 14 supported archetypes, harmonious layer/domain coloring,
client channel icons, and official tech stack vector logos:
  01. 01_system_architecture        — Layered System Architecture (Harmonious Layer/Domain Colors + Channel Icons)
  02. 02_resource_dashboard         — KPI & Resource Allocation Dashboard (KPI + H-Bar + Donut + Table)
  03. 03_delivery_roadmap           — Phased Delivery Roadmap & As-Is/To-Be Evolution Comparison
  04. 04_ai_pipeline_topology       — Multi-Zone AI & Data Topology + Tech Stack Logos + 4-Layer Guardrails
  05. 05_sequence_diagram           — UML / System Interaction Sequence Diagram (ALT/Self-Call/SLA)
  06. 06_decision_flowchart         — Conditional Branching & Release Decision Flowchart
  07. 07_cross_swimlane_bpmn        — BPMN Cross-Lane Collaborative Swimlane Flowchart
  08. 08_wbs_capability_tree        — Left-to-Right Capability WBS Mindmap Tree (LR, Pure Structural)
  09. 09_module_catalog_matrix      — Full 1680px Weighted 3x3 Module / Capability Matrix (Pure Structural)
  10. 10_executive_panorama         — Executive Scope Panorama (KPI + 3 Gradient Columns + Stacked Bar)
  11. 11_swimlane_governance        — End-to-End Business Swimlanes + Defense Stack + Boundary Rulings
  12. 12_org_wbs_tree_tb            — Top-Down Organization & Engineering Delivery Tree (TB)
  13. 13_comparison_hybrid_onepager — Multi-Scheme Architecture Comparison & Hybrid Executive One-Pager
  14. 14_technical_architecture     — Cloud-Native Technical Architecture (Layer Coloring + 35+ Official Tech Logos)

Run:
  python3 showcase_suite.py
  python3 ../scripts/render_and_verify.py ./output --strict --inspect-layout
"""

from __future__ import annotations

import sys
from pathlib import Path

EXAMPLE_DIR = Path(__file__).resolve().parent
SKILL_SCRIPTS = EXAMPLE_DIR.parent / "scripts"
sys.path.insert(0, str(SKILL_SCRIPTS))

from infographic_kit import InfographicCanvas, SeriesRegistry  # noqa: E402

OUT_DIR = EXAMPLE_DIR / "output"


def build_shared_registry() -> SeriesRegistry:
    reg = SeriesRegistry()
    domains = [
        ("D01", "核心交易与订单"),
        ("D02", "增长与营销引擎"),
        ("D03", "数据智能与推荐"),
        ("D04", "合作伙伴与供应"),
        ("D05", "智能客服与诊断"),
        ("D06", "经营分析与配置"),
        ("D07", "云原生与 AI 底座"),
        ("D08", "开放网关与集成"),
        ("D09", "统一运维与安全"),
    ]
    for code, name in domains:
        reg.register_domain(code, name)
    reg.save(OUT_DIR / "series_registry.json")
    return reg


def gen_01_system_architecture(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级云原生平台 · 总体系统架构图",
        subtitle="4 横分层（多端触点 / 核心业务中台 / 云原生与 AI 底座 / 开放网关总线）+ 1 纵贯穿（统一运维与安全保障）",
        badges=[
            {"text": "9 大业务域", "color": "#3B82F6"},
            {"text": "4 横 + 1 纵", "color": "#0EA5E9"},
            {"text": "云原生多活架构", "color": "#10B981"},
        ],
    )

    main_w = 1314.0
    right_w = 224.0
    c.draw_actor_strip(
        actors=[
            {
                "title": "个人终端用户",
                "sub": "PC Web / App / 微信 / 小程序",
                "color": "#0284C7",
                "icon": "users",
                "channel_icons": ["pc", "mobile", "wechat", "miniprogram"],
            },
            {
                "title": "内部运营与客服",
                "sub": "PC 工作台 / 经营大屏 / 工单",
                "color": "#1D4ED8",
                "icon": "pc",
                "channel_icons": ["dashboard", "headset"],
            },
            {
                "title": "合作伙伴与供应商",
                "sub": "多租户门户 / 商品同步 / 结算",
                "color": "#0D9488",
                "icon": "partner",
            },
            {
                "title": "外部企业生态",
                "sub": "OpenAPI / Webhook / 第三方集成",
                "color": "#4F46E5",
                "icon": "cloud",
            },
        ],
        main_w=main_w,
        right_actor={
            "title": "SRE 与安全团队",
            "sub": "可观测 / 容灾演练 / 合规",
            "color": "#334155",
            "icon": "shield",
        },
        right_w=right_w,
    )

    top_layers_y = c.cursor_y

    # LAYER 01 — Sky Theme (Multi-Channel Presentation & Client Touchpoints)
    l1_h = 128.0
    ix, iy, iw, ih = c.draw_layer_band(
        top_layers_y, l1_h, "LAYER 01", ["应用展现层"], "多端触点与门户",
        w=main_w, theme="sky", icon="mobile",
    )
    (p1x, p1w), (p2x, p2w), (p3x, p3w) = c.col_rects([1.68, 1.0, 0.96], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "多端消费者触点（D01）",
        [
            {"label": "PC Web 门户", "icon": "pc"},
            {"label": "iOS / Android App", "icon": "mobile"},
            {"label": "微信服务号", "logo": "wechat"},
            {"label": "微信小程序", "logo": "miniprogram"},
            {"label": "移动 H5 触点", "logo": "html5"},
            {"label": "嵌入式 SDK", "icon": "sdk"},
        ],
        cols=3,
        icon="web",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "交互体验与搭建前台（D02）",
        [
            {"label": "动态专题页", "icon": "web"},
            {"label": "低代码活动页", "icon": "layout"},
            {"label": "智能导览面板", "icon": "ai"},
            {"label": "行业模板中心", "icon": "cube"},
        ],
        cols=2,
        icon="layout",
    )
    c.draw_sub_panel(
        p3x, iy, p3w, ih, "企业管理门户（D06 / D04）",
        [
            {"label": "PC 运营工作台", "icon": "pc"},
            {"label": "实时决策大屏", "icon": "dashboard"},
            {"label": "伙伴控制台", "icon": "partner"},
            {"label": "多语言国际站", "icon": "globe"},
        ],
        cols=2,
        icon="dashboard",
    )

    # LAYER 02 — Royal Blue Spine + 6 Harmoniously Tinted Domain Cards (D01-D06)
    l2_y = top_layers_y + l1_h + 14.0
    l2_h = 336.0
    ix, iy, iw, ih = c.draw_layer_band(
        l2_y, l2_h, "LAYER 02", ["核心业务", "服务层"], "6 大核心领域中台",
        w=main_w, theme="blue", icon="layers",
    )
    row_h1 = 154.0
    row_h2 = 150.0
    c_spans = c.col_rects([1, 1, 1], gap=12.0, x=ix, width=iw)
    domains_r1 = [
        ("D01", "核心交易与订单服务", "cart", "交易闭环：账户 / 商品目录 / 购物车 / 订单 / 混合支付",
         ["多币种结算", "订阅计费引擎", "组合定价中心", "账户与会员域", "订单状态机", "履约调度域"]),
        ("D02", "增长与营销引擎", "megaphone", "低代码活动编排：自动化触达与多渠道促活工具",
         ["场景化促活组件", "自动化工作流", "投放归因看板", "可视化页面搭建", "行业营销套件", "优惠规则中心"]),
        ("D03", "数据智能与推荐服务", "chart", "数据智能中台：实时特征、个性化推荐与智能风控",
         ["多路召回引擎", "全景客户画像", "商品知识图谱", "实时标签中心", "异常流量监控", "模型智能反作弊"]),
    ]
    for (cx, cw), (code, title, d_icon, sub, items) in zip(c_spans, domains_r1):
        c.draw_sub_panel(
            cx, iy, cw, row_h1, title, items, cols=2,
            code=code, accent=reg.color_for(code), subtitle=sub, icon=d_icon,
        )

    domains_r2 = [
        ("D04", "合作伙伴与供应服务", "partner", "全生命周期管理：入驻审批 / 库存同步 / 清分评分",
         ["多租户开放接入", "商品模型标准化", "联合投放管理", "自动对账结算", "经营分析报表", "履约信用评分"]),
        ("D05", "智能客服与诊断服务", "headset", "智能排障闭环：AI 辅助应答、工单自动化与策略仲裁",
         ["全渠道工单中心", "智能路由与分派", "全链路诊断工具", "自动赔付策略", "动态仲裁规则库"]),
        ("D06", "经营分析与配置服务", "settings", "统一配置与风控：全局参数、多维指标与审计留痕",
         ["业务规则配置中心", "审批与操作留痕", "实时指标统计分析", "多维自助导出", "业务风控策略台"]),
    ]
    for (cx, cw), (code, title, d_icon, sub, items) in zip(c_spans, domains_r2):
        c.draw_sub_panel(
            cx, iy + row_h1 + 12.0, cw, row_h2, title, items, cols=2,
            code=code, accent=reg.color_for(code), subtitle=sub, icon=d_icon,
        )

    # LAYER 03 — Indigo Theme (Cloud-Native Platform & AI Base)
    l3_y = l2_y + l2_h + 14.0
    l3_h = 128.0
    ix, iy, iw, ih = c.draw_layer_band(
        l3_y, l3_h, "LAYER 03", ["云原生与", "AI 底座层"], "D07 · 技术中台",
        w=main_w, theme="indigo", icon="ai",
    )
    (p1x, p1w), (p2x, p2w), (p3x, p3w) = c.col_rects([1.50, 1.05, 1.0], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "D07-1 标准化公共组件仓库",
        [
            {"label": "UI 设计组件", "icon": "layout"},
            {"label": "埋点采集 SDK", "icon": "sdk"},
            {"label": "统一认证 SSO", "icon": "lock"},
            {"label": "客群圈选引擎", "icon": "users"},
            {"label": "消息通知中心", "icon": "bell"},
            {"label": "原子风控组件", "icon": "shield"},
        ],
        cols=3,
        icon="cube",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "D07-2 AI 智能体与模型编排底座",
        [
            {"label": "多模态智能助手（导览 / 问答）", "icon": "ai"},
            {"label": "大模型路由与 RAG 编排引擎", "icon": "search"},
        ],
        cols=1,
        icon="ai",
    )
    c.draw_sub_panel(
        p3x, iy, p3w, ih, "D07-3 高并发弹性通路保障",
        [
            {"label": "异步削峰队列与流量调度", "icon": "queue"},
            {"label": "分布式幂等锁与失败自动补偿", "icon": "bolt"},
        ],
        cols=1,
        icon="bolt",
    )

    # LAYER 04 — Teal Theme (Open Gateway & Integration Bus)
    l4_y = l3_y + l3_h + 14.0
    l4_h = 120.0
    ix, iy, iw, ih = c.draw_layer_band(
        l4_y, l4_h, "LAYER 04", ["开放网关", "总线层"], "D08 · 开放集成",
        w=main_w, theme="teal", icon="gateway",
    )
    (p1x, p1w), (p2x, p2w) = c.col_rects([2.05, 1.0], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "D08-1 网关基础治理与流量管控（8 大核心能力）",
        ["统一鉴权", "服务编排", "协议转换", "限流熔断", "灰度发布", "接口封装", "在线调试", "异常告警"],
        cols=4,
        icon="gateway",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "D08-2 业务能力开放平台",
        [
            {"label": "对内标准原子服务目录", "icon": "layers"},
            {"label": "对外生态 OpenAPI 与 Webhook", "icon": "link"},
        ],
        cols=1,
        icon="link",
    )

    # Right Vertical Cross-Cutting Pillar — Executive Slate Theme
    pillar_h = (l4_y + l4_h) - top_layers_y
    c.draw_vertical_pillar(
        c.pad_x + main_w + 14.0, top_layers_y, right_w, pillar_h,
        overline="纵向贯穿 · D09",
        title="统一运维与安全",
        caption="全栈可观测与高可用保障",
        theme="slate",
        icon="shield",
        sections=[
            {
                "title": "D09-1 监控与可观测",
                "icon": "eye",
                "items": [
                    {"label": "链路追踪 APM", "icon": "eye"},
                    {"label": "态势拓扑大屏", "icon": "dashboard"},
                    {"label": "自动巡检拨测", "icon": "check"},
                ],
            },
            {
                "title": "D09-2 容灾与自愈",
                "icon": "server",
                "items": [
                    {"label": "多活容灾切换", "icon": "cloud"},
                    {"label": "故障自动愈合", "icon": "bolt"},
                ],
            },
            {
                "title": "D09-3 零信任安全",
                "icon": "lock",
                "items": [
                    {"label": "全周期身份治理", "icon": "users"},
                    {"label": "细粒度 RBAC", "icon": "lock"},
                    {"label": "加密与合规审计", "icon": "shield"},
                    {"label": "安全风控联动", "icon": "alert"},
                ],
            },
        ],
    )

    c.set_y(l4_y + l4_h + 14.0)
    c.draw_dark_footer(
        title="底层云原生基础设施与主流技术底座支撑",
        tech_items=[
            {"label": "Kubernetes", "logo": "kubernetes"},
            {"label": "Docker", "logo": "docker"},
            {"label": "PostgreSQL", "logo": "postgresql"},
            {"label": "Redis 集群", "logo": "redis"},
            {"label": "Apache Kafka", "logo": "kafka"},
            {"label": "Elasticsearch", "logo": "elasticsearch"},
            {"label": "MinIO 对象存储", "logo": "minio"},
            {"label": "OpenTelemetry", "logo": "opentelemetry"},
        ],
    )
    return c.save(OUT_DIR / "01_system_architecture.svg")


def gen_02_resource_dashboard(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台年度研发投入与优先级规划看板",
        subtitle="基于年度 37 项重点需求测算｜按优先级梯度（P0 必保 / P1 重点 / P2 演进 / 日常运维）结构化呈现预算分布",
        badges=[
            {"text": "总计 1,420 人天", "color": "#3B82F6"},
            {"text": "9 大业务域", "color": "#0EA5E9"},
            {"text": "年度基准视图", "color": "#10B981"},
        ],
    )

    c.draw_kpi_strip([
        {"label": "总规划研发投入", "value": "1,420", "sub": "人天 · 含架构/研发/测试发布", "status": "default"},
        {"label": "P0 核心必保", "value": "580", "sub": "占比 40.8% · 15 项关键突破", "status": "rose", "delta": "优先保障", "delta_status": "rose"},
        {"label": "P1 重点演进", "value": "390", "sub": "占比 27.5% · 12 项引擎优化", "status": "emerald"},
        {"label": "P2 技术攻坚", "value": "340", "sub": "占比 23.9% · 10 项 AI/高可用", "status": "amber"},
        {"label": "常规治理维护", "value": "110", "sub": "占比 7.8% · 底座稳定护航", "status": "slate"},
    ])

    mid_y = c.cursor_y
    mid_h = 342.0
    (lx, lw), (rx, rw) = c.col_rects([1.48, 1.0], gap=14.0)

    c.draw_horizontal_bar_chart(
        lx, mid_y, lw, mid_h,
        title="各业务域研发投入分布排行（按人天降序）",
        subtitle="D01 核心交易、D07 AI 底座与 D04 合作伙伴域合计占总投入的 53.9%",
        rows=[
            {"label": "D01 核心交易与订单", "value": 295, "pct": "20.8%", "color": reg.color_for("D01")},
            {"label": "D07 云原生与 AI 底座", "value": 245, "pct": "17.3%", "color": reg.color_for("D07")},
            {"label": "D04 合作伙伴与供应", "value": 225, "pct": "15.8%", "color": reg.color_for("D04")},
            {"label": "D02 增长与营销引擎", "value": 180, "pct": "12.7%", "color": reg.color_for("D02")},
            {"label": "D03 数据智能与推荐", "value": 155, "pct": "10.9%", "color": reg.color_for("D03")},
            {"label": "D05 智能客服与诊断", "value": 125, "pct": "8.8%", "color": reg.color_for("D05")},
            {"label": "D09 统一运维与安全", "value": 105, "pct": "7.4%", "color": reg.color_for("D09")},
            {"label": "D06 / D08 配置与网关", "value": 90, "pct": "6.3%", "color": reg.color_for("D08")},
        ],
        unit="人天",
    )

    c.draw_donut_chart(
        rx, mid_y, rw, mid_h,
        title="优先级投入占比结构",
        subtitle="P0 + P2 技术攻坚占比达 64.7%，聚焦核心增长与智能化",
        slices=[
            {"label": "P0 核心必保（15项）", "value": 580, "display": "580人天", "status": "rose"},
            {"label": "P1 重点演进（12项）", "value": 390, "display": "390人天", "status": "emerald"},
            {"label": "P2 技术攻坚（10项）", "value": 340, "display": "340人天", "status": "amber"},
            {"label": "常规治理（47项）", "value": 110, "display": "110人天", "status": "default"},
        ],
        center_value="1,420",
        center_label="总人天",
    )
    c.set_y(mid_y + mid_h + 14.0)

    tbl_bottom = c.draw_comparison_table(
        c.pad_x, c.cursor_y, c.content_w,
        title="重点交付包投入规模与风险评估明细（Top 6 核心包）",
        subtitle="标准研发投入配比：需求架构 25% + 核心前后端开发 50% + 联调压测与灰度上线 25%",
        columns=[
            {"title": "业务域归属", "ratio": 1.4, "align": "start"},
            {"title": "核心交付包内容", "ratio": 2.0, "align": "start"},
            {"title": "优先级", "ratio": 0.85, "align": "center"},
            {"title": "投入规模占比（最大 300 人天）", "ratio": 2.1, "align": "start"},
            {"title": "计划窗口", "ratio": 0.9, "align": "center"},
            {"title": "关键依赖与风险控制", "ratio": 2.2, "align": "start"},
        ],
        rows=[
            [
                {"text": "D01 核心交易", "bold": True, "color": reg.color_for("D01")},
                "订阅计费引擎 / 组合定价 / 多币种清分",
                {"pill": "P0 必保", "status": "rose"},
                {"bar": 295, "max": 300, "label": "295 人天", "status": "rose"},
                "Q1–Q2",
                "需提前对齐支付清算通道改造与峰值压测",
            ],
            [
                {"text": "D07 AI 底座", "bold": True, "color": reg.color_for("D07")},
                "多模态智能助手 / RAG 编排 / 弹性削峰",
                {"pill": "P2 攻坚", "status": "amber"},
                {"bar": 245, "max": 300, "label": "245 人天", "status": "amber"},
                "Q1–Q3",
                "提前锁定 GPU 推理算力配额与内容安全审校",
            ],
            [
                {"text": "D04 合作生态", "bold": True, "color": reg.color_for("D04")},
                "多租户开放接入 / 联合投放 / 自动对账评分",
                {"pill": "P0 必保", "status": "rose"},
                {"bar": 225, "max": 300, "label": "225 人天", "status": "rose"},
                "Q2–Q3",
                "财务对账口径需与业财系统 T+1 清分严格一致",
            ],
            [
                {"text": "D02 营销引擎", "bold": True, "color": reg.color_for("D02")},
                "自动化工作流 / 可视化搭建 / 投放归因",
                {"pill": "P1 重点", "status": "emerald"},
                {"bar": 180, "max": 300, "label": "180 人天", "status": "emerald"},
                "Q1–Q2",
                "新组件协议需平滑兼容历史 200+ 存量页面",
            ],
            [
                {"text": "D03 数据智能", "bold": True, "color": reg.color_for("D03")},
                "全景客户画像 / 知识图谱 / 模型侧反作弊",
                {"pill": "P1 重点", "status": "emerald"},
                {"bar": 155, "max": 300, "label": "155 人天", "status": "emerald"},
                "Q2–Q3",
                "流式特征计算链路端到端延迟需控在 200ms 内",
            ],
            [
                {"text": "D09 运维安全", "bold": True, "color": reg.color_for("D09")},
                "自动化巡检 / 多活容灾演练 / 故障自愈",
                {"pill": "P2 攻坚", "status": "amber"},
                {"bar": 105, "max": 300, "label": "105 人天", "status": "amber"},
                "Q3–Q4",
                "须完成双活无缝切换演练与 RTO < 3 分钟验收",
            ],
        ],
        row_h=38.0,
    )
    c.set_y(tbl_bottom + 6.0)
    c.draw_footnote(
        left_text="注：本看板由 Infographic Studio SDK 生成，业务域色标通过 series_registry.json 与系列架构图保持 100% 锁定一致。",
        right_text="Showcase Example · Infographic Studio",
    )
    return c.save(OUT_DIR / "02_resource_dashboard.svg")


def gen_03_delivery_roadmap(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台年度演进路线图与架构升级收益全景",
        subtitle="分四阶段平滑演进（底座夯实 → 核心突破 → AI 与生态扩张 → 多活自愈收官）｜按交付进度跟踪关键里程碑",
        counters=[
            {"text": "已完成 5", "status": "emerald"},
            {"text": "进行中 5", "status": "amber"},
            {"text": "规划中 5", "status": "default"},
            {"text": "4 大里程碑", "status": "slate"},
        ],
    )

    c.draw_roadmap(
        title="一、年度四阶段并行交付路线图（菱形 ◆ 为关键架构评审 / 上线里程碑）",
        subtitle="跨 5 条并行研发泳道 · 核心高优能力于 Q2 提前释放业务价值",
        phases=[
            {"label": "Q1 · 底座夯实与解耦", "sub": "1月 – 3月"},
            {"label": "Q2 · 核心能力集中上线", "sub": "4月 – 6月"},
            {"label": "Q3 · AI 赋能与生态开放", "sub": "7月 – 9月"},
            {"label": "Q4 · 多活压测与全面收官", "sub": "10月 – 12月"},
        ],
        tracks=[
            {
                "label": "核心交易与触点",
                "sub": "D01 核心交易域",
                "color": reg.color_for("D01"),
                "items": [
                    {"start": 0.0, "end": 1.1, "label": "多语言国际站 & 交互体验优化", "status": "emerald", "milestone": True},
                    {"start": 0.4, "end": 1.9, "label": "订阅计费引擎 & 动态专题中心", "status": "amber", "milestone": True},
                    {"start": 2.0, "end": 3.2, "label": "组合定价引擎全域推广", "status": "default", "milestone": True},
                ],
            },
            {
                "label": "增长引擎与智能",
                "sub": "D02 / D03",
                "color": reg.color_for("D02"),
                "items": [
                    {"start": 0.1, "end": 1.5, "label": "自动化工作流 & 可视化搭建升级", "status": "emerald", "milestone": True},
                    {"start": 1.5, "end": 2.8, "label": "全景客户画像 & 投放归因分析", "status": "amber", "milestone": True},
                    {"start": 2.2, "end": 3.6, "label": "模型侧反作弊与流量安全闭环", "status": "default", "milestone": True},
                ],
            },
            {
                "label": "合作生态与客服",
                "sub": "D04 / D05",
                "color": reg.color_for("D04"),
                "items": [
                    {"start": 0.5, "end": 2.0, "label": "多租户开放接入 & 商品标准化", "status": "emerald", "milestone": True},
                    {"start": 1.2, "end": 2.7, "label": "智能工单诊断 & 动态策略仲裁", "status": "amber", "milestone": True},
                    {"start": 2.7, "end": 3.8, "label": "自动清分对账与履约信用评分", "status": "default", "milestone": True},
                ],
            },
            {
                "label": "云原生与开放网关",
                "sub": "D07 / D08",
                "color": reg.color_for("D07"),
                "items": [
                    {"start": 0.0, "end": 1.8, "label": "弹性削峰队列与分布式幂等补偿", "status": "emerald", "milestone": True},
                    {"start": 1.0, "end": 2.9, "label": "多模态智能助手 & RAG 编排底座", "status": "amber", "milestone": True},
                    {"start": 2.4, "end": 3.8, "label": "OpenAPI 与生态能力开放平台", "status": "default", "milestone": True},
                ],
            },
            {
                "label": "经营治理与高可用",
                "sub": "D06 / D09",
                "color": reg.color_for("D09"),
                "items": [
                    {"start": 0.2, "end": 1.6, "label": "统一规则配置与风险管控平台", "status": "emerald"},
                    {"start": 1.8, "end": 3.2, "label": "全链路自动化巡检与可观测体系", "status": "amber", "milestone": True},
                    {"start": 3.0, "end": 4.0, "label": "双活容灾演练与故障自愈验收", "status": "default", "milestone": True},
                ],
            },
        ],
        track_h=74.0,
    )

    c.draw_before_after(
        title="二、年度架构升级前后核心能力跃迁对比（As-Is 痛点 vs To-Be 目标态）",
        subtitle="以可量化 SLA、复用率与研发交付效率衡量年度架构演进投资回报（ROI）",
        before={
            "title": "改造前现状痛点（As-Is）",
            "status": "neutral",
            "items": [
                {"tag": "痛点 1", "title": "多端页面硬编码开发，新场景上线周期 2–3 周", "desc": "缺少低代码搭建与标准化组件库，跨团队重复建设占比超 40%"},
                {"tag": "痛点 2", "title": "风控与诊断分散在多个孤岛系统，排障高度依赖人工", "desc": "支付与履约异常平均定位耗时 > 45 分钟，客诉响应周期长"},
                {"tag": "痛点 3", "title": "大促峰值易出现级联雪崩，缺少自动降级与自愈", "desc": "外部依赖超时无异步补偿，核心交易链路年可用性仅 99.9%"},
            ],
        },
        after={
            "title": "升级后目标态能力（To-Be）",
            "status": "upgrade",
            "items": [
                {"tag": "跃迁 1", "title": "可视化工作流 + 组件编排，新活动 1 天内敏捷上线", "desc": "页面与营销组件复用率提升至 80%+，行业套件支持热插拔装配"},
                {"tag": "跃迁 2", "title": "四层纵深风控 + 智能链路诊断，故障秒级定界", "desc": "全链路根因定位与策略仲裁上线，人工工单介入率下降 65%"},
                {"tag": "跃迁 3", "title": "弹性削峰通路 + 多活自愈架构，SLA 迈向 99.99%", "desc": "峰值流量支撑 5× 自动扩容，跨机房故障恢复 RTO < 3 分钟"},
            ],
        },
        bridge_label="架构升级",
        height=296.0,
    )

    c.draw_dark_footer(
        title="里程碑评审与架构变更治理机制",
        body="每季度末执行架构评审委员会（ARB）与全链路压测门禁；需求变更须经领域能力目录（D01–D09）唯一归口复核。",
        legend=[("emerald", "已完成"), ("amber", "进行中"), ("default", "规划中")],
        legend_label="交付进度图例：",
    )
    return c.save(OUT_DIR / "03_delivery_roadmap.svg")


def gen_04_ai_pipeline_topology(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级 AI 编排底座与高并发数据链路拓扑图",
        subtitle="覆盖端侧多渠道接入、开放网关、AI 编排推理与安全护栏的端到端技术拓扑与 SLA 验收边界",
        badges=[
            {"text": "端到端 < 200ms", "color": "#10B981"},
            {"text": "多模型路由编排", "color": "#0EA5E9"},
            {"text": "4 层安全护栏", "color": "#3B82F6"},
        ],
    )

    topo_y = c.cursor_y
    topo_h = 412.0
    ix, iy, iw, ih = c.draw_section_card(
        c.pad_x, topo_y, c.content_w, topo_h,
        title="一、端到端智能助手与实时推荐技术拓扑（4 大逻辑网络域）",
        subtitle="通过统一开放网关实现内外网隔离与协议标准化；在线推理引擎与实时数仓采用事件流异步解耦",
        right_text="协议规范：HTTPS / gRPC / Kafka / MCP",
        icon="layers",
    )

    zones = [
        ("ZONE 01 · 多端接入域", "#EFF6FF", "#93C5FD", "#1D4ED8"),
        ("ZONE 02 · 网关与总线域", "#F0FDFA", "#84E1BC", "#0F766E"),
        ("ZONE 03 · AI 编排与计算域", "#FFFBEB", "#FCD34D", "#B45309"),
        ("ZONE 04 · 知识数据与交易域", "#EEF2FF", "#C7D2FE", "#4338CA"),
    ]
    z_rects = c.col_rects([1.0, 0.96, 1.2, 1.1], gap=48.0, x=ix, width=iw)
    for (zx, zw), (ztitle, zbg, zbd, zfg) in zip(z_rects, zones):
        c.rect(zx, iy, zw, ih, fill=zbg, stroke=zbd, stroke_width=1.2, rx=8, stroke_dasharray="5 3")
        c.text(zx + zw / 2.0, iy + 22, ztitle, size=12.0, weight=700, fill=zfg, anchor="middle")

    z0x, z0w = z_rects[0]
    z1x, z1w = z_rects[1]
    z2x, z2w = z_rects[2]
    z3x, z3w = z_rects[3]
    ny0 = iy + 36.0

    n_app = c.draw_topology_node(
        z0x + 14, ny0, z0w - 28, 86,
        title="多端消费者应用", subtitle="PC Web / App / 微信小程序\n实时行为埋点与智能对话入口",
        badge="D01", accent=reg.color_for("D01"), icon="mobile",
    )
    n_bportal = c.draw_topology_node(
        z0x + 14, ny0 + 104, z0w - 28, 86,
        title="运营与智能客服工作台", subtitle="策略编排 / 智能工单诊断\n实时告警与经营分析大屏",
        badge="D05/06", accent=reg.color_for("D06"), icon="pc",
    )
    n_ext = c.draw_topology_node(
        z0x + 14, ny0 + 208, z0w - 28, 86,
        title="合作伙伴与外部生态", subtitle="ISV 应用 / 企业客户系统\n标准化 OpenAPI 调用方",
        badge="生态", accent=reg.color_for("D08"), icon="cloud",
    )

    n_gw = c.draw_topology_node(
        z1x + 14, ny0 + 36, z1w - 28, 100,
        title="统一开放 API 网关", subtitle="APISIX / 零信任鉴权 / 限流熔断\n协议转换与灰度流量路由",
        badge="D08", accent=reg.color_for("D08"), icon="apisix",
    )
    n_mq = c.draw_topology_node(
        z1x + 14, ny0 + 174, z1w - 28, 100,
        title="弹性削峰事件总线", subtitle="Apache Kafka / 幂等调度\n异步补偿与死信重试队列",
        badge="D07-3", accent="#0D9488", icon="kafka", status="amber",
    )

    n_agent = c.draw_topology_node(
        z2x + 14, ny0, z2w - 28, 88,
        title="多模态智能体编排引擎", subtitle="LangChain / vLLM / 工具调用\nPrompt 管理与内容安全审校",
        badge="LLM", accent="#B45309", icon="langchain", status="amber",
    )
    n_rec = c.draw_topology_node(
        z2x + 14, ny0 + 104, z2w - 28, 88,
        title="实时召回与精排推荐引擎", subtitle="PyTorch / Flink 在线模型打分\n千人千面内容与商品推荐",
        badge="实时", accent="#059669", icon="pytorch", status="emerald",
    )
    n_risk = c.draw_topology_node(
        z2x + 14, ny0 + 208, z2w - 28, 88,
        title="实时反作弊与根因诊断", subtitle="异常行为识别 / 风险拦截\n全链路故障根因自动定位",
        badge="D03/05", accent=reg.color_for("D05"), icon="flink",
    )

    n_vec = c.draw_topology_node(
        z3x + 14, ny0, z3w - 28, 88,
        title="向量知识库 & 领域文档", subtitle="Milvus 多模态向量索引 / 规则库\n毫秒级语义检索与增量热更",
        badge="RAG", accent="#4F46E5", icon="milvus",
    )
    n_feat = c.draw_topology_node(
        z3x + 14, ny0 + 104, z3w - 28, 88,
        title="实时特征库 & 客户画像", subtitle="Redis 集群 / ClickHouse 实时数仓\n亿级行为特征与动态标签",
        badge="D03-2", accent="#2563EB", icon="redis",
    )
    n_fulfill = c.draw_topology_node(
        z3x + 14, ny0 + 208, z3w - 28, 88,
        title="核心交易与账务持久层", subtitle="PostgreSQL 分布式事务 / 清分\n强一致订单落库与自动对账",
        badge="D01/04", accent="#1E3A5F", icon="postgresql",
    )

    c.draw_connector(n_app["right"], n_gw["left"], color="#2563EB", arrow="arrBlue", style="bezier")
    c.draw_connector(n_bportal["right"], n_gw["left"], color="#2563EB", arrow="arrBlue", style="bezier")
    c.draw_connector(n_ext["right"], n_mq["left"], color="#0D9488", arrow="arrTeal", style="bezier", dashed=True)
    c.draw_connector(n_gw["right"], n_agent["left"], color="#D97706", arrow="arrAmber", style="bezier", label="gRPC")
    c.draw_connector(n_gw["right"], n_rec["left"], color="#059669", arrow="arrGreen", style="bezier")
    c.draw_connector(n_mq["right"], n_risk["left"], color="#4F46E5", arrow="arrIndigo", style="bezier", label="事件流")
    c.draw_connector(n_agent["right"], n_vec["left"], color="#4F46E5", arrow="arrIndigo", style="straight", label="RAG")
    c.draw_connector(n_rec["right"], n_feat["left"], color="#2563EB", arrow="arrBlue", style="straight", label="特征")
    c.draw_connector(n_risk["right"], n_fulfill["left"], color="#1E3A5F", arrow="arrNavy", style="straight", label="核验")

    c.set_y(topo_y + topo_h + 14.0)

    bot_y = c.cursor_y
    bot_h = 358.0
    (blx, blw), (brx, brw) = c.col_rects([1.02, 1.0], gap=14.0)

    c.draw_tier_stack_card(
        blx, bot_y, blw, bot_h,
        title="二、大模型与数据链路「四层安全护栏」设计",
        subtitle="确保智能助手、推荐与自动化诊断满足企业级安全合规与低幻觉要求",
        tiers=[
            {
                "title": "护栏 1 · 接入鉴权与敏感内容前置过滤",
                "badge": "入口层 · WAF + 内容审校",
                "desc": "全量 Prompt 与用户输入经过敏感词检测、注入防护及租户频控限流",
                "status": "neutral",
            },
            {
                "title": "护栏 2 · RAG 知识溯源与事实一致性约束",
                "badge": "编排层 · 可验证溯源",
                "desc": "价格、合同条款与核心业务数据强制实时检索权威库，杜绝模型幻觉编造",
                "status": "special",
            },
            {
                "title": "护栏 3 · 工具调用最小权限与高危二次确认",
                "badge": "执行层 · RBAC + 幂等锁",
                "desc": "涉及资金与状态变更的写操作均走白名单策略校验与幂等流水防重",
                "status": "upgrade",
            },
            {
                "title": "护栏 4 · 全链路可观测审计与一键熔断降级",
                "badge": "运维层 · D09 监控自愈",
                "desc": "推理延迟超阈自动回退至确定性规则引擎，全量调用脱敏留痕可追溯",
                "status": "baseline",
            },
        ],
    )

    c.draw_rule_list_card(
        brx, bot_y, brw, bot_h,
        title="三、核心非功能指标（SLA）与工程验收红线",
        subtitle="作为架构评审、上线压测与运维移交的强制验收标准",
        rules=[
            {
                "tag": "延迟 SLA",
                "title": "推荐接口 P99 ≤ 120ms · AI 首字 ≤ 800ms",
                "desc": "高频特征全量驻留分布式内存缓存；大模型输出启用流式 SSE 与语义缓存。",
                "color": "#2563EB",
            },
            {
                "tag": "吞吐能力",
                "title": "峰值流量支撑 20,000 QPS 弹性并发",
                "desc": "通过事件总线削峰与分库分片水平扩展，保障高并发下零超卖、零丢单。",
                "color": "#0D9488",
            },
            {
                "tag": "高可用",
                "title": "跨可用区多活容灾 · 全年可用性 ≥ 99.99%",
                "desc": "核心交易与网关支持秒级故障摘除与自动切换，业务恢复 RTO < 3 分钟。",
                "color": "#4F46E5",
            },
            {
                "tag": "数据合规",
                "title": "隐私脱敏加密 · 业务数据不出安全域",
                "desc": "敏感字段全链路加密与日志掩码，严格满足企业数据安全与合规审计要求。",
                "color": "#B45309",
            },
        ],
    )

    c.set_y(bot_y + bot_h + 6.0)
    c.draw_footnote(
        left_text="注：本拓扑图遵循 Infographic Studio 统一视觉规范，可直接用于架构评审、方案汇报与技术白皮书。",
        right_text="Showcase Example · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "04_ai_pipeline_topology.svg")


def gen_05_sequence_diagram(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="分布式订单支付与异步履约交互时序图",
        subtitle="完整呈现幂等防重校验、库存预扣、支付网关同步/异步回调及异常补偿机制｜端到端关键链路 SLA 标注",
        badges=[
            {"text": "5 大核心参与者", "color": "#3B82F6"},
            {"text": "幂等防重 + 异步补偿", "color": "#0EA5E9"},
            {"text": "端到端 P99 < 350ms", "color": "#10B981"},
        ],
    )

    c.draw_sequence_diagram(
        title="一、高并发下单支付核心交互时序（含 ALT 支付成败分支与自校验环）",
        subtitle="实线表示同步 RPC/HTTP 调用，虚线表示响应返回，琥珀色「异步」标签表示事件总线解耦消息",
        right_text="协议：HTTPS / gRPC / Kafka",
        participants=[
            {"id": "client", "title": "多端客户端", "sub": "Web / App", "color": reg.color_for("D01"), "icon": "users"},
            {"id": "gw", "title": "开放 API 网关", "sub": "鉴权 / 限流", "color": reg.color_for("D08"), "icon": "shield"},
            {"id": "order", "title": "核心订单服务", "sub": "状态机 / 幂等", "color": reg.color_for("D02"), "icon": "server"},
            {"id": "pay", "title": "支付清分网关", "sub": "扣款 / 对账", "color": "#0F766E", "icon": "database"},
            {"id": "mq", "title": "异步履约总线", "sub": "Kafka / 通知", "color": "#4F46E5", "icon": "cloud"},
        ],
        steps=[
            {"from": "client", "to": "gw", "label": "POST /v1/orders（含幂等键）", "kind": "sync", "status": "baseline", "note": "网关鉴权 < 15ms"},
            {"from": "gw", "to": "order", "label": "校验令牌并转发创建订单", "kind": "sync", "status": "baseline", "note": "gRPC 透传链路 ID"},
            {"from": "order", "to": "order", "label": "分布式幂等锁校验 & 预锁库存", "kind": "sync", "status": "special", "note": "Redis Lua < 10ms"},
            {"from": "order", "to": "pay", "label": "发起统一预支付扣款请求", "kind": "sync", "status": "baseline", "note": "超时阈值 2,000ms"},
            {"from": "pay", "to": "order", "label": "扣款成功回执（流水号）", "kind": "return", "status": "upgrade", "note": "强一致落库已支付"},
            {"from": "order", "to": "mq", "label": "投递 OrderPaid 履约事件", "kind": "async", "status": "special", "note": "至少一次投递保证"},
            {"from": "pay", "to": "order", "label": "余额不足 / 通道超时异常", "kind": "return", "status": "new", "note": "触发自动释放库存"},
            {"from": "order", "to": "client", "label": "返回订单最终状态与凭证", "kind": "return", "status": "neutral", "note": "端到端闭环完成"},
        ],
        groups=[
            {
                "kind": "alt",
                "label": "支付扣款成功路径（主流程）",
                "from_step": 5,
                "to_step": 7,
                "from_actor": "order",
                "to_actor": "mq",
                "status": "upgrade",
                "divider_before": 7,
                "else_label": "扣款失败或超时降级路径",
            },
        ],
        activations=[
            {"actor": "gw", "from_step": 1, "to_step": 2},
            {"actor": "order", "from_step": 2, "to_step": 8},
            {"actor": "pay", "from_step": 4, "to_step": 7},
        ],
        row_h=52.0,
    )

    c.draw_dark_footer(
        title="关键一致性与异常处理约束",
        body="所有写接口强制校验客户端 Idempotency-Key；支付超时场景通过定时对账任务主动反查支付通道状态，杜绝资金与订单状态不一致。",
        legend=[("baseline", "同步调用"), ("special", "异步事件/锁"), ("upgrade", "成功分支"), ("new", "异常降级")],
        legend_label="消息语义图例：",
    )
    return c.save(OUT_DIR / "05_sequence_diagram.svg")


def gen_06_decision_flowchart(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="智能风控审核与自动化发布决策流程图",
        subtitle="标准条件分支流程图｜覆盖准入校验、双层自动化判断门禁、异常人工复核与退回整改闭环",
        badges=[
            {"text": "2 层判断门禁", "color": "#F59E0B"},
            {"text": "自动拦截 + 人工兜底", "color": "#3B82F6"},
            {"text": "全链路留痕审计", "color": "#10B981"},
        ],
    )

    c.draw_flowchart(
        title="一、变更发布准入与多级风险判定标准流程（支持驳回重提环路）",
        subtitle="菱形节点代表量化自动判断门禁；绿色路径为正常放行，琥珀色为人工复核，红色为高危拦截退回",
        right_text="平均自动放行率：91.4%",
        cols=6,
        rows=3,
        cell_h=126.0,
        node_h=72.0,
        nodes=[
            {"id": "start", "col": 0, "row": 0, "kind": "start", "title": "提交发布申请"},
            {"id": "scan", "col": 1, "row": 0, "kind": "subprocess", "title": "质量与安全扫描", "sub": "单测 / SAST / 签名", "color": reg.color_for("D02")},
            {"id": "d_qual", "col": 2, "row": 0, "kind": "decision", "title": "质量门禁通过?", "sub": "零高危 & ≥80%"},
            {"id": "d_risk", "col": 3, "row": 0, "kind": "decision", "title": "风险等级评估", "sub": "变更影响面判定"},
            {"id": "canary", "col": 4, "row": 0, "kind": "process", "title": "自动灰度放量", "sub": "1%→10%→50%→全量", "status": "upgrade", "icon": "rocket"},
            {"id": "done", "col": 5, "row": 0, "kind": "end", "title": "发布完成归档", "status": "upgrade"},
            {"id": "fix", "col": 2, "row": 1, "kind": "process", "title": "自动阻断退回整改", "sub": "推送漏洞与修复建议", "status": "new", "icon": "alert"},
            {"id": "review", "col": 3, "row": 1, "kind": "process", "title": "安全委员会复核", "sub": "核查预案与压测报告", "status": "special", "icon": "shield"},
            {"id": "d_appr", "col": 3, "row": 2, "kind": "decision", "title": "复核批准放行?", "sub": "双人会签确认"},
            {"id": "reject", "col": 1, "row": 2, "kind": "end", "title": "驳回并关闭工单", "status": "new"},
        ],
        edges=[
            {"from": "start", "to": "scan", "status": "baseline"},
            {"from": "scan", "to": "d_qual", "status": "baseline"},
            {"from": "d_qual", "to": "d_risk", "label": "通过", "status": "upgrade"},
            {"from": "d_qual", "to": "fix", "label": "不通过", "status": "new"},
            {"from": "fix", "to": "scan", "label": "修复重提", "status": "special", "from_port": "left", "to_port": "bottom", "dashed": True},
            {"from": "d_risk", "to": "canary", "label": "低风险", "status": "upgrade"},
            {"from": "d_risk", "to": "review", "label": "中高风险", "status": "special"},
            {"from": "review", "to": "d_appr", "status": "special"},
            {"from": "d_appr", "to": "canary", "label": "批准放行", "status": "upgrade", "from_port": "right", "to_port": "bottom"},
            {"from": "d_appr", "to": "reject", "label": "驳回", "status": "new"},
            {"from": "canary", "to": "done", "label": "达标", "status": "upgrade"},
        ],
    )

    c.draw_kpi_strip([
        {"label": "自动放行占比", "value": "91.4%", "sub": "低风险变更免人工审批直通灰度", "status": "upgrade"},
        {"label": "高危拦截率", "value": "100%", "sub": "严重安全漏洞零流入生产环境", "status": "new"},
        {"label": "平均审批耗时", "value": "12 分钟", "sub": "中高风险变更线上会签 SLA", "status": "special"},
        {"label": "全链路审计留痕", "value": "180 天", "sub": "审批记录与制品指纹不可篡改", "status": "baseline"},
    ])
    c.draw_footnote(
        left_text="注：本图使用 Infographic Studio 原生 `draw_flowchart` 条件分支引擎生成，支持自动端口路由与语义化分支胶囊。",
        right_text="Flowchart Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "06_decision_flowchart.svg")


def gen_07_cross_swimlane_bpmn(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="跨部门客户工单协同与智能仲裁泳道图（BPMN）",
        subtitle="4 大角色横向泳道 × 5 个处理阶段｜完整展示跨角色纵向交接、智能判断分流与升级兜底闭环",
        badges=[
            {"text": "4 大协同角色", "color": "#3B82F6"},
            {"text": "5 阶段标准闭环", "color": "#0EA5E9"},
            {"text": "跨泳道 BPMN 规范", "color": "#10B981"},
        ],
    )

    c.draw_cross_swimlane(
        title="一、复杂客诉与异常订单跨角色协同处理泳道图",
        subtitle="垂直箭头代表跨角色责任交接，黄色菱形为智能策略引擎自动判定节点",
        right_text="首次解决率（FCR）：88.5%",
        phases=["1. 发起与受理", "2. 根因自动诊断", "3. 策略判定分流", "4. 执行赔付/修复", "5. 回访与闭环"],
        lanes=[
            {"id": "cust", "tag": "角色 1", "title": ["终端客户"], "theme": "blue"},
            {"id": "ai", "tag": "角色 2", "title": ["AI 智能诊断", "与策略引擎"], "theme": "teal"},
            {"id": "ops", "tag": "角色 3", "title": ["运营与专家", "坐席团队"], "theme": "amber"},
            {"id": "fin", "tag": "角色 4", "title": ["核心交易", "与账务系统"], "theme": "indigo"},
        ],
        nodes=[
            {"id": "s1", "lane": "cust", "col": 0, "kind": "start", "title": "提交异常申诉"},
            {"id": "diag", "lane": "ai", "col": 1, "kind": "process", "title": "全链路自动诊断", "sub": "拉取订单/支付/履约日志", "icon": "cpu", "color": "#0D9488"},
            {"id": "dec", "lane": "ai", "col": 2, "kind": "decision", "title": "命中自动规则?", "sub": "小额且根因明确"},
            {"id": "manual", "lane": "ops", "col": 2, "kind": "process", "title": "专家坐席人工研判", "sub": "复核证据链与风控黑名单", "status": "special", "icon": "users"},
            {"id": "exec", "lane": "fin", "col": 3, "kind": "process", "title": "自动执行补发或退款", "sub": "幂等流水落库 + 账务清分", "status": "upgrade", "icon": "database"},
            {"id": "notify", "lane": "ai", "col": 4, "kind": "process", "title": "多渠道推送处理结果", "sub": "站内信 / 短信 / 满意度调研", "color": "#0D9488"},
            {"id": "end", "lane": "cust", "col": 4, "kind": "end", "title": "确认满意并结单", "status": "upgrade"},
        ],
        edges=[
            {"from": "s1", "to": "diag", "label": "工单入队", "status": "baseline", "from_port": "bottom", "to_port": "left"},
            {"from": "diag", "to": "dec", "status": "teal"},
            {"from": "dec", "to": "exec", "label": "自动放行", "status": "upgrade", "from_port": "right", "to_port": "top"},
            {"from": "dec", "to": "manual", "label": "转人工复核", "status": "special"},
            {"from": "manual", "to": "exec", "label": "审批通过", "status": "upgrade", "from_port": "right", "to_port": "left"},
            {"from": "exec", "to": "notify", "label": "回执同步", "status": "baseline", "from_port": "right", "to_port": "bottom"},
            {"from": "notify", "to": "end", "status": "upgrade"},
        ],
        lane_h=126.0,
    )

    c.draw_dark_footer(
        title="跨角色 SLA 约定与升级机制",
        body="AI 诊断耗时 < 3 秒；自动规则命中单 1 分钟内完成退款/补发；转人工工单 15 分钟内响应，超 30 分钟自动升级至值班经理。",
        legend=[("baseline", "标准流转"), ("upgrade", "自动直通"), ("special", "人工复核"), ("teal", "AI 诊断")],
        legend_label="协同路径图例：",
    )
    return c.save(OUT_DIR / "07_cross_swimlane_bpmn.svg")


def gen_08_wbs_capability_tree(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台产品能力全景拆解树与项目 WBS 架构图",
        subtitle="支持横向能力脑图（LR）与纵向组织/WBS 树（TB）｜纯净结构模式，按战略支柱清晰分层",
        badges=[
            {"text": "4 大战略支柱", "color": "#3B82F6"},
            {"text": "18 项核心能力", "color": "#0EA5E9"},
            {"text": "LR / TB 双布局", "color": "#10B981"},
        ],
    )

    c.draw_tree_diagram(
        title="一、平台核心能力横向拆解脑图（L0 平台 → L1 战略支柱 → L2 核心交付项）",
        subtitle="平滑贝塞尔色带按战略支柱统一配色；叶节点默认保持纯净结构风格，按需支持自定义角标",
        right_text="共 4 大战略支柱 · 18 项能力叶节点",
        orientation="LR",
        root={
            "title": "企业级平台能力体系",
            "sub": "产品与技术能力分解 WBS",
            "children": [
                {
                    "title": "核心交易与商业化",
                    "code": "P1",
                    "sub": "交易闭环与多币种清分",
                    "color": reg.color_for("D01"),
                    "children": [
                        {"title": "多端统一门户与国际化"},
                        {"title": "订阅制弹性计费引擎"},
                        {"title": "组合定价与促销规则台"},
                        {"title": "订单状态机与分布式事务"},
                    ],
                },
                {
                    "title": "增长引擎与数据智能",
                    "code": "P2",
                    "sub": "千人千面与自动化促活",
                    "color": reg.color_for("D03"),
                    "children": [
                        {"title": "可视化低代码活动搭建"},
                        {"title": "全景客户画像与实时标签"},
                        {"title": "多路召回与精排推荐引擎"},
                        {"title": "模型侧实时反作弊监控"},
                        {"title": "全渠道投放归因分析看板"},
                    ],
                },
                {
                    "title": "AI 编排与开放生态",
                    "code": "P3",
                    "sub": "智能体底座与 OpenAPI",
                    "color": "#4F46E5",
                    "children": [
                        {"title": "多模态智能导览助手"},
                        {"title": "大模型路由与 RAG 知识库"},
                        {"title": "开放网关与 Webhook 平台"},
                        {"title": "多租户伙伴自动对账评分"},
                        {"title": "标准认证与 SSO 公共组件"},
                    ],
                },
                {
                    "title": "高可用与零信任安全",
                    "code": "P4",
                    "sub": "99.99% SLA 与合规治理",
                    "color": reg.color_for("D09"),
                    "children": [
                        {"title": "跨可用区双活容灾演练"},
                        {"title": "全链路自动巡检与自愈"},
                        {"title": "细粒度 RBAC 与数据脱敏"},
                        {"title": "统一可观测链路追踪"},
                    ],
                },
            ],
        },
    )

    c.draw_footnote(
        left_text="注：本图使用 Infographic Studio 原生 `draw_tree_diagram(orientation='LR')` 纯净模式生成；切换 `orientation='TB'` 可直接输出纵向组织架构图。",
        right_text="Tree & Mindmap Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "08_wbs_capability_tree.svg")


def gen_09_module_catalog_matrix(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1680, registry=reg)
    c.draw_header(
        title="企业级云原生平台 · 系统模块与能力全景目录（共 68 项模块）",
        subtitle="覆盖 D01–D09 九大业务域及 24 个一级子模块｜纯净结构化目录视图，支持按业务域快速归口与检索",
        badges=[
            {"text": "9 大业务域", "color": "#3B82F6"},
            {"text": "24 个一级模块", "color": "#0EA5E9"},
            {"text": "68 项核心能力", "color": "#10B981"},
        ],
    )

    rows_spec = [
        (
            [1.68, 1.0, 1.0],
            [
                ("D01", "核心交易与订单域", "C端 + 交易中台", [
                    {"title": "D01-1 多端应用触点", "items": [
                        {"label": "PC Web 门户", "icon": "pc"},
                        {"label": "iOS / Android App", "icon": "mobile"},
                        {"label": "微信小程序", "logo": "miniprogram"},
                        {"label": "嵌入式 SDK", "icon": "sdk"},
                        {"label": "多语言国际站", "icon": "globe"},
                    ]},
                    {"title": "D01-2 核心交易服务", "items": ["购物车中心", "订单状态机", "订阅计费引擎", "组合定价中心", "多币种结算", "逆向售后单"]},
                    {"title": "D01-3 核心主数据域", "items": ["账户与会员域", "商品与 SKU 域", "库存调度域", "履约通道域"]},
                ]),
                ("D02", "增长与营销引擎域", "C端 + 运营中台", [
                    {"title": "D02-1 活动编排与工具", "items": ["场景化促活组件", "自动化营销流", "优惠券与积分", "投放归因看板"]},
                    {"title": "D02-2 低代码页面搭建", "items": ["可视化搭建引擎", "行业模板中心", "动态专题组件"]},
                ]),
                ("D03", "数据智能与推荐域", "数据智能中台", [
                    {"title": "D03-1 智能推荐引擎", "items": ["多路召回引擎", "在线精排模型", "冷启动策略"]},
                    {"title": "D03-2 画像与风控模型", "items": ["全景客户画像", "实时标签中心", "商品知识图谱", "模型智能反作弊"]},
                ]),
            ],
        ),
        (
            [1.08, 0.96, 1.0],
            [
                ("D04", "合作伙伴与供应域", "B端生态服务", [
                    {"title": "D04-1 伙伴接入与门户", "items": ["多租户控制台", "开放入驻审批", "商品模型标准化", "库存实时同步"]},
                    {"title": "D04-2 结算与信用考核", "items": ["联合投放管理", "自动对账清分", "经营分析报表", "履约信用评分"]},
                ]),
                ("D05", "智能客服与诊断域", "B端服务闭环", [
                    {"title": "D05-1 全渠道工单中心", "items": ["智能路由分派", "知识库辅助应答", "SLA 超时升级"]},
                    {"title": "D05-2 智能排障与仲裁", "items": ["全链路自动诊断", "自动赔付策略", "动态仲裁规则库"]},
                ]),
                ("D06", "经营分析与配置域", "统一运营治理", [
                    {"title": "D06-1 门户与决策大屏", "items": ["统一运营工作台", "实时经营大屏"]},
                    {"title": "D06-2 配置与风控治理", "items": ["业务规则配置台", "审批与操作留痕", "多维自助报表", "业务风控策略台"]},
                ]),
            ],
        ),
        (
            [1.05, 1.0, 1.0],
            [
                ("D07", "云原生与 AI 底座域", "技术公共底座", [
                    {"title": "D07-1 标准化公共组件", "items": ["UI 设计组件", "埋点采集 SDK", "统一认证 SSO", "客群圈选引擎", "消息通知中心", "原子风控组件"]},
                    {"title": "D07-2 AI 与高并发通路", "items": ["多模态智能助手", "大模型路由编排", "异步削峰调度", "分布式幂等补偿"]},
                ]),
                ("D08", "开放网关与集成域", "内外网互联总线", [
                    {"title": "D08-1 网关基础治理", "items": ["统一鉴权", "服务编排", "协议转换", "限流熔断", "灰度发布", "在线调试"]},
                    {"title": "D08-2 能力开放封装", "items": ["对内原子服务目录", "对外 OpenAPI 门户", "Webhook 事件订阅"]},
                ]),
                ("D09", "统一运维与安全域", "纵向稳定保障", [
                    {"title": "D09-1 可观测与高可用", "items": ["链路追踪 APM", "态势拓扑大屏", "自动巡检拨测", "多活容灾切换", "故障自动愈合"]},
                    {"title": "D09-2 零信任信息安全", "items": ["全周期身份治理", "细粒度 RBAC", "数据加密脱敏", "合规审计留痕"]},
                ]),
            ],
        ),
    ]

    for ratios, row_cards in rows_spec:
        spans = c.col_rects(ratios, gap=12.0)
        row_h = max(
            c.measure_domain_card_height(cw, groups, has_footer=True, show_badge=False)
            for (_, cw), (_, _, _, groups) in zip(spans, row_cards)
        )
        row_h = max(row_h, 240.0)
        ry = c.cursor_y
        for (cx, cw), (code, title, meta, groups) in zip(spans, row_cards):
            c.draw_domain_card(
                cx, ry, cw, row_h,
                code=code, title=title, groups=groups,
                accent=reg.color_for(code), footer_meta=meta, show_badge=False,
            )
        c.set_y(ry + row_h + 12.0)

    c.draw_footnote(
        left_text="注：本目录采用纯净结构化视图（1680px 加权三栏网格 + 自适应同行等高）；若需标注优先级或进度状态，可按需开启语义色与角标。",
        right_text="Module Matrix Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "09_module_catalog_matrix.svg")


def gen_10_executive_panorama(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台年度重点能力规划全景图（37 项重点需求分梯队总览）",
        subtitle="统筹全平台 68 项能力基座与 37 项年度重点需求｜按 P0 必保 / P1 重点演进 / P2 技术攻坚三梯队呈现及业务域分布统计",
        badges=[
            {"text": "总能力 68 项", "color": "#3B82F6"},
            {"text": "年度重点 37 项", "color": "#0EA5E9"},
            {"text": "9 大业务域全覆盖", "color": "#10B981"},
        ],
    )

    c.draw_kpi_strip([
        {"label": "平台总能力模块", "value": "68", "sub": "覆盖 9 大业务域 / 24 个一级模块", "status": "default"},
        {"label": "P0 核心必保", "value": "15", "sub": "占比 22.1% · 商业化与关键增长", "status": "rose"},
        {"label": "P1 重点演进", "value": "12", "sub": "占比 17.6% · 核心引擎性能迭代", "status": "emerald"},
        {"label": "P2 技术攻坚", "value": "10", "sub": "占比 14.7% · AI 底座与多活容灾", "status": "amber"},
        {"label": "稳定复用基座", "value": "31", "sub": "占比 45.6% · 既有高稳公共能力", "status": "slate"},
    ])

    col_spans = c.col_rects([1, 1, 1], gap=14.0)
    col_specs = [
        (
            "P0 核心必保清单 · 15 项",
            "优先保障研发与测试资源｜直接驱动营收转化与生态拓展",
            "rose",
            [
                {"title": "D01 核心交易与订单（3 项）", "items": ["订阅计费引擎", "组合定价中心", "逆向售后自动化"]},
                {"title": "D02 增长与营销（2 项）", "items": ["投放归因看板", "行业模板中心"]},
                {"title": "D03 数据智能（2 项）", "items": ["全景客户画像", "异常流量监控"]},
                {"title": "D04 合作生态（3 项）", "items": ["联合投放管理", "自动对账清分", "履约信用评分"]},
                {"title": "D05 智能客服（2 项）", "items": ["自动赔付策略", "动态仲裁规则库"]},
                {"title": "D08 开放网关（3 项）", "items": ["原子服务目录", "对外 OpenAPI", "Webhook 订阅"]},
            ],
        ),
        (
            "P1 重点演进清单 · 12 项",
            "聚焦核心中台升级与组件复用｜持续降低交付边际成本",
            "emerald",
            [
                {"title": "D01 核心交易（2 项）", "items": ["多语言国际站", "多币种结算"]},
                {"title": "D02 增长与营销（3 项）", "items": ["场景化促活组件", "自动化营销流", "可视化搭建引擎"]},
                {"title": "D03 数据智能（3 项）", "items": ["多路召回引擎", "商品知识图谱", "模型智能反作弊"]},
                {"title": "D04 合作生态（2 项）", "items": ["多租户控制台", "商品模型标准化"]},
                {"title": "D05 智能客服（2 项）", "items": ["智能路由分派", "全链路自动诊断"]},
            ],
        ),
        (
            "P2 技术攻坚清单 · 10 项",
            "夯实 AI 智能化底座、高并发弹性与 99.99% 多活高可用",
            "amber",
            [
                {"title": "D06 运营治理攻坚（3 项）", "items": ["业务规则配置台", "多维自助报表", "业务风控策略台"]},
                {"title": "D07 AI 与弹性通路（4 项）", "items": ["多模态智能助手", "大模型路由编排", "异步削峰调度", "分布式幂等补偿"]},
                {"title": "D09 高可用运维攻坚（3 项）", "items": ["自动巡检拨测", "多活容灾切换", "故障自动愈合"]},
            ],
        ),
    ]

    col_h = max(
        c.measure_gradient_column_height(cw, secs)
        for (_, cw), (_, _, _, secs) in zip(col_spans, col_specs)
    )
    col_y = c.cursor_y
    for (cx, cw), (ctitle, csub, cstatus, secs) in zip(col_spans, col_specs):
        c.draw_gradient_column_card(cx, col_y, cw, col_h, ctitle, csub, cstatus, secs)
    c.set_y(col_y + col_h + 14.0)

    c.draw_stacked_bar_chart(
        c.pad_x, c.cursor_y, c.content_w, 290.0,
        title="各业务域能力构成分布（D01–D09｜稳定基座 / P2 技术攻坚 / P1 重点演进 / P0 核心必保）",
        series=[
            {"key": "base", "label": "稳定复用基座", "status": "default"},
            {"key": "p2", "label": "P2 技术攻坚", "status": "amber"},
            {"key": "p1", "label": "P1 重点演进", "status": "emerald"},
            {"key": "p0", "label": "P0 核心必保", "status": "rose"},
        ],
        categories=[
            {"code": "D01", "name": "核心交易", "sub": "P0:3 · P1:2 · 基10", "values": {"base": 10, "p1": 2, "p0": 3}},
            {"code": "D02", "name": "增长营销", "sub": "P0:2 · P1:3 · 基2", "values": {"base": 2, "p1": 3, "p0": 2}},
            {"code": "D03", "name": "数据智能", "sub": "P0:2 · P1:3 · 基2", "values": {"base": 2, "p1": 3, "p0": 2}},
            {"code": "D04", "name": "合作生态", "sub": "P0:3 · P1:2 · 基3", "values": {"base": 3, "p1": 2, "p0": 3}},
            {"code": "D05", "name": "智能客服", "sub": "P0:2 · P1:2 · 基2", "values": {"base": 2, "p1": 2, "p0": 2}},
            {"code": "D06", "name": "运营配置", "sub": "P2:3 · 基3", "values": {"base": 3, "p2": 3}},
            {"code": "D07", "name": "云原生AI", "sub": "P2:4 · 基6", "values": {"base": 6, "p2": 4}},
            {"code": "D08", "name": "开放网关", "sub": "P0:3 · 基6", "values": {"base": 6, "p0": 3}},
            {"code": "D09", "name": "运维安全", "sub": "P2:3 · 基6", "values": {"base": 6, "p2": 3}},
        ],
        unit_suffix="项",
    )
    c.draw_footnote(
        left_text="注：本全景图演示 `kpi-panorama` 原型（KPI 指标带 + 三列渐变头清单 + 堆叠柱状图），所有维度标签均由业务数据驱动。",
        right_text="Executive Panorama Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "10_executive_panorama.svg")


def gen_11_swimlane_governance(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台核心业务协同链路与治理边界全景图",
        subtitle="端到端三大价值流闭环（智能触达 → 交易履约 → 诊断复盘）｜四层纵深安全分工与五项领域边界裁决速查",
        badges=[
            {"text": "3 大价值流闭环", "color": "#3B82F6"},
            {"text": "4 层纵深风控", "color": "#0EA5E9"},
            {"text": "5 项边界裁决", "color": "#10B981"},
        ],
    )

    c.draw_swimlane_section(
        title="一、端到端核心业务协同流向（跨 9 大业务域联动全景）",
        subtitle="纵向覆盖前中后台 · 横向打通「触达 → 转化 → 履约 → 售后与复盘」全链路",
        lanes=[
            {
                "tag": "链路 1",
                "title": ["流量触达与", "智能推荐"],
                "theme": "blue",
                "steps": [
                    {"head": "D06 经营配置", "title": "策略与投放规则", "desc": "配置下发与审批生效"},
                    {"head": "D03 数据智能", "title": "客户画像 · 商品图谱", "desc": "千人千面召回与精排"},
                    {"head": "D02 营销引擎", "title": "自动化流 · 低代码页", "desc": "促活组件与动态专题"},
                    {"head": "D07 AI 助手", "title": "多模态智能导览", "desc": "语义问答促进转化"},
                    {"head": "D01 多端触点", "title": "Web / App / 小程序", "desc": "全渠道流量承接曝光"},
                ],
            },
            {
                "tag": "链路 2",
                "title": ["交易下单与", "弹性履约"],
                "theme": "teal",
                "steps": [
                    {"head": "D01 核心交易", "title": "账户 / 订单 / 混合支付", "desc": "资格校验与强一致落库"},
                    {"head": "D07 弹性通路", "title": "异步削峰 · 幂等补偿", "desc": "大促流量平滑调度"},
                    {"head": "D08 开放网关", "title": "原子服务 · OpenAPI", "desc": "零信任鉴权协议转换"},
                    {"head": "D04 合作生态", "title": "多租户接入 · 库存同步", "desc": "履约核销与回执同步"},
                    {"head": "D04 清分评分", "title": "自动对账 · 信用评估", "desc": "T+1 结算与履约考核"},
                ],
            },
            {
                "tag": "链路 3",
                "title": ["智能诊断与", "稳态闭环"],
                "theme": "indigo",
                "steps": [
                    {"head": "D01 售后受理", "title": "异常申诉 · 退换单", "desc": "多端售后状态实时同步"},
                    {"head": "D05 智能工单", "title": "智能路由 · 全链路诊断", "desc": "一键定位支付/履约故障"},
                    {"head": "D05 策略仲裁", "title": "自动赔付 · 动态规则库", "desc": "策略引擎自动判定额度"},
                    {"head": "D06 经营复盘", "title": "指标分析 · 风险策略台", "desc": "异常复盘与黑名单拦截"},
                    {"head": "D09 运维保障", "title": "APM 追踪 · 多活自愈", "desc": "全链路 SLA 99.99% 护航"},
                ],
            },
        ],
    )

    bot_y = c.cursor_y
    bot_h = 384.0
    (blx, blw), (brx, brw) = c.col_rects([1.02, 1.0], gap=14.0)

    c.draw_tier_stack_card(
        blx, bot_y, blw, bot_h,
        title="二、业务风控「四层纵深协同」分工图",
        subtitle="按「底层原子 → 模型识别 → 业务策略 → 平台安全」清晰分层，杜绝职责重叠",
        tiers=[
            {"title": "第 1 层 · 网络与平台安全防线", "badge": "D09 统一运维与安全", "desc": "网络入口 WAF / DDoS 防护、异常 IP 清洗、零信任认证与合规审计留痕", "status": "slate"},
            {"title": "第 2 层 · 运营策略与人工处置", "badge": "D06 业务风控策略台", "desc": "动态风控规则配置、黑白名单管理、高风险交易拦截与专家人工复核", "status": "amber"},
            {"title": "第 3 层 · 画像模型与智能识别", "badge": "D03 模型智能反作弊", "desc": "基于实时行为特征识别异常刷单与恶意套利，联动异常流量监控告警", "status": "emerald"},
            {"title": "第 4 层 · 底层原子风控组件", "badge": "D07 标准化公共组件", "desc": "设备指纹、人机校验、频控限流、接口防重放等可复用 SDK 全端接入", "status": "default"},
        ],
    )

    c.draw_rule_list_card(
        brx, bot_y, brw, bot_h,
        title="三、领域边界裁决与需求归口速查",
        subtitle="统一架构评审口径，明确需求归属与跨团队协作接口边界",
        rules=[
            {"tag": "D01 ↔ D03", "title": "主数据档案 vs 画像标签", "desc": "账户与商品主数据归 D01 强一致管理；离线/实时画像与标签体系统一归 D03。", "color": reg.color_for("D01")},
            {"tag": "D01 ↔ D02", "title": "基础定价 vs 营销活动", "desc": "商品基础价与订单结算归 D01；营销活动编排、优惠券及低代码页面统一归 D02。", "color": reg.color_for("D02")},
            {"tag": "D04 ↔ D08", "title": "伙伴业务 vs 开放协议", "desc": "伙伴入驻与清分账务归 D04；对外 API 鉴权、限流与 Webhook 路由统一归 D08。", "color": reg.color_for("D04")},
            {"tag": "D05 ↔ D06", "title": "个案仲裁 vs 全局策略", "desc": "单笔客诉诊断与赔付执行归 D05；全平台经营指标分析与全局风控规则归 D06。", "color": reg.color_for("D05")},
            {"tag": "D07 ↔ D09", "title": "应用底座 vs 运行保障", "desc": "公共 SDK、AI 编排与削峰通路归 D07；全栈监控、多活容灾与信息安全归 D09。", "color": reg.color_for("D09")},
        ],
    )
    c.set_y(bot_y + bot_h + 6.0)
    c.draw_footnote(
        left_text="注：本图演示 `swimlane-governance` 原型（端到端横向业务泳道 + 四层纵深分工栈 + 边界裁决速查）。",
        right_text="Swimlane & Governance Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "11_swimlane_governance.svg")


def gen_12_org_wbs_tree_tb(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级平台研发组织架构与敏捷特性团队拓扑图",
        subtitle="纵向组织树（orientation='TB'）｜按业务域边界实施康威定律对齐，明确端到端交付权责",
        badges=[
            {"text": "4 大研发集群", "color": "#3B82F6"},
            {"text": "8 个敏捷特性团队", "color": "#0EA5E9"},
            {"text": "纵向正交树 TB", "color": "#10B981"},
        ],
    )

    c.draw_tree_diagram(
        title="一、平台技术中心三级组织架构树（技术委员会 → 领域研发集群 → 敏捷特性团队）",
        subtitle="自动计算叶节点跨度与正交折线分支，各集群与平台架构域色标保持完全一致",
        right_text="总编制：120 人 · 8 支全栈特性小队",
        orientation="TB",
        root={
            "title": "平台技术研发中心（CTO）",
            "sub": "统筹架构治理 · 质量红线 · 交付效能",
            "children": [
                {
                    "title": "核心交易研发集群",
                    "code": "C1",
                    "sub": "负责 D01 / D04 域",
                    "color": reg.color_for("D01"),
                    "children": [
                        {"title": "多端体验与门户组", "sub": "Web / App / 小程序"},
                        {"title": "订单与结算引擎组", "sub": "交易状态机 / 清分"},
                    ],
                },
                {
                    "title": "增长与数据智能集群",
                    "code": "C2",
                    "sub": "负责 D02 / D03 域",
                    "color": reg.color_for("D03"),
                    "children": [
                        {"title": "营销搭建与触达组", "sub": "活动编排 / 低代码"},
                        {"title": "推荐算法与画像组", "sub": "召回精排 / 反作弊"},
                    ],
                },
                {
                    "title": "AI 底座与开放平台集群",
                    "code": "C3",
                    "sub": "负责 D07 / D08 域",
                    "color": "#4F46E5",
                    "children": [
                        {"title": "AI 智能体与 RAG 组", "sub": "模型路由 / 知识库"},
                        {"title": "开放网关与中台组", "sub": "API 网关 / 削峰通路"},
                    ],
                },
                {
                    "title": "运维安全与效能集群",
                    "code": "C4",
                    "sub": "负责 D05 / D06 / D09",
                    "color": reg.color_for("D09"),
                    "children": [
                        {"title": "SRE 与多活容灾组", "sub": "可观测 / 拨测自愈"},
                        {"title": "安全合规与客服组", "sub": "零信任 / 智能诊断"},
                    ],
                },
            ],
        },
    )

    c.draw_kpi_strip([
        {"label": "总研发规模", "value": "120 人", "sub": "架构师 12 · 研发 78 · 测试/SRE 30", "status": "default"},
        {"label": "特性团队自闭环率", "value": "92%", "sub": "常规需求在单一集群内独立交付", "status": "emerald"},
        {"label": "双周迭代准时率", "value": "96.5%", "sub": "统一 CI/CD 门禁与契约测试护航", "status": "teal"},
        {"label": "值班响应 SLA", "value": "< 5 分钟", "sub": "7×24 SRE 分级响应与故障演练机制", "status": "violet"},
    ])
    c.draw_footnote(
        left_text="注：本图演示 `draw_tree_diagram(orientation='TB')` 纵向组织架构/WBS 分解树，底部可自由混排 KPI 指标卡。",
        right_text="Org Chart TB Showcase · Infographic Studio v1.0",
    )
    return c.save(OUT_DIR / "12_org_wbs_tree_tb.svg")


def gen_13_comparison_hybrid_onepager(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="云原生架构演进方案多维对比与决策一页纸（Hybrid One-Pager）",
        subtitle="综合评估 3 套技术选型方案（单体集群扩容 vs 微服务网格 vs 混合云原生 Serverless）｜含加权评分、3 年 TCO 构成与最终 ARB 裁决",
        badges=[
            {"text": "3 套候选方案", "color": "#3B82F6"},
            {"text": "6 维量化评估", "color": "#0EA5E9"},
            {"text": "推荐：方案 B（92 分）", "color": "#10B981"},
        ],
    )

    c.draw_kpi_strip([
        {"label": "推荐落地选型", "value": "方案 B", "sub": "微服务网格 + 核心弹性池（92 分）", "status": "emerald", "delta": "ARB 全票通过", "delta_status": "emerald"},
        {"label": "预计 3 年 TCO 降幅", "value": "-28%", "sub": "较单体过度冗余部署节省资源开销", "status": "default"},
        {"label": "平滑迁移周期", "value": "16 周", "sub": "双轨灰度切流，业务零停机窗口", "status": "amber"},
        {"label": "目标峰值弹性", "value": "5× 扩容", "sub": "60 秒内完成无状态节点自动伸缩", "status": "violet"},
    ])

    c.draw_comparison_table(
        c.pad_x, c.cursor_y, c.content_w,
        title="一、候选架构方案多维能力评估矩阵",
        subtitle="结合高并发弹性、研发效率、运维复杂度、迁移风险与 3 年综合成本（TCO）进行量化横向比对",
        columns=[
            {"title": "候选方案", "ratio": 1.65, "align": "start"},
            {"title": "大促弹性", "ratio": 0.9, "align": "center"},
            {"title": "研发协作", "ratio": 0.9, "align": "center"},
            {"title": "运维复杂度", "ratio": 0.9, "align": "center"},
            {"title": "综合加权得分（满分 100）", "ratio": 2.1, "align": "start"},
            {"title": "核心优劣势与适用结论", "ratio": 2.3, "align": "start"},
        ],
        rows=[
            [
                {"text": "方案 A · 单体垂直扩容", "bold": True, "color": "#334155"},
                {"pill": "偏弱", "status": "rose"},
                {"pill": "受限", "status": "amber"},
                {"pill": "低", "status": "emerald"},
                {"bar": 62, "max": 100, "label": "62 分", "status": "slate"},
                "改造最小，但数据库瓶颈与团队代码冲突无法根治，不适合长期演进",
            ],
            [
                {"text": "方案 B · 微服务网格（推荐）", "bold": True, "color": "#03543F"},
                {"pill": "优秀", "status": "emerald"},
                {"pill": "极佳", "status": "emerald"},
                {"pill": "可控", "status": "default"},
                {"bar": 92, "max": 100, "label": "92 分", "status": "emerald"},
                "兼顾解耦自治、多活容灾与团队现有 K8s 栈，ROI 与可控性综合最优",
            ],
            [
                {"text": "方案 C · 全量 Serverless", "bold": True, "color": "#4F46E5"},
                {"pill": "极佳", "status": "emerald"},
                {"pill": "良好", "status": "default"},
                {"pill": "较高", "status": "amber"},
                {"bar": 78, "max": 100, "label": "78 分", "status": "amber"},
                "冷启动与厂商锁定风险偏高，建议仅在异步事件与边缘场景试点",
            ],
        ],
        row_h=42.0,
    )

    bot_y = c.cursor_y
    bot_h = 312.0
    (blx, blw), (brx, brw) = c.col_rects([0.92, 1.18], gap=14.0)

    c.draw_donut_chart(
        blx, bot_y, blw, bot_h,
        title="二、推荐方案 3 年 TCO 成本构成",
        subtitle="总预算 480 万（含云资源、迁移实施与可观测）",
        slices=[
            {"label": "计算与存储云资源", "value": 216, "display": "216万", "status": "default"},
            {"label": "架构改造与迁移研发", "value": 134, "display": "134万", "status": "emerald"},
            {"label": "可观测与多活安全", "value": 82, "display": "82万", "status": "violet"},
            {"label": "压测演练与风险预备", "value": 48, "display": "48万", "status": "amber"},
        ],
        center_value="480 万",
        center_label="3 年 TCO",
    )

    c.draw_rule_list_card(
        brx, bot_y, brw, bot_h,
        title="三、架构委员会（ARB）最终裁决与落地护栏",
        subtitle="确保 16 周平滑演进期间核心交易零故障、性能零退化",
        rules=[
            {"tag": "策略 1", "title": "绞杀者模式分域切流，严禁一次性大爆炸重写", "desc": "按 D08 网关 → D01 订单 → D03 推荐顺序逐域迁移，每域保留 14 天双跑比对期。", "color": "#1D4ED8"},
            {"tag": "策略 2", "title": "边缘异步任务局部引入 Serverless 降本", "desc": "采用方案 B 主架构 + 方案 C 异步函数混合模式，兼顾主链路低延迟与离线任务弹性。", "color": "#0D9488"},
            {"tag": "策略 3", "title": "设立性能与成本双门禁，按月复盘单位订单成本", "desc": "单笔订单算力开销需在上线 60 天内下降 ≥ 20%，P99 延迟严格控制在基线以内。", "color": "#4F46E5"},
        ],
    )
    c.set_y(bot_y + bot_h + 14.0)

    c.draw_dark_footer(
        title="决策评审结论与下步行动项",
        body="本方案已通过技术架构委员会评审，第 1 阶段（网关双活与服务网格基座）于下周一启动，由核心交易与运维集群联合推进。",
    )
    return c.save(OUT_DIR / "13_comparison_hybrid_onepager.svg")


def gen_14_technical_architecture(reg: SeriesRegistry) -> Path:
    c = InfographicCanvas(width=1600, registry=reg)
    c.draw_header(
        title="企业级云原生平台 · 全栈技术架构图",
        subtitle="分层技术选型全景（多端前端 / 网关与网格 / 微服务与 AI 计算 / 数据缓存与流计算）+ 工程效能与云原生底座",
        badges=[
            {"text": "4 层技术栈 + 1 纵 DevOps", "color": "#3B82F6"},
            {"text": "35+ 主流技术组件", "color": "#0EA5E9"},
            {"text": "云原生多活标准", "color": "#10B981"},
        ],
    )

    main_w = 1314.0
    right_w = 224.0
    c.draw_actor_strip(
        actors=[
            {
                "title": "PC 浏览器端",
                "sub": "旗舰门户 / 管理台 / 决策大屏",
                "color": "#0284C7",
                "icon": "pc",
                "channel_icons": ["react", "vue", "typescript"],
            },
            {
                "title": "原生移动 App",
                "sub": "iOS / Android / 鸿蒙 / Flutter",
                "color": "#1D4ED8",
                "icon": "mobile",
                "channel_icons": ["ios", "android", "harmonyos"],
            },
            {
                "title": "微信生态与 H5",
                "sub": "微信服务号 / 小程序 / 轻量 H5",
                "color": "#047857",
                "icon": "wechat",
                "channel_icons": ["miniprogram", "html5"],
            },
            {
                "title": "开放生态接入",
                "sub": "OpenAPI / gRPC / GraphQL",
                "color": "#0D9488",
                "icon": "cloud",
                "channel_icons": ["grpc", "graphql"],
            },
        ],
        main_w=main_w,
        right_actor={
            "title": "DevOps & SRE",
            "sub": "CI/CD / 可观测 / 零信任",
            "color": "#334155",
            "icon": "shield",
            "channel_icons": ["prometheus", "grafana"],
        },
        right_w=right_w,
    )

    top_layers_y = c.cursor_y

    # LAYER 01 — Sky Theme (Multi-Channel Clients & Frontend Stack)
    l1_h = 130.0
    ix, iy, iw, ih = c.draw_layer_band(
        top_layers_y, l1_h, "LAYER 01", ["多端接入与", "前端技术层"], "Web / App / 微信",
        w=main_w, theme="sky", icon="pc",
    )
    (p1x, p1w), (p2x, p2w), (p3x, p3w) = c.col_rects([1.52, 1.05, 1.0], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "PC Web 与中后台工程栈",
        [
            {"label": "React 19", "logo": "react"},
            {"label": "Vue 3", "logo": "vue"},
            {"label": "TypeScript", "logo": "typescript"},
            {"label": "Next.js SSR", "logo": "nextjs"},
            {"label": "Vite 构建", "logo": "vite"},
            {"label": "HTML5 / CSS3", "logo": "html5"},
        ],
        cols=3,
        icon="web",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "移动端原生与跨端框架",
        [
            {"label": "iOS (Swift)", "logo": "ios"},
            {"label": "Android", "logo": "android"},
            {"label": "HarmonyOS", "logo": "harmonyos"},
            {"label": "Flutter 跨端", "logo": "flutter"},
        ],
        cols=2,
        icon="mobile",
    )
    c.draw_sub_panel(
        p3x, iy, p3w, ih, "微信生态与轻量触点",
        [
            {"label": "微信公众平台", "logo": "wechat"},
            {"label": "微信小程序", "logo": "miniprogram"},
            {"label": "移动 H5 引擎", "logo": "html5"},
            {"label": "统一埋点 SDK", "icon": "sdk"},
        ],
        cols=2,
        icon="wechat",
    )

    # LAYER 02 — Teal Theme (API Gateway, Traffic & Service Mesh)
    l2_y = top_layers_y + l1_h + 14.0
    l2_h = 124.0
    ix, iy, iw, ih = c.draw_layer_band(
        l2_y, l2_h, "LAYER 02", ["接入网关与", "服务网格层"], "南北向 + 东西向",
        w=main_w, theme="teal", icon="gateway",
    )
    (p1x, p1w), (p2x, p2w) = c.col_rects([1.0, 1.32], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "边缘接入与 API 流量网关（南北向）",
        [
            {"label": "NGINX 边缘代理", "logo": "nginx"},
            {"label": "Apache APISIX", "logo": "apisix"},
            {"label": "Kong 开放网关", "logo": "kong"},
            {"label": "CDN 边缘加速", "icon": "globe"},
            {"label": "WAF 安全防护", "icon": "shield"},
            {"label": "LVS 负载均衡", "icon": "gateway"},
        ],
        cols=3,
        icon="gateway",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "服务网格与高性能通信协议（东西向）",
        [
            {"label": "Istio 服务网格", "logo": "istio"},
            {"label": "Envoy Sidecar", "logo": "envoy"},
            {"label": "gRPC / Protobuf", "logo": "grpc"},
            {"label": "GraphQL 聚合", "logo": "graphql"},
            {"label": "HTTP/3 QUIC", "icon": "bolt"},
            {"label": "WebSocket 长连", "icon": "link"},
            {"label": "OpenAPI 3.1", "icon": "sdk"},
            {"label": "熔断限流治理", "icon": "shield"},
        ],
        cols=4,
        icon="link",
    )

    # LAYER 03 — Blue Spine + 3 Harmoniously Color-Differentiated Compute Domains
    l3_y = l2_y + l2_h + 14.0
    l3_h = 178.0
    ix, iy, iw, ih = c.draw_layer_band(
        l3_y, l3_h, "LAYER 03", ["微服务与 AI", "计算编排层"], "业务 / AI / 流计算",
        w=main_w, theme="blue", icon="cpu",
    )
    c_spans = c.col_rects([1.06, 1.04, 1.0], gap=12.0, x=ix, width=iw)
    tech_clusters = [
        (
            "T01",
            "核心微服务与多语言运行时",
            "#1D4ED8",
            "server",
            "高并发事务、BFF 聚合与服务注册配置中心",
            [
                {"label": "Java 21 LTS", "logo": "java"},
                {"label": "Spring Boot 3", "logo": "spring"},
                {"label": "Go 高并发服务", "logo": "go"},
                {"label": "Node.js BFF", "logo": "nodejs"},
                {"label": "Rust 核心组件", "logo": "rust"},
                {"label": "Nacos 注册配置", "logo": "nacos"},
            ],
        ),
        (
            "T02",
            "AI 大模型推理与智能体编排",
            "#4F46E5",
            "ai",
            "模型路由、低延迟推理、RAG 检索与工具调用",
            [
                {"label": "Python 3.12", "logo": "python"},
                {"label": "PyTorch 模型", "logo": "pytorch"},
                {"label": "vLLM 推理加速", "logo": "vllm"},
                {"label": "LangChain 编排", "logo": "langchain"},
                {"label": "OpenAI 兼容接口", "logo": "openai"},
                {"label": "MCP 工具协议", "logo": "mcp"},
            ],
        ),
        (
            "T03",
            "消息总线与实时流计算引擎",
            "#0D9488",
            "queue",
            "异步削峰解耦、亿级事件流处理与离线数仓",
            [
                {"label": "Apache Kafka", "logo": "kafka"},
                {"label": "RocketMQ", "logo": "rocketmq"},
                {"label": "RabbitMQ", "logo": "rabbitmq"},
                {"label": "Apache Flink", "logo": "flink"},
                {"label": "Apache Spark", "logo": "spark"},
                {"label": "分布式幂等调度", "icon": "bolt"},
            ],
        ),
    ]
    for (cx, cw), (code, title, accent, d_icon, sub, items) in zip(c_spans, tech_clusters):
        c.draw_sub_panel(
            cx, iy, cw, ih, title, items, cols=2,
            code=code, accent=accent, subtitle=sub, icon=d_icon,
        )

    # LAYER 04 — Indigo Theme (Data Persistence, Cache, Search & Vector Store)
    l4_y = l3_y + l3_h + 14.0
    l4_h = 124.0
    ix, iy, iw, ih = c.draw_layer_band(
        l4_y, l4_h, "LAYER 04", ["数据存储与", "检索引擎层"], "关系 / 缓存 / 向量",
        w=main_w, theme="indigo", icon="database",
    )
    (p1x, p1w), (p2x, p2w), (p3x, p3w) = c.col_rects([1.12, 1.15, 0.82], gap=12.0, x=ix, width=iw)
    c.draw_sub_panel(
        p1x, iy, p1w, ih, "关系型与文档数据库",
        [
            {"label": "PostgreSQL 16", "logo": "postgresql"},
            {"label": "MySQL 8.0", "logo": "mysql"},
            {"label": "MongoDB 文档库", "logo": "mongodb"},
            {"label": "读写分离与分片", "icon": "database"},
        ],
        cols=2,
        icon="database",
    )
    c.draw_sub_panel(
        p2x, iy, p2w, ih, "内存缓存、全文与向量检索",
        [
            {"label": "Redis Cluster", "logo": "redis"},
            {"label": "Elasticsearch", "logo": "elasticsearch"},
            {"label": "Milvus 向量库", "logo": "milvus"},
            {"label": "语义缓存引擎", "icon": "bolt"},
        ],
        cols=2,
        icon="search",
    )
    c.draw_sub_panel(
        p3x, iy, p3w, ih, "实时数仓与对象存储",
        [
            {"label": "ClickHouse OLAP", "logo": "clickhouse"},
            {"label": "MinIO 对象存储", "logo": "minio"},
        ],
        cols=1,
        icon="chart",
    )

    # Right Vertical Pillar — Slate Theme (DevOps, Observability & Security)
    pillar_h = (l4_y + l4_h) - top_layers_y
    c.draw_vertical_pillar(
        c.pad_x + main_w + 14.0, top_layers_y, right_w, pillar_h,
        overline="纵向贯穿 · DevOps",
        title="工程效能与可观测",
        caption="自动化交付与稳定保障",
        theme="slate",
        icon="shield",
        sections=[
            {
                "title": "CI/CD 与 IaC",
                "icon": "rocket",
                "items": [
                    {"label": "GitLab 代码库", "logo": "gitlab"},
                    {"label": "GitHub Actions", "logo": "github"},
                    {"label": "Jenkins 流水线", "logo": "jenkins"},
                    {"label": "Terraform IaC", "logo": "terraform"},
                ],
            },
            {
                "title": "全栈可观测性",
                "icon": "eye",
                "items": [
                    {"label": "Prometheus", "logo": "prometheus"},
                    {"label": "Grafana 看板", "logo": "grafana"},
                    {"label": "OpenTelemetry", "logo": "opentelemetry"},
                ],
            },
            {
                "title": "零信任安全",
                "icon": "lock",
                "items": [
                    {"label": "OIDC / RBAC", "icon": "lock"},
                    {"label": "mTLS / WAF 防护", "icon": "shield"},
                ],
            },
        ],
    )

    c.set_y(l4_y + l4_h + 14.0)
    c.draw_dark_footer(
        title="云原生容器底座与底层算力基础设施（IaaS / CaaS）",
        tech_items=[
            {"label": "Kubernetes 集群", "logo": "kubernetes"},
            {"label": "Docker 容器引擎", "logo": "docker"},
            {"label": "Helm 应用编排", "logo": "helm"},
            {"label": "Linux 内核", "logo": "linux"},
            {"label": "GPU 推理算力池", "icon": "cpu"},
            {"label": "跨可用区多活容灾", "icon": "cloud"},
        ],
    )
    return c.save(OUT_DIR / "14_technical_architecture.svg")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    reg = build_shared_registry()
    files = [
        gen_01_system_architecture(reg),
        gen_02_resource_dashboard(reg),
        gen_03_delivery_roadmap(reg),
        gen_04_ai_pipeline_topology(reg),
        gen_05_sequence_diagram(reg),
        gen_06_decision_flowchart(reg),
        gen_07_cross_swimlane_bpmn(reg),
        gen_08_wbs_capability_tree(reg),
        gen_09_module_catalog_matrix(reg),
        gen_10_executive_panorama(reg),
        gen_11_swimlane_governance(reg),
        gen_12_org_wbs_tree_tb(reg),
        gen_13_comparison_hybrid_onepager(reg),
        gen_14_technical_architecture(reg),
    ]
    for f in files:
        print(f"Generated: {f}")


if __name__ == "__main__":
    main()
