# Infographic Studio

[English](./README.md) | **简体中文**

一个可移植、零第三方 Python 依赖的 Agent Skill，用于生成与安全修改**出版级、风格高度一致的矢量信息图**（`SVG` + 2×/3× Retina 高清 `PNG` + 可选矢量 `PDF`）。

基于冻结的企业级设计令牌体系（`executive-navy`）、纯 Python 3 程序化排版 SDK 与 7 项机器强制质检流水线，彻底消除手写 SVG 导致的风格漂移、文字截断、元素重叠与野色失控问题，同时确保单图及多图系列汇报材料的高度视觉统一。

---

## 核心特性

- **100% 锁定设计系统（`scripts/design_tokens.py`）**：画布底色 `#F3F6FB`、深海蓝渐变主标题栏、微柔卡片阴影、中英文精准校准字号阶梯、**克制低饱和分层配色（`LAYER_THEMES`）与领域浅底配套（`DOMAIN_SURFACE_MAP`）**；不同架构层与领域模块视觉清晰区分且柔和不扎眼；**默认采用纯净结构化风格，语义色按需开启（严禁无故附带业务状态标签）**。
- **内置纯矢量 C 端图标与 50+ 主流技术栈官方 Logo（`scripts/icon_library.py`）**：零外链、100% 离线矢量图标库——覆盖多端触点图标（`PC`、`Web`、`移动端 App`、`微信`、`微信小程序`、`H5`、`SDK`、`大屏` 等 36 款几何图标）及 50+ 官方技术栈品牌标识（`React`、`Vue`、`TypeScript`、`iOS`、`Android`、`HarmonyOS`、`NGINX`、`APISIX`、`Istio`、`Java`、`Spring`、`Go`、`Python`、`Kafka`、`Redis`、`PostgreSQL`、`MySQL`、`Milvus`、`Kubernetes`、`Docker`、`Prometheus`、`Grafana`、`PyTorch`、`LangChain` 等），彻底告别纯文字堆砌的单调古板感。
- **跨图系列一致性锁（`SeriesRegistry`）**：通过共享 `series_registry.json` 将业务域/子系统编号绑定至固定色标，一套 5～10 张汇报图始终色标统一、口径一致。
- **原生覆盖 14 大主流图谱原型 + 任意自由混排画布（`scripts/infographic_kit.py` + `scripts/diagram_engines.py`）**：
  1. **分层系统架构图**：顶部角色带 + N 横分层 + 纵向贯穿保障柱 + 深色底座栏
  2. **模块与能力全景矩阵**：1680px 加权多栏网格 + 子分组竖标 + 自动换行流式胶囊
  3. **重点规划全景图**：KPI 指标带 + 多列渐变头清单 + 堆叠柱状分布图
  4. **端到端业务泳道与治理图**：着色横向价值流泳道 + 四层纵深防线栈 + 边界裁决速查
  5. **交互时序图（Sequence Diagram）**：顶部/底部镜像参与者、虚线生命线、激活条、带序号的同步/异步/返回箭头、`ALT / OPT / LOOP / PAR` 分组框、自调用环与右侧 SLA 标注
  6. **条件分支流程图（Flowchart）**：起止胶囊、处理/子流程卡、菱形判断节点、语义色分支标签与回退重试环路
  7. **BPMN 跨泳道协同图（Cross-Lane Swimlane）**：角色横向泳道 × 顶部阶段列头 + 跨泳道垂直交接箭头与泳道内判断分流
  8. **层级树 / 组织架构图 / WBS 能力脑图**：自动平衡分支间距，支持横向贝塞尔脑图（`LR`）与纵向正交组织树（`TB`）
  9. **数据与资源投入仪表盘**：KPI 指标带 + 水平排行条形图 + 环形占比图 + 内嵌热力条评估表
  10. **多阶段演进路线图**：季度阶段表头 + 多泳道并行甘特条 + 里程碑菱形
  11. **现状 vs 目标升级对比图**：`As-Is → To-Be` 演进对比面板与多方案量化评分矩阵
  12. **多逻辑网络域系统拓扑图**：网络域虚线框 + 矢量图标节点 + 带标签的贝塞尔/折线/直线箭头
  13. **纵深安全与治理分层栈**：左侧粗色条分层卡 + 右侧归属胶囊 + 纵向连线
  14. **混合执行一页纸（Hybrid One-Pager）**：任意组合全部组件，画布高度自动贴合内容
- **已有信息图无损修改体系（`scripts/svg_editor.py` + 三层修改协议）**：
  - `inspect`：扫描任意 `.svg` 的文本索引、胶囊角色、当前配色与像素余量
  - `replace-text`：中英文宽度校准替换，支持胶囊自动扩宽与相邻元素碰撞拦截（`[COLLISION_RISK]`）
  - `set-status` / `batch`：原子切换模块语义色与角标，彻底避免手改漏改边框或字体色
  - `extract-outline`：按父卡片空间聚类提取结构化大纲，用于大改结构时的 100% 无损重建
- **自动化 7 项风格与几何质检（`scripts/render_and_verify.py`）**：
  - 调用 `rsvg-convert`（缺省自动回退 Playwright）导出 2×/3× Retina PNG 与矢量 PDF
  - 自动校验 XML 合法性、画布越界裁剪、文字入框余量、**全局两两文字重叠检测**、字号下限、调色板合规（`rogue_colors=0`）与 PNG 尺寸完整性
  - 提供 `--inspect-layout` 文本几何遥测输出，**原生兼容纯文本大模型（如 DeepSeek 等非视觉接口）**，避免误读二进制 PNG 触发 API 报错

---

## 14 图全原型示范画廊（`examples/output/`）

以下全部 14 张高清示例图均由 [`examples/showcase_suite.py`](./examples/showcase_suite.py) 共享同一份 `SeriesRegistry` 一键生成，并全部通过 `render_and_verify.py --strict` 严格质检：

| 序号 | 示范图型 | 矢量源文件 |
| :---: | :--- | :--- |
| 01 | [分层系统架构图（克制分层分域配色 + C端触点图标）](#01--分层系统架构图) | [SVG](./examples/output/01_system_architecture.svg) |
| 02 | [研发投入与资源规划看板](#02--研发投入与资源规划看板) | [SVG](./examples/output/02_resource_dashboard.svg) |
| 03 | [四阶段演进路线图与升级对比](#03--四阶段演进路线图与升级对比) | [SVG](./examples/output/03_delivery_roadmap.svg) |
| 04 | [AI 编排底座与高并发数据拓扑（含技术栈官方 Logo）](#04--ai-编排底座与高并发数据拓扑) | [SVG](./examples/output/04_ai_pipeline_topology.svg) |
| 05 | [分布式订单支付交互时序图](#05--分布式订单支付交互时序图) | [SVG](./examples/output/05_sequence_diagram.svg) |
| 06 | [条件分支与自动化发布决策流程图](#06--条件分支与自动化发布决策流程图) | [SVG](./examples/output/06_decision_flowchart.svg) |
| 07 | [BPMN 跨部门工单协同泳道图](#07--bpmn-跨部门工单协同泳道图) | [SVG](./examples/output/07_cross_swimlane_bpmn.svg) |
| 08 | [横向产品能力拆解脑图 / WBS（LR）](#08--横向产品能力拆解脑图lr) | [SVG](./examples/output/08_wbs_capability_tree.svg) |
| 09 | [1680px 全量系统模块全景矩阵](#09--全量系统模块全景矩阵) | [SVG](./examples/output/09_module_catalog_matrix.svg) |
| 10 | [年度重点能力规划全景与堆叠分布](#10--年度重点能力规划全景与堆叠分布) | [SVG](./examples/output/10_executive_panorama.svg) |
| 11 | [端到端业务协同泳道与风控治理](#11--端到端业务协同泳道与风控治理) | [SVG](./examples/output/11_swimlane_governance.svg) |
| 12 | [纵向研发组织架构与敏捷团队树（TB）](#12--纵向研发组织架构与敏捷团队树tb) | [SVG](./examples/output/12_org_wbs_tree_tb.svg) |
| 13 | [云原生方案多维对比与决策一页纸](#13--云原生方案多维对比与决策一页纸) | [SVG](./examples/output/13_comparison_hybrid_onepager.svg) |
| 14 | [全栈云原生技术架构图（35+ 官方技术栈 Logo）](#14--全栈云原生技术架构图) | [SVG](./examples/output/14_technical_architecture.svg) |

### 01 · 分层系统架构图
*4 横克制分层配色（天蓝展现 / 宝蓝中台 / 靛蓝 AI / 青碧网关）+ 6 大业务域微浅底色区分 + C 端多端触点图标（PC、App、微信、小程序、H5、SDK）+ 纵贯深灰安全运维柱 + 底部官方技术底座栏。*
![01 分层系统架构图](./examples/output/01_system_architecture.png)

### 02 · 研发投入与资源规划看板
*顶部 5 项 KPI 指标 + 业务域水平排行条 + 优先级环形占比图 + 内嵌热力条评估明细表。*
![02 研发投入与资源规划看板](./examples/output/02_resource_dashboard.png)

### 03 · 四阶段演进路线图与升级对比
*四季度 5 泳道并行甘特路线图（含里程碑菱形）+ 改造前后（`As-Is → To-Be`）跃迁对比面板。*
![03 四阶段演进路线图与升级对比](./examples/output/03_delivery_roadmap.png)

### 04 · AI 编排底座与高并发数据拓扑
*4 大逻辑网络域 + 矢量图标节点 + 带标签贝塞尔/直线连线 + 四层安全护栏 + SLA 验收红线。*
![04 AI 编排底座与高并发数据拓扑](./examples/output/04_ai_pipeline_topology.png)

### 05 · 分布式订单支付交互时序图
*顶底镜像参与者、虚线生命线、激活条、带序号的同步/异步/返回箭头、自校验环、`ALT` 分支框与右侧 SLA 注释。*
![05 分布式订单支付交互时序图](./examples/output/05_sequence_diagram.png)

### 06 · 条件分支与自动化发布决策流程图
*起止胶囊、子流程/处理卡、双层菱形判断门禁、正交路由、语义色分支标签与虚线退回重提环。*
![06 条件分支与自动化发布决策流程图](./examples/output/06_decision_flowchart.png)

### 07 · BPMN 跨部门工单协同泳道图
*4 大协同角色横向泳道 × 5 个处理阶段，支持跨泳道垂直责任交接与泳道内菱形策略判定。*
![07 BPMN 跨部门工单协同泳道图](./examples/output/07_cross_swimlane_bpmn.png)

### 08 · 横向产品能力拆解脑图（LR）
*横向自动平衡树（`orientation="LR"`），平滑贝塞尔支柱色带，默认纯净结构风格。*
![08 横向产品能力拆解脑图 LR](./examples/output/08_wbs_capability_tree.png)

### 09 · 全量系统模块全景矩阵
*1680px 加权 3×3 领域卡片网格（`draw_domain_card`），同行自动等高、流式胶囊自适应换行。*
![09 全量系统模块全景矩阵](./examples/output/09_module_catalog_matrix.png)

### 10 · 年度重点能力规划全景与堆叠分布
*5 项 KPI 汇总 + 三列等高渐变头优先级清单 + 9 大业务域堆叠柱状分布图。*
![10 年度重点能力规划全景与堆叠分布](./examples/output/10_executive_panorama.png)

### 11 · 端到端业务协同泳道与风控治理
*3 条端到端横向业务价值流泳道 + 四层纵深风控分工栈 + 5 项领域边界裁决速查。*
![11 端到端业务协同泳道与风控治理](./examples/output/11_swimlane_governance.png)

### 12 · 纵向研发组织架构与敏捷团队树（TB）
*纵向正交折线组织树（`orientation="TB"`）+ 底部 4 项研发效能 KPI 自由混排。*
![12 纵向研发组织架构与敏捷团队树 TB](./examples/output/12_org_wbs_tree_tb.png)

### 13 · 云原生方案多维对比与决策一页纸
*混合画布（Hybrid One-Pager）：推荐结论 KPI + 多方案量化评分矩阵 + 3 年 TCO 环形图 + ARB 落地护栏。*
![13 云原生方案多维对比与决策一页纸](./examples/output/13_comparison_hybrid_onepager.png)

### 14 · 全栈云原生技术架构图
*分层与计算域柔和色阶区分 + 35+ 主流技术栈纯矢量官方 Logo（`React`、`Vue`、`TypeScript`、`iOS`、`Android`、`HarmonyOS`、`微信`、`小程序`、`NGINX`、`APISIX`、`Istio`、`Java`、`Spring`、`Go`、`Python`、`PyTorch`、`Kafka`、`Redis`、`PostgreSQL`、`Milvus`、`Kubernetes`、`Docker`、`Prometheus`、`Grafana` 等）。*
![14 全栈云原生技术架构图](./examples/output/14_technical_architecture.png)

---

## 目录结构

```text
infographic-studio/
├── SKILL.md                      # Agent 主指令与 5 步强制质检 / 3 层改图工作流
├── README.md                     # 英文说明文档
├── README-CN.md                  # 中文说明文档（本文件）
├── LICENSE                       # PolyForm Noncommercial 1.0.0 非商用协议
├── NOTICE                        # 署名声明与商业授权说明
├── .gitignore
├── scripts/
│   ├── design_tokens.py          # 冻结视觉令牌、分层主题、领域浅底色与调色板白名单
│   ├── icon_library.py           # 36 款纯矢量 UI/触点图标 + 50+ 官方技术栈矢量 Logo
│   ├── diagram_engines.py        # 时序图、流程图、BPMN 跨泳道、层级树引擎
│   ├── infographic_kit.py        # 纯 Python 3 标准库矢量排版 SDK
│   ├── svg_editor.py             # 已有 SVG 安全微调工具与结构大纲提取器
│   └── render_and_verify.py      # 高清 PNG/PDF 渲染器与 7 项严格质检工具
├── references/
│   ├── design-system.md          # 完整设计令牌、字号阶梯与系列一致性规范
│   ├── layout-archetypes.md      # 14 大信息图原型蓝图与混排指南
│   ├── component-api.md          # Python SDK 完整接口速查手册
│   └── editing-existing.md       # 已有信息图 3 层修改协议与 CLI 用法
└── examples/
    ├── showcase_suite.py         # 可一键运行的 14 图全原型示范生成脚本
    └── output/                   # 预渲染全套示范画廊（01–14 SVG + 2× Retina PNG）
```

---

## 环境要求

- **Python 3.9+**（生成 SVG 仅使用标准库，**无需安装任何 `pip` 依赖**）
- **SVG 转 PNG 渲染器**（二选一）：
  - `rsvg-convert` *（推荐：速度最快、中文排版最清晰）*：
    - macOS：`brew install librsvg`
    - Debian / Ubuntu：`sudo apt-get install librsvg2-bin`
  - 或 **Playwright**（`pip install playwright && playwright install chromium`）作为自动兜底方案。

---

## 安装方式

将 `infographic-studio/` 目录拷贝或软链至对应 Agent 的技能目录即可生效：

```bash
# 方式一：项目工作区级安装（可随 Git 仓库团队共享）
cp -R infographic-studio /path/to/your-project/.agents/skills/infographic-studio

# 方式二：本机全局安装（所有项目自动可用）
cp -R infographic-studio ~/.agents/skills/infographic-studio

# 方式三：软链安装（推荐：长期维护单一目录，跨项目/多 Agent 同步生效）
ln -sfn /path/to/infographic-studio ~/.agents/skills/infographic-studio
```

---

## 快速验证与常用命令

### 1. 一键运行全套 14 图示范与严格质检
```bash
cd infographic-studio
python3 examples/showcase_suite.py
python3 scripts/render_and_verify.py examples/output --strict --inspect-layout
```

### 2. 导出 3× 超清 PNG 及矢量 PDF（适合高清 PPT / 印刷）
```bash
python3 scripts/render_and_verify.py examples/output --scale 3 --pdf --strict
```

### 3. 安全微调已有 `.svg` 信息图
```bash
# 查看文本索引与余量
python3 scripts/svg_editor.py inspect diagram.svg

# 安全替换文案（自动重算胶囊宽度并做防碰撞检查）
python3 scripts/svg_editor.py replace-text diagram.svg --old "旧名称" --new "新名称"

# 原子切换某个模块的语义色与角标
python3 scripts/svg_editor.py set-status diagram.svg --match "某模块" --status emerald --badge "已完成"

# 提取结构化大纲（用于大改布局时的无损重建）
python3 scripts/svg_editor.py extract-outline diagram.svg

# 修改后必须重新渲染并严格校验
python3 scripts/render_and_verify.py diagram.svg --strict --inspect-layout
```

---

## 授权协议（双协议）

本项目采用 **PolyForm Noncommercial 1.0.0 + 商业授权** 双协议模式：

- **非商业用途（免费）**：遵循 **[PolyForm Noncommercial License 1.0.0](./LICENSE)**（SPDX：`PolyForm-Noncommercial-1.0.0`），免费用于个人学习研究、兴趣项目、教育机构、公益/慈善及非营利组织；分发时须保留 [NOTICE](./NOTICE) 中的 `Required Notice:` 署名声明。
- **商业用途（需获取商业授权）**：任何商业场景使用（包括但不限于企业内部生产与团队使用、对外商业咨询/交付材料、集成至 SaaS 或商业软件/服务、转售或二次分发）均**不在** PolyForm 非商用协议授权范围内，须另行联系版权方获取书面**商业授权**。如需商业授权或企业定制支持，请通过仓库主页联系方式或提交 Issue 联系维护者。
