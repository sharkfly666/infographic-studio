"""Pure-SVG Vector Icon & Official Tech Stack Logo Library for Infographic Studio.

Zero external dependencies, 100% offline deterministic vector geometry (no embedded
<text> elements inside icons or logos so rendering is pixel-identical across macOS,
Linux, and Windows).

Two complementary collections:
  1. `UI_ICONS` (16x16 stroke-based geometric icons):
     Client devices, C-end channels (PC, Web, Mobile, App, Tablet, H5, SDK, Dashboard),
     business domains (Cart, Wallet, Megaphone, Headset, Partner, Graph, Lock, Eye),
     and classic infrastructure icons (Server, Cloud, Shield, Database, CPU, etc.).
  2. `TECH_LOGOS` (24x24 multi-color official brand marks):
     50+ mainstream tech stack & platform logos (WeChat, Mini Program, iOS, Android,
     HarmonyOS, HTML5, React, Vue, TypeScript, Next.js, Flutter, Vite, Java, Spring,
     Go, Python, Node.js, Rust, gRPC, GraphQL, NGINX, Kong, APISIX, Istio, Envoy,
     Nacos, Kafka, RocketMQ, RabbitMQ, Flink, Spark, MySQL, PostgreSQL, Redis,
     MongoDB, Elasticsearch, ClickHouse, Milvus, MinIO, Kubernetes, Docker, Helm,
     Terraform, Linux, Prometheus, Grafana, OpenTelemetry, Jenkins, GitLab, GitHub,
     PyTorch, LangChain, OpenAI, vLLM, MCP).
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Set, Tuple

_HEX_RE = re.compile(r"#[0-9a-fA-F]{6}\b")


# ---------------------------------------------------------------------------
# 1. Clean Geometric UI & Client-Channel Icons (16x16 coordinate space)
#    All paths inherit stroke color from parent <g stroke="{color}">.
# ---------------------------------------------------------------------------
UI_ICONS: Dict[str, List[str]] = {
    # --- Core Infrastructure & Classic Set (preserved) ---
    "server": [
        '<rect x="2" y="2" width="12" height="4.5" rx="1.2"/>',
        '<rect x="2" y="9.5" width="12" height="4.5" rx="1.2"/>',
        '<circle cx="4.5" cy="4.25" r="0.7" fill="currentColor" stroke="none"/>',
        '<circle cx="4.5" cy="11.75" r="0.7" fill="currentColor" stroke="none"/>',
    ],
    "cloud": [
        '<path d="M4.5 13h7.5a3 3 0 0 0 .4-5.97A4.5 4.5 0 0 0 3.7 6.1 2.8 2.8 0 0 0 4.5 13Z"/>',
    ],
    "shield": [
        '<path d="M8 1.8 13.5 4v3.8c0 3.2-2.2 5.4-5.5 6.5-3.3-1.1-5.5-3.3-5.5-6.5V4L8 1.8Z"/>',
        '<path d="m5.8 8.1 1.5 1.5 3.1-3.1"/>',
    ],
    "database": [
        '<ellipse cx="8" cy="3.8" rx="5.5" ry="2"/>',
        '<path d="M2.5 3.8v8.4c0 1.1 2.46 2 5.5 2s5.5-.9 5.5-2V3.8"/>',
        '<path d="M2.5 8c0 1.1 2.46 2 5.5 2s5.5-.9 5.5-2"/>',
    ],
    "cpu": [
        '<rect x="4.5" y="4.5" width="7" height="7" rx="1.2"/>',
        '<path d="M6.5 2v2.5M9.5 2v2.5M6.5 11.5V14M9.5 11.5V14M2 6.5h2.5M2 9.5h2.5M11.5 6.5H14M11.5 9.5H14"/>',
    ],
    "users": [
        '<circle cx="6.2" cy="5.5" r="2.2"/>',
        '<path d="M2.2 13.5c0-2.1 1.8-3.5 4-3.5s4 1.4 4 3.5"/>',
        '<circle cx="11.4" cy="6.2" r="1.6"/>',
        '<path d="M11.2 10.2c1.6 0 2.8 1 2.8 2.8"/>',
    ],
    "chart": [
        '<path d="M2.5 13.5h11"/>',
        '<rect x="3.5" y="8" width="2.2" height="5.5" rx="0.5"/>',
        '<rect x="6.9" y="5" width="2.2" height="8.5" rx="0.5"/>',
        '<rect x="10.3" y="2.5" width="2.2" height="11" rx="0.5"/>',
    ],
    "layers": [
        '<path d="M8 2.2 14 5.5 8 8.8 2 5.5 8 2.2Z"/>',
        '<path d="m2 8.5 6 3.3 6-3.3"/>',
        '<path d="m2 11.3 6 3.2 6-3.2"/>',
    ],
    "check": [
        '<circle cx="8" cy="8" r="6"/>',
        '<path d="m5.3 8.2 1.8 1.8 3.6-3.8"/>',
    ],
    "alert": [
        '<path d="M8 2.2 14.2 13H1.8L8 2.2Z"/>',
        '<path d="M8 6.3v3.2"/>',
        '<circle cx="8" cy="11.3" r="0.6" fill="currentColor" stroke="none"/>',
    ],
    "clock": [
        '<circle cx="8" cy="8" r="6"/>',
        '<path d="M8 4.6V8l2.5 1.5"/>',
    ],
    "rocket": [
        '<path d="M9.5 6.5c2.2-2.2 4-3.8 4.2-4.2-.4.2-2 2-4.2 4.2"/>',
        '<path d="M5.5 10.5 3.5 12.5M7 3.8C9.8 2.2 13.5 2.5 13.5 2.5s.3 3.7-1.3 6.5L8.7 12.5 3.5 7.3 7 3.8Z"/>',
    ],
    "target": [
        '<circle cx="8" cy="8" r="6"/>',
        '<circle cx="8" cy="8" r="3.2"/>',
        '<circle cx="8" cy="8" r="1" fill="currentColor" stroke="none"/>',
    ],
    "doc": [
        '<path d="M4 2h5.5L13 5.5V14H4V2Z"/>',
        '<path d="M9.5 2v3.5H13M6 8h4.5M6 10.8h4.5"/>',
    ],
    "link": [
        '<path d="M6.5 9.5 9.5 6.5"/>',
        '<path d="M8.5 4.8 10 3.3a2.6 2.6 0 0 1 3.7 3.7l-1.5 1.5"/>',
        '<path d="M7.5 11.2 6 12.7a2.6 2.6 0 0 1-3.7-3.7l1.5-1.5"/>',
    ],

    # --- Client Devices & C-End Channels ---
    "pc": [
        '<rect x="2" y="2.5" width="12" height="8.5" rx="1.4"/>',
        '<path d="M5.5 13.8h5M8 11v2.8"/>',
    ],
    "web": [
        '<rect x="1.8" y="2.5" width="12.4" height="11" rx="1.6"/>',
        '<path d="M1.8 5.8h12.4"/>',
        '<circle cx="4" cy="4.15" r="0.6" fill="currentColor" stroke="none"/>',
        '<circle cx="6.2" cy="4.15" r="0.6" fill="currentColor" stroke="none"/>',
    ],
    "globe": [
        '<circle cx="8" cy="8" r="6"/>',
        '<ellipse cx="8" cy="8" rx="2.7" ry="6"/>',
        '<path d="M2.4 6h11.2M2.4 10h11.2"/>',
    ],
    "mobile": [
        '<rect x="4.2" y="1.6" width="7.6" height="12.8" rx="1.6"/>',
        '<path d="M7 12.2h2"/>',
        '<path d="M6.8 3.4h2.4"/>',
    ],
    "tablet": [
        '<rect x="2.8" y="1.8" width="10.4" height="12.4" rx="1.5"/>',
        '<circle cx="8" cy="12.2" r="0.65" fill="currentColor" stroke="none"/>',
    ],
    "sdk": [
        '<path d="M5.2 4.5 2 8l3.2 3.5"/>',
        '<path d="M10.8 4.5 14 8l-3.2 3.5"/>',
        '<path d="M9.1 3.3 6.9 12.7"/>',
    ],
    "dashboard": [
        '<rect x="2" y="2.5" width="12" height="11" rx="1.5"/>',
        '<path d="M4.5 10.8V8.2M8 10.8V5.5M11.5 10.8V7.2"/>',
    ],
    "layout": [
        '<rect x="2" y="2.2" width="12" height="11.6" rx="1.5"/>',
        '<path d="M2 6h12M6.8 6v7.8"/>',
    ],

    # --- Business, AI, Gateway & Observability Icons ---
    "ai": [
        '<path d="M8 1.8 9.5 6.5 14.2 8 9.5 9.5 8 14.2 6.5 9.5 1.8 8 6.5 6.5 8 1.8Z"/>',
        '<circle cx="12.6" cy="3.4" r="0.9" fill="currentColor" stroke="none"/>',
    ],
    "gateway": [
        '<rect x="5.5" y="2.2" width="5" height="11.6" rx="1.2"/>',
        '<path d="M1.5 5.5h4M1.5 10.5h4M10.5 5.5h4M10.5 10.5h4"/>',
        '<path d="m12.8 4.1 1.7 1.4-1.7 1.4M12.8 9.1l1.7 1.4-1.7 1.4"/>',
    ],
    "queue": [
        '<rect x="2" y="4.2" width="12" height="7.6" rx="1.6"/>',
        '<path d="M5.2 6.3v3.4M8 6.3v3.4M10.8 6.3v3.4"/>',
    ],
    "cart": [
        '<path d="M2 3h2l1.5 6.8h6.8l1.4-4.8H5"/>',
        '<circle cx="6.5" cy="12.8" r="1.1"/>',
        '<circle cx="11.5" cy="12.8" r="1.1"/>',
    ],
    "wallet": [
        '<rect x="2" y="3.5" width="12" height="9" rx="1.6"/>',
        '<path d="M2 6.8h12"/>',
        '<circle cx="11" cy="9.6" r="0.8" fill="currentColor" stroke="none"/>',
    ],
    "megaphone": [
        '<path d="M3 9.5V6.5l8.5-3.2v9.4L3 9.5Z"/>',
        '<path d="M5.2 10.3 6.2 13.5h1.6l-.8-2.6"/>',
    ],
    "headset": [
        '<path d="M3 9V7.8a5 5 0 0 1 10 0V9"/>',
        '<rect x="2" y="8.2" width="2.4" height="3.8" rx="1"/>',
        '<rect x="11.6" y="8.2" width="2.4" height="3.8" rx="1"/>',
        '<path d="M12.8 12v1.2a1.3 1.3 0 0 1-1.3 1.3H9.2"/>',
    ],
    "partner": [
        '<rect x="2.2" y="3" width="5.5" height="11" rx="0.9"/>',
        '<rect x="7.7" y="6" width="6.1" height="8" rx="0.9"/>',
        '<path d="M4.2 5.5h1.5M4.2 8h1.5M4.2 10.5h1.5M10 8.5h1.6M10 11h1.6"/>',
    ],
    "lock": [
        '<rect x="3.2" y="7.2" width="9.6" height="6.8" rx="1.4"/>',
        '<path d="M5.2 7.2V5.3a2.8 2.8 0 0 1 5.6 0v1.9"/>',
        '<circle cx="8" cy="10.5" r="0.9" fill="currentColor" stroke="none"/>',
    ],
    "eye": [
        '<path d="M1.8 8s2.4-4.2 6.2-4.2S14.2 8 14.2 8s-2.4 4.2-6.2 4.2S1.8 8 1.8 8Z"/>',
        '<circle cx="8" cy="8" r="2"/>',
    ],
    "settings": [
        '<circle cx="8" cy="8" r="2.3"/>',
        '<path d="M8 2v1.6M8 12.4V14M2 8h1.6M12.4 8H14M3.8 3.8l1.1 1.1M11.1 11.1l1.1 1.1M12.2 3.8l-1.1 1.1M4.9 11.1l-1.1 1.1"/>',
    ],
    "search": [
        '<circle cx="7.2" cy="7.2" r="4.6"/>',
        '<path d="m10.8 10.8 3.2 3.2"/>',
    ],
    "bell": [
        '<path d="M8 2.2a4 4 0 0 0-4 4v2.8L2.6 11h10.8L12 9V6.2a4 4 0 0 0-4-4Z"/>',
        '<path d="M6.5 12.8a1.6 1.6 0 0 0 3 0"/>',
    ],
    "cube": [
        '<path d="M8 2 13.5 5v6L8 14 2.5 11V5L8 2Z"/>',
        '<path d="M2.5 5 8 8l5.5-3M8 8v6"/>',
    ],
    "bolt": [
        '<path d="M9.2 1.8 3.5 8.8h4.2L6.8 14.2l5.7-7H8.3l.9-5.4Z"/>',
    ],
}

UI_ICON_ALIASES: Dict[str, str] = {
    "desktop": "pc",
    "monitor": "pc",
    "browser": "web",
    "phone": "mobile",
    "app": "mobile",
    "code": "sdk",
    "api": "gateway",
    "bot": "ai",
    "sparkle": "ai",
    "stream": "queue",
    "order": "cart",
    "pay": "wallet",
    "marketing": "megaphone",
    "support": "headset",
    "building": "partner",
    "key": "lock",
    "observe": "eye",
    "wrench": "settings",
    "graph": "search",
    "notify": "bell",
}


# ---------------------------------------------------------------------------
# 2. Official Multi-Color Tech Stack & Platform Brand Logos (24x24 viewBox)
#    Pure vector primitives (<path>, <circle>, <ellipse>, <rect>, <polygon>)
#    with ZERO <text> tags for rock-solid cross-platform rendering.
# ---------------------------------------------------------------------------
TECH_LOGOS: Dict[str, List[str]] = {
    # --- C-End Channels & Mobile Platforms ---
    "wechat": [
        # Larger rear green bubble
        '<ellipse cx="9.6" cy="9.8" rx="7.6" ry="6.2" fill="#07C160"/>',
        '<polygon points="4.6,14.2 3.2,17.4 7.4,15.4" fill="#07C160"/>',
        '<circle cx="7.1" cy="8.7" r="1.05" fill="#FFFFFF"/>',
        '<circle cx="12.1" cy="8.7" r="1.05" fill="#FFFFFF"/>',
        # Foreground overlapping right green bubble
        '<ellipse cx="15.3" cy="14.7" rx="6.2" ry="5.1" fill="#07C160" stroke="#FFFFFF" stroke-width="1.2"/>',
        '<polygon points="18.6,18.4 20.6,20.9 16.5,19.4" fill="#07C160"/>',
        '<circle cx="13.5" cy="14.0" r="0.88" fill="#FFFFFF"/>',
        '<circle cx="17.1" cy="14.0" r="0.88" fill="#FFFFFF"/>',
    ],
    "miniprogram": [
        '<circle cx="12" cy="12" r="10.2" fill="#6467F0"/>',
        '<path d="M13.5 7.4a2.3 2.3 0 1 1 2.3 2.3h-2.3V14.3a2.3 2.3 0 1 1-2.3-2.3" '
        'fill="none" stroke="#FFFFFF" stroke-width="2.15" stroke-linecap="round" stroke-linejoin="round"/>',
        '<path d="M10.5 16.6a2.3 2.3 0 1 1-2.3-2.3h2.3V9.7a2.3 2.3 0 1 1 2.3 2.3" '
        'fill="none" stroke="#FFFFFF" stroke-width="2.15" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "ios": [
        '<path d="M15.6 5.2c.8-1 1.3-2.2 1.1-3.4-1.2.1-2.6.8-3.4 1.8-.7.8-1.3 2.1-1.1 3.3 1.3.1 2.6-.7 3.4-1.7Z" fill="#1E293B"/>',
        '<path d="M18.6 12.8c0-2.2 1.8-3.3 1.9-3.4-1-1.5-2.6-1.7-3.2-1.7-1.4-.1-2.7.8-3.4.8-.7 0-1.8-.8-3-.8-1.5 0-2.9.9-3.7 2.2-1.6 2.8-.4 6.9 1.1 9.1.8 1.1 1.7 2.3 2.9 2.3 1.1 0 1.6-.7 3-.7 1.4 0 1.8.7 3 .7 1.2 0 2-1.1 2.8-2.2.9-1.3 1.2-2.5 1.3-2.6-.1 0-2.7-1-2.7-3.7Z" fill="#1E293B"/>',
    ],
    "android": [
        '<path d="M6.4 13.4a5.6 5.6 0 0 1 11.2 0Z" fill="#3DDC84"/>',
        '<path d="M8.5 7.4 6.8 4.6M15.5 7.4l1.7-2.8" stroke="#3DDC84" stroke-width="1.6" stroke-linecap="round"/>',
        '<circle cx="9.6" cy="10.6" r="0.9" fill="#FFFFFF"/>',
        '<circle cx="14.4" cy="10.6" r="0.9" fill="#FFFFFF"/>',
        '<rect x="6.4" y="14.4" width="11.2" height="6.4" rx="1.6" fill="#3DDC84"/>',
        '<rect x="3.4" y="14.4" width="2.1" height="5.2" rx="1" fill="#3DDC84"/>',
        '<rect x="18.5" y="14.4" width="2.1" height="5.2" rx="1" fill="#3DDC84"/>',
    ],
    "harmonyos": [
        '<circle cx="12" cy="10.2" r="6.4" fill="none" stroke="#0A59F7" stroke-width="2.8"/>',
        '<path d="M6.5 19.6h11" stroke="#0A59F7" stroke-width="2.4" stroke-linecap="round"/>',
    ],
    "html5": [
        '<polygon points="3.5,2.5 20.5,2.5 19,19.2 12,21.5 5,19.2" fill="#E34F26"/>',
        '<polygon points="12,4.2 18.8,4.2 17.6,17.9 12,19.6" fill="#EF652A"/>',
        '<path d="M16.2 6.8H7.8l.5 4.4h7.3l-.5 4.5-3.1.9-3.1-.9-.2-2" '
        'fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>',
    ],

    # --- Frontend & Cross-Platform ---
    "react": [
        '<circle cx="12" cy="12" r="2.1" fill="#087EA4"/>',
        '<ellipse cx="12" cy="12" rx="9.5" ry="3.7" fill="none" stroke="#087EA4" stroke-width="1.5"/>',
        '<ellipse cx="12" cy="12" rx="9.5" ry="3.7" fill="none" stroke="#087EA4" stroke-width="1.5" transform="rotate(60 12 12)"/>',
        '<ellipse cx="12" cy="12" rx="9.5" ry="3.7" fill="none" stroke="#087EA4" stroke-width="1.5" transform="rotate(120 12 12)"/>',
    ],
    "vue": [
        '<polygon points="2.2,4 6.1,4 12,14.2 17.9,4 21.8,4 12,21" fill="#41B883"/>',
        '<polygon points="6.1,4 9.7,4 12,8 14.3,4 17.9,4 12,14.2" fill="#35495E"/>',
    ],
    "typescript": [
        '<rect x="2.2" y="2.2" width="19.6" height="19.6" rx="3.2" fill="#3178C6"/>',
        # Crisp vector "T"
        '<path d="M6.2 11.2h6.4M9.4 11.2v7.6" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round"/>',
        # Crisp vector "S"
        '<path d="M18.6 12.6c-.4-.9-1.3-1.4-2.4-1.4-1.3 0-2.2.7-2.2 1.7 0 2.2 4.8 1.2 4.8 4 0 1.2-1.1 2-2.6 2-1.3 0-2.3-.5-2.8-1.4" '
        'fill="none" stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="round"/>',
    ],
    "nextjs": [
        '<circle cx="12" cy="12" r="10" fill="#0F172A"/>',
        '<path d="M8.2 16.6V7.6l8.2 10.6" fill="none" stroke="#FFFFFF" stroke-width="2.0" stroke-linecap="round" stroke-linejoin="round"/>',
        '<path d="M15.8 7.6v5.2" stroke="#FFFFFF" stroke-width="2.0" stroke-linecap="round"/>',
    ],
    "flutter": [
        '<polygon points="13.8,2.5 4.2,12.1 7.2,15.1 19.8,2.5" fill="#42A5F5"/>',
        '<polygon points="13.8,11.3 8.6,16.5 11.6,19.5 19.8,11.3" fill="#29B6F6"/>',
        '<polygon points="11.6,19.5 14.6,22.2 19.8,22.2 14.6,16.5" fill="#0D47A1"/>',
    ],
    "vite": [
        '<polygon points="3.2,4.6 12,20.6 20.8,4.6 12,7.4" fill="#646CFF"/>',
        '<polygon points="14.8,2.4 9.5,11.4 12.6,11.4 10.8,18.2 17.6,8.6 14.1,8.6" fill="#FFD62E"/>',
    ],

    # --- Backend Languages & Microservice Frameworks ---
    "java": [
        # Steam curls
        '<path d="M10.4 8.2c-1-1.3 1.4-2.5.4-4.2M13.8 8.2c-.8-1.1 1.2-2.1.3-3.5" '
        'fill="none" stroke="#EA2D2E" stroke-width="1.6" stroke-linecap="round"/>',
        # Cup & handle
        '<path d="M6 10.6h9.2v4.3a4.2 4.2 0 0 1-4.2 4.2h-.8A4.2 4.2 0 0 1 6 14.9v-4.3Z" fill="#007396"/>',
        '<path d="M15.2 11.6h1.6a1.9 1.9 0 0 1 0 3.8h-1.6" fill="none" stroke="#007396" stroke-width="1.7"/>',
        '<ellipse cx="10.8" cy="20.4" rx="6.6" ry="1.3" fill="#007396"/>',
    ],
    "spring": [
        '<path d="M19.8 4.4c-3.2 0-7.2.4-10.3 2.5C5.7 9.4 4.2 13.7 5.4 17.5c1.1 2.7 4 4.2 7.2 4 4.8-.3 8.4-4.4 8.4-9.6 0-2.6-.4-5.4-1.2-7.5Z" fill="#6DB33F"/>',
        '<path d="M8.5 16.5c2.2-2.8 5.6-5.2 9.4-6.4" fill="none" stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="round"/>',
        '<circle cx="8.6" cy="16.5" r="1.3" fill="#FFFFFF"/>',
    ],
    "go": [
        '<path d="M2 9.2h3.4M1.5 12h3.2M2.5 14.8h2.8" stroke="#00ADD8" stroke-width="1.6" stroke-linecap="round"/>',
        '<path d="M12.6 9.8a3.4 3.4 0 1 0 .2 4.6V12h-2.4" fill="none" stroke="#00ADD8" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>',
        '<ellipse cx="18.8" cy="12" rx="3.1" ry="3.4" fill="none" stroke="#00ADD8" stroke-width="2.1"/>',
    ],
    "python": [
        # Blue top-left snake
        '<path d="M11.8 3.2c-3.5 0-3.3 1.5-3.3 1.5v1.8h4.5v.8H6.5S3.4 6.9 3.4 11.4c0 4.5 2.7 4.3 2.7 4.3h1.6v-2.2s-.1-2.7 2.7-2.7h4.6s2.5 0 2.5-2.4V5.6s.4-2.4-5.7-2.4Z" fill="#3776AB"/>',
        '<circle cx="9.6" cy="5.5" r="0.95" fill="#FFFFFF"/>',
        # Yellow bottom-right snake
        '<path d="M12.2 20.8c3.5 0 3.3-1.5 3.3-1.5v-1.8H11v-.8h6.5s3.1.4 3.1-4.1c0-4.5-2.7-4.3-2.7-4.3h-1.6v2.2s.1 2.7-2.7 2.7H9s-2.5 0-2.5 2.4v2.8s-.4 2.4 5.7 2.4Z" fill="#FFD43B"/>',
        '<circle cx="14.4" cy="18.5" r="0.95" fill="#FFFFFF"/>',
    ],
    "nodejs": [
        '<polygon points="12,2.2 20.5,7.1 20.5,16.9 12,21.8 3.5,16.9 3.5,7.1" fill="#339933"/>',
        '<path d="M8.5 15.6V8.4l7 7.2V8.4" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "rust": [
        '<circle cx="12" cy="12" r="8.4" fill="none" stroke="#1E293B" stroke-width="2.4" stroke-dasharray="2.6 1.8"/>',
        '<circle cx="12" cy="12" r="6.4" fill="#1E293B"/>',
        '<path d="M9.4 15.6V8.4h3.2a2.1 2.1 0 0 1 0 4.2H9.4m2.8 0 2.4 3" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "grpc": [
        '<rect x="2.2" y="4.5" width="19.6" height="15" rx="3.4" fill="#244C5A"/>',
        '<path d="M6.2 12c0-2.5 2-4.2 4.5-4.2h5.2l-2.4-2.1M17.8 12c0 2.5-2 4.2-4.5 4.2H8.1l2.4 2.1" '
        'fill="none" stroke="#00B2A9" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "graphql": [
        '<polygon points="12,3.2 19.6,7.6 19.6,16.4 12,20.8 4.4,16.4 4.4,7.6" fill="none" stroke="#E10098" stroke-width="1.6"/>',
        '<polygon points="12,3.8 19.2,16.2 4.8,16.2" fill="none" stroke="#E10098" stroke-width="1.5"/>',
        '<circle cx="12" cy="3.2" r="1.9" fill="#E10098"/>',
        '<circle cx="19.6" cy="7.6" r="1.9" fill="#E10098"/>',
        '<circle cx="19.6" cy="16.4" r="1.9" fill="#E10098"/>',
        '<circle cx="12" cy="20.8" r="1.9" fill="#E10098"/>',
        '<circle cx="4.4" cy="16.4" r="1.9" fill="#E10098"/>',
        '<circle cx="4.4" cy="7.6" r="1.9" fill="#E10098"/>',
    ],

    # --- Gateway, Service Mesh & Registry ---
    "nginx": [
        '<polygon points="12,2.2 20.5,7.1 20.5,16.9 12,21.8 3.5,16.9 3.5,7.1" fill="#009639"/>',
        '<path d="M8.4 16V8l7.2 8V8" fill="none" stroke="#FFFFFF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "kong": [
        '<polygon points="7.4,18.2 3.2,18.2 5.4,12.8 9.2,14.8" fill="#003459"/>',
        '<polygon points="9.8,5.2 15.8,3.6 19.6,8.2 14.2,11.6 8.2,10.2" fill="#00A98F"/>',
        '<polygon points="14.2,11.6 19.6,15.6 19.6,19.4 14.6,19.4 10.6,14.8" fill="#003459"/>',
    ],
    "apisix": [
        '<polygon points="12,2.8 20.8,19.6 16.4,19.6 12,10.8 7.6,19.6 3.2,19.6" fill="#E8433E"/>',
        '<polygon points="12,11.4 15.6,19.6 8.4,19.6" fill="#F59E0B"/>',
    ],
    "istio": [
        '<polygon points="12.5,2.5 19.2,16.5 12.5,15.5" fill="#466BB0"/>',
        '<polygon points="11.2,7.2 5.6,16.5 11.2,15.5" fill="#466BB0" fill-opacity="0.72"/>',
        '<polygon points="4.8,18.2 19.2,18.2 14.2,21.2 9.4,21.2" fill="#466BB0"/>',
    ],
    "envoy": [
        '<polygon points="12,2.4 20.2,7.2 20.2,16.8 12,21.6 3.8,16.8 3.8,7.2" fill="#AC6199"/>',
        '<path d="M15.8 8.4H9.4v7.2h6.4M9.4 12h5.2" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>',
    ],
    "nacos": [
        '<circle cx="12" cy="12" r="9.4" fill="#1890FF" fill-opacity="0.14"/>',
        '<path d="M7.2 16.6V7.4l9.6 9.2V7.4" fill="none" stroke="#1890FF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
        '<circle cx="7.2" cy="7.4" r="1.9" fill="#1890FF"/>',
        '<circle cx="16.8" cy="16.6" r="1.9" fill="#1890FF"/>',
        '<circle cx="16.8" cy="7.4" r="1.5" fill="#0EA5E9"/>',
        '<circle cx="7.2" cy="16.6" r="1.5" fill="#0EA5E9"/>',
    ],

    # --- Messaging, Streaming & Big Data ---
    "kafka": [
        '<line x1="8.4" y1="6.4" x2="8.4" y2="17.6" stroke="#231F20" stroke-width="2.1"/>',
        '<line x1="10.4" y1="10.6" x2="14.6" y2="7.5" stroke="#231F20" stroke-width="1.9"/>',
        '<line x1="10.4" y1="13.4" x2="14.6" y2="16.5" stroke="#231F20" stroke-width="1.9"/>',
        '<circle cx="8.4" cy="4.4" r="2.2" fill="#FFFFFF" stroke="#231F20" stroke-width="2.0"/>',
        '<circle cx="8.4" cy="12" r="2.6" fill="#FFFFFF" stroke="#231F20" stroke-width="2.1"/>',
        '<circle cx="8.4" cy="19.6" r="2.2" fill="#FFFFFF" stroke="#231F20" stroke-width="2.0"/>',
        '<circle cx="16.5" cy="6.2" r="2.2" fill="#FFFFFF" stroke="#231F20" stroke-width="2.0"/>',
        '<circle cx="16.5" cy="17.8" r="2.2" fill="#FFFFFF" stroke="#231F20" stroke-width="2.0"/>',
    ],
    "rocketmq": [
        '<circle cx="12" cy="12" r="9.6" fill="#D77310"/>',
        '<path d="M16.6 6.8c-3.4.3-6.6 2.1-8.5 5.2l3.8 3.8c3.1-1.9 4.9-5.1 5.2-8.5l-.5-.5Z" fill="#FFFFFF"/>',
        '<circle cx="13.2" cy="10.6" r="1.3" fill="#D77310"/>',
        '<path d="M7.6 14.4 5.8 18.2l3.8-1.8" fill="#FDE68A"/>',
    ],
    "rabbitmq": [
        '<rect x="3.4" y="9.8" width="17.2" height="10.8" rx="2.2" fill="#FF6600"/>',
        '<rect x="3.4" y="3.4" width="3.5" height="8" rx="1.2" fill="#FF6600"/>',
        '<rect x="9.6" y="3.4" width="3.5" height="8" rx="1.2" fill="#FF6600"/>',
        '<rect x="13.8" y="13.4" width="3.6" height="3.6" rx="0.9" fill="#FFFFFF"/>',
    ],
    "flink": [
        '<circle cx="12" cy="12" r="9.8" fill="#E6526F"/>',
        '<path d="M15.8 7.6c-2.6-1-5.8.2-6.8 2.8-.9 2.3.2 4.8 2.4 5.7 1.8.7 3.8-.1 4.4-1.8.5-1.3-.1-2.7-1.4-3.1-1-.3-2 .2-2.2 1.1" '
        'fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"/>',
    ],
    "spark": [
        '<polygon points="12,2.2 14.3,9.1 21.4,9.6 15.8,14 17.7,21 12,17 6.3,21 8.2,14 2.6,9.6 9.7,9.1" fill="#E25A1C"/>',
        '<circle cx="12" cy="12.2" r="2.1" fill="#FFFFFF"/>',
    ],

    # --- Databases, Cache, Vector & Object Storage ---
    "mysql": [
        '<ellipse cx="12" cy="6.2" rx="7.6" ry="2.8" fill="#00758F"/>',
        '<path d="M4.4 6.2v11.2c0 1.6 3.4 2.9 7.6 2.9s7.6-1.3 7.6-2.9V6.2" fill="#00758F" fill-opacity="0.88"/>',
        '<path d="M4.4 11.8c0 1.5 3.4 2.7 7.6 2.7s7.6-1.2 7.6-2.7" fill="none" stroke="#FFFFFF" stroke-width="1.4"/>',
        '<path d="M9.6 8.8c1.8-2.2 4.5-2.6 6.2-1.2" fill="none" stroke="#F29111" stroke-width="2.0" stroke-linecap="round"/>',
    ],
    "postgresql": [
        '<path d="M12.2 3.8c-4.4 0-7.6 2.8-7.6 6.8 0 3 1.7 5.2 4.1 6.2v3.6h3.2v-2.8c.4.1.9.1 1.4.1 2.2 0 3.7-1 4.5-2.2.4 1.6 1.2 3.2 2.4 3.2 1 0 1.3-1.1 1-2.5-.5-2.4-.7-5-.7-6.6 0-3.4-3.2-5.8-8.3-5.8Z" fill="#336791"/>',
        '<circle cx="10.1" cy="9.6" r="1.2" fill="#FFFFFF"/>',
        '<path d="M14.8 11.4c1.2.4 2 1.8 1.8 4.4" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round"/>',
    ],
    "redis": [
        # Bottom layer
        '<polygon points="12,13.6 21,16.8 12,20.2 3,16.8" fill="#A41E11"/>',
        # Middle layer
        '<polygon points="12,9.8 21,13 12,16.4 3,13" fill="#C62828"/>',
        # Top layer
        '<polygon points="12,5.6 21,8.8 12,12.2 3,8.8" fill="#DC382D"/>',
        # Iconic white top geometric marks
        '<circle cx="12" cy="7.8" r="1.15" fill="#FFFFFF"/>',
        '<polygon points="7.6,8.7 9.4,8.2 9.4,9.6" fill="#FFFFFF"/>',
        '<rect x="14.2" y="8.0" width="2.2" height="1.5" rx="0.3" fill="#FFFFFF"/>',
    ],
    "mongodb": [
        '<path d="M12 2.4c-3.9 4.2-5.6 8.2-5.2 12.2.3 2.7 2.2 4.8 4.7 5.6l.5 1.8.5-1.8c2.5-.8 4.4-2.9 4.7-5.6.4-4-1.3-8-5.2-12.2Z" fill="#47A248"/>',
        '<path d="M12 2.4c3.9 4.2 5.6 8.2 5.2 12.2-.3 2.7-2.2 4.8-4.7 5.6L12 20.2V2.4Z" fill="#3F9142"/>',
        '<line x1="12" y1="9.2" x2="12" y2="21.6" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round"/>',
    ],
    "elasticsearch": [
        '<path d="M4.2 9.4A8.2 8.2 0 0 1 18.8 6.4L15.4 9.4H4.2Z" fill="#FED10A"/>',
        '<rect x="3.2" y="10.2" width="15.8" height="3.6" rx="1.8" fill="#00BFB3"/>',
        '<path d="M4.2 14.6h11.2l3.4 3a8.2 8.2 0 0 1-14.6-3Z" fill="#005571"/>',
    ],
    "clickhouse": [
        '<rect x="3.2" y="4.2" width="2.4" height="11.6" rx="0.5" fill="#FFCC00"/>',
        '<rect x="3.2" y="16.4" width="2.4" height="3.4" rx="0.5" fill="#FF0000"/>',
        '<rect x="7.2" y="4.2" width="2.4" height="15.6" rx="0.5" fill="#FFCC00"/>',
        '<rect x="11.2" y="4.2" width="2.4" height="15.6" rx="0.5" fill="#FFCC00"/>',
        '<rect x="15.2" y="4.2" width="2.4" height="15.6" rx="0.5" fill="#FFCC00"/>',
        '<rect x="19.2" y="9.8" width="2.0" height="4.4" rx="0.5" fill="#FFCC00"/>',
    ],
    "milvus": [
        '<path d="M3 14.5 9.2 6.8l3 4.8-5.4 6.2L3 14.5Z" fill="#00A1EA"/>',
        '<path d="M11.6 11.4 16.4 5.4l4.6 7.8-4.8 4.4-4.6-6.2Z" fill="#0066CC"/>',
    ],
    "minio": [
        '<rect x="2.4" y="2.4" width="19.2" height="19.2" rx="4" fill="#C72C48"/>',
        '<path d="M6.4 16.4V8.2l5.6 5.4 5.6-5.4v8.2" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    ],

    # --- Cloud-Native, Containers & IaC ---
    "kubernetes": [
        '<polygon points="12,2 19.8,5.8 21.7,14.2 16.3,21 7.7,21 2.3,14.2 4.2,5.8" fill="#326CE5"/>',
        '<circle cx="12" cy="12" r="4.6" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>',
        '<circle cx="12" cy="12" r="1.6" fill="#FFFFFF"/>',
        '<path d="M12 5.4v4.8M17.2 8.2l-3.9 2.9M18.4 13.8l-4.8-1.1M15.1 18.2l-2.3-4.6M8.9 18.2l2.3-4.6M5.6 13.8l4.8-1.1M6.8 8.2l3.9 2.9" '
        'stroke="#FFFFFF" stroke-width="1.45" stroke-linecap="round"/>',
    ],
    "docker": [
        # Stacked container squares
        '<rect x="6.2" y="9.0" width="2.3" height="2.2" rx="0.3" fill="#2496ED"/>',
        '<rect x="9.1" y="9.0" width="2.3" height="2.2" rx="0.3" fill="#2496ED"/>',
        '<rect x="12.0" y="9.0" width="2.3" height="2.2" rx="0.3" fill="#2496ED"/>',
        '<rect x="9.1" y="6.2" width="2.3" height="2.2" rx="0.3" fill="#2496ED"/>',
        '<rect x="12.0" y="6.2" width="2.3" height="2.2" rx="0.3" fill="#2496ED"/>',
        # Whale hull + tail
        '<path d="M2.6 12.6h13.6c1.2-.2 2.4-.9 3-2.1 1 .5 1.8 1.5 1.6 2.8-.3 1.7-1.9 2.5-3.4 2.5-.8 2.6-3.7 4.2-7.4 4.2-4.4 0-7.4-2.8-7.4-7.4Z" fill="#2496ED"/>',
        '<circle cx="7.4" cy="15.2" r="0.85" fill="#FFFFFF"/>',
    ],
    "helm": [
        '<circle cx="12" cy="12" r="9.6" fill="#0F1689"/>',
        '<circle cx="12" cy="12" r="4.8" fill="none" stroke="#FFFFFF" stroke-width="1.7"/>',
        '<circle cx="12" cy="12" r="1.5" fill="#FFFFFF"/>',
        '<path d="M12 4.8v14.4M4.8 12h14.4M6.9 6.9l10.2 10.2M17.1 6.9 6.9 17.1" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round"/>',
    ],
    "terraform": [
        '<polygon points="3.2,4.2 9.4,7.8 9.4,14.6 3.2,11" fill="#7B42BC"/>',
        '<polygon points="10.4,7.8 16.6,11.4 16.6,18.2 10.4,14.6" fill="#5C4EE5"/>',
        '<polygon points="10.4,15.6 16.6,19.2 16.6,22 10.4,18.4" fill="#7B42BC"/>',
        '<polygon points="17.6,7.8 21.4,5.6 21.4,12.4 17.6,14.6" fill="#4040B2"/>',
    ],
    "linux": [
        '<ellipse cx="12" cy="13.2" rx="6.2" ry="7.6" fill="#1E293B"/>',
        '<ellipse cx="12" cy="14.6" rx="3.8" ry="5.0" fill="#FFFFFF"/>',
        '<circle cx="10.1" cy="8.4" r="1.1" fill="#FFFFFF"/>',
        '<circle cx="13.9" cy="8.4" r="1.1" fill="#FFFFFF"/>',
        '<polygon points="10.4,10.2 13.6,10.2 12,12.2" fill="#F59E0B"/>',
        '<ellipse cx="9.2" cy="20.4" rx="2.4" ry="1.2" fill="#F59E0B"/>',
        '<ellipse cx="14.8" cy="20.4" rx="2.4" ry="1.2" fill="#F59E0B"/>',
    ],

    # --- Observability, CI/CD & Security ---
    "prometheus": [
        '<circle cx="12" cy="12" r="9.6" fill="#E6522C"/>',
        '<path d="M12 5.4c1.8 2.4 3.4 4.2 3.4 6.6a3.4 3.4 0 1 1-6.8 0c0-2.4 1.6-4.2 3.4-6.6Z" fill="#FFFFFF"/>',
        '<path d="M7.6 16.8h8.8M9.2 19.2h5.6" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round"/>',
    ],
    "grafana": [
        '<circle cx="12" cy="12" r="9.2" fill="none" stroke="#F46800" stroke-width="2.4" stroke-dasharray="3.2 1.8"/>',
        '<path d="M12 5.6a6.4 6.4 0 1 1-5.6 9.5 4.4 4.4 0 1 0 6.8-5.2" fill="none" stroke="#F46800" stroke-width="2.2" stroke-linecap="round"/>',
        '<circle cx="12" cy="12" r="2.1" fill="#FDBB2D"/>',
    ],
    "opentelemetry": [
        '<path d="m6.2 14.8 8.6-8.6 3 3-8.6 8.6Z" fill="#425CC7"/>',
        '<circle cx="17.8" cy="6.2" r="2.6" fill="#F5A800"/>',
        '<circle cx="7.4" cy="16.6" r="2.8" fill="#FFFFFF" stroke="#425CC7" stroke-width="2.0"/>',
    ],
    "jenkins": [
        '<circle cx="12" cy="12" r="9.6" fill="#D24939"/>',
        '<circle cx="12" cy="9.4" r="3.4" fill="#FFFFFF"/>',
        '<path d="M6.8 18.2c.6-2.8 2.6-4.2 5.2-4.2s4.6 1.4 5.2 4.2" fill="#335061"/>',
        '<polygon points="9.6,14.6 12,16.1 14.4,14.6 14.4,17.4 12,16.1 9.6,17.4" fill="#D24939"/>',
    ],
    "gitlab": [
        '<polygon points="12,20.8 15.6,10.2 8.4,10.2" fill="#E24329"/>',
        '<polygon points="12,20.8 8.4,10.2 3.4,10.2" fill="#FC6D26"/>',
        '<polygon points="12,20.8 15.6,10.2 20.6,10.2" fill="#FC6D26"/>',
        '<polygon points="3.4,10.2 2.2,13.8 12,20.8" fill="#FCA326"/>',
        '<polygon points="20.6,10.2 21.8,13.8 12,20.8" fill="#FCA326"/>',
        '<polygon points="3.4,10.2 5.6,3.4 8.4,10.2" fill="#E24329"/>',
        '<polygon points="20.6,10.2 18.4,3.4 15.6,10.2" fill="#E24329"/>',
    ],
    "github": [
        '<circle cx="12" cy="12" r="9.8" fill="#181717"/>',
        '<path d="M9.6 19.6v-2.1c-2.6.5-3.2-1.1-3.2-1.1-.4-1-1-1.3-1-1.3-.8-.6.1-.6.1-.6.9.1 1.4.9 1.4.9.8 1.4 2.1 1 2.7.8.1-.6.3-1 .6-1.2-2.1-.2-4.3-1-4.3-4.6 0-1 .4-1.9 1-2.5-.1-.2-.4-1.2.1-2.5 0 0 .8-.3 2.6 1a9 9 0 0 1 4.8 0c1.8-1.3 2.6-1 2.6-1 .5 1.3.2 2.3.1 2.5.6.6 1 1.5 1 2.5 0 3.6-2.2 4.4-4.3 4.6.3.3.6.9.6 1.8v2.7" fill="#FFFFFF"/>',
    ],

    # --- AI / LLM / Agent Stack ---
    "pytorch": [
        '<path d="M17.2 8.2a7.2 7.2 0 1 1-5.2-2.4v-3" fill="none" stroke="#EE4C2C" stroke-width="2.6" stroke-linecap="round"/>',
        '<circle cx="15.4" cy="5.6" r="1.65" fill="#EE4C2C"/>',
    ],
    "langchain": [
        '<circle cx="12" cy="12" r="9.6" fill="#1C3C3C"/>',
        '<path d="M8.6 14.2 6.8 12.4a2.5 2.5 0 0 1 3.5-3.5l1.2 1.2M15.4 9.8l1.8 1.8a2.5 2.5 0 0 1-3.5 3.5l-1.2-1.2M10.4 13.6l3.2-3.2" '
        'fill="none" stroke="#10B981" stroke-width="2.0" stroke-linecap="round"/>',
    ],
    "openai": [
        '<circle cx="12" cy="12" r="9.6" fill="#10A37F"/>',
        '<polygon points="12,5.6 17.5,8.8 17.5,15.2 12,18.4 6.5,15.2 6.5,8.8" fill="none" stroke="#FFFFFF" stroke-width="1.7"/>',
        '<polygon points="12,8.4 15.1,10.2 15.1,13.8 12,15.6 8.9,13.8 8.9,10.2" fill="none" stroke="#FFFFFF" stroke-width="1.5"/>',
    ],
    "llm": [
        '<circle cx="12" cy="12" r="9.6" fill="#4F46E5"/>',
        '<path d="M12 5.4 13.9 10.1 18.6 12 13.9 13.9 12 18.6 10.1 13.9 5.4 12 10.1 10.1 12 5.4Z" fill="#FFFFFF"/>',
    ],
    "vllm": [
        '<rect x="2.4" y="2.4" width="19.2" height="19.2" rx="4.2" fill="#2563EB"/>',
        '<path d="M6.4 7.4 11.4 17.2 14.6 10.6" fill="none" stroke="#FFFFFF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
        '<polygon points="16.2,6.2 13.2,11.6 15.6,11.6 14.2,17.2 18.8,10.4 16.2,10.4" fill="#F59E0B"/>',
    ],
    "mcp": [
        '<circle cx="12" cy="12" r="9.6" fill="#1E293B"/>',
        '<path d="M7.2 15.4V10a2.4 2.4 0 0 1 4.8 0v4.8M12 10a2.4 2.4 0 0 1 4.8 0v5.4" '
        'fill="none" stroke="#93C5FD" stroke-width="2.0" stroke-linecap="round"/>',
    ],
}

TECH_LOGO_ALIASES: Dict[str, str] = {
    "wx": "wechat",
    "weixin": "wechat",
    "mp": "miniprogram",
    "miniapp": "miniprogram",
    "wechat-mini": "miniprogram",
    "apple": "ios",
    "harmony": "harmonyos",
    "h5": "html5",
    "html": "html5",
    "reactjs": "react",
    "vuejs": "vue",
    "ts": "typescript",
    "next": "nextjs",
    "springboot": "spring",
    "spring-boot": "spring",
    "golang": "go",
    "py": "python",
    "node": "nodejs",
    "js": "nodejs",
    "k8s": "kubernetes",
    "pg": "postgresql",
    "postgres": "postgresql",
    "es": "elasticsearch",
    "elastic": "elasticsearch",
    "mongo": "mongodb",
    "ch": "clickhouse",
    "rmq": "rocketmq",
    "rabbit": "rabbitmq",
    "otel": "opentelemetry",
    "prom": "prometheus",
    "gpt": "openai",
    "chatgpt": "openai",
}


def resolve_visual_mark(name: str) -> Optional[Tuple[str, str]]:
    """Resolve an icon or official tech logo name to `("logo"|"icon", canonical_key)`."""
    if not name:
        return None
    raw = str(name).strip().lower()
    if raw.startswith("logo:"):
        key = raw[5:].strip()
        key = TECH_LOGO_ALIASES.get(key, key)
        return ("logo", key) if key in TECH_LOGOS else None
    if raw.startswith("icon:"):
        key = raw[5:].strip()
        key = UI_ICON_ALIASES.get(key, key)
        return ("icon", key) if key in UI_ICONS else None

    # Default priority: exact UI icon or official tech logo
    if raw in TECH_LOGOS:
        return ("logo", raw)
    if raw in TECH_LOGO_ALIASES:
        return ("logo", TECH_LOGO_ALIASES[raw])
    if raw in UI_ICONS:
        return ("icon", raw)
    if raw in UI_ICON_ALIASES:
        return ("icon", UI_ICON_ALIASES[raw])
    return None


def get_brand_logo_colors() -> Set[str]:
    """Return lowercase hex color set used inside official `TECH_LOGOS`."""
    colors: Set[str] = set()
    for shapes in TECH_LOGOS.values():
        for snippet in shapes:
            for m in _HEX_RE.finditer(snippet):
                colors.add(m.group(0).lower())
    return colors
