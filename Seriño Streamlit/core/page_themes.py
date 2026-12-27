"""Per-page visual identities, badges, narrative copy, and client-side theme sync."""

import json

import streamlit as st
import streamlit.components.v1 as components

from core.site import page_by_key


PAGE_IDENTITIES = {
    "home": {
        "chapter": "Workbench",
        "accent": "#3b82f6",
        "header_bg": "linear-gradient(90deg, #0b1120, #10244a)",
        "banner_bg": "linear-gradient(120deg, #0f172a, #1e3a8a)",
        "story": "One desk for calculators, references, and deliberate play.",
    },
    "unit": {
        "chapter": "Metrology",
        "accent": "#38bdf8",
        "header_bg": "linear-gradient(90deg, #0b1628, #12315e)",
        "banner_bg": "linear-gradient(120deg, #0c223d, #0e7490)",
        "story": "Convert standards cleanly before a decimal slips.",
    },
    "currency": {
        "chapter": "FX Desk",
        "accent": "#22c55e",
        "header_bg": "linear-gradient(90deg, #0a1f18, #113b2d)",
        "banner_bg": "linear-gradient(120deg, #0b291f, #15803d)",
        "story": "Compare relative value across borders at a glance.",
    },
    "bmi": {
        "chapter": "Vitals",
        "accent": "#10b981",
        "header_bg": "linear-gradient(90deg, #0d211d, #153b34)",
        "banner_bg": "linear-gradient(120deg, #0e2a25, #0f766e)",
        "story": "A baseline screening ratio—never the whole portrait.",
    },
    "periodic_table": {
        "chapter": "Matter Lab",
        "accent": "#06b6d4",
        "header_bg": "linear-gradient(90deg, #081e26, #0f3b4a)",
        "banner_bg": "linear-gradient(120deg, #092530, #155e75)",
        "story": "118 elements arranged by repeating atomic symmetry.",
    },
    "flags": {
        "chapter": "Cartography",
        "accent": "#f97316",
        "header_bg": "linear-gradient(90deg, #1b1526, #352342)",
        "banner_bg": "linear-gradient(120deg, #271b36, #9a3412)",
        "story": "Heraldry, borders, and proportions distilled into memory.",
    },
    "chess": {
        "chapter": "Boardroom",
        "accent": "#eab308",
        "header_bg": "linear-gradient(90deg, #211711, #3d281b)",
        "banner_bg": "linear-gradient(120deg, #291c14, #854d0e)",
        "story": "Spot the geometry, punish the loose piece, finish cleanly.",
    },
    "pokemon": {
        "chapter": "Field Archive",
        "accent": "#ef4444",
        "header_bg": "linear-gradient(90deg, #261016, #471924)",
        "banner_bg": "linear-gradient(120deg, #2f121b, #991b1b)",
        "story": "Matchups, habitats, and evolution chains in one index.",
    },
    "sudoku": {
        "chapter": "Deduction Ledger",
        "accent": "#6366f1",
        "header_bg": "linear-gradient(90deg, #131629, #23294d)",
        "banner_bg": "linear-gradient(120deg, #171c38, #3730a3)",
        "story": "Forced logic only—every cell earned by elimination.",
    },
    "profile": {
        "chapter": "Operator Log",
        "accent": "#c084fc",
        "header_bg": "linear-gradient(90deg, #1a1524, #2f2442)",
        "banner_bg": "linear-gradient(120deg, #231a33, #6b21a8)",
        "story": "Identity, credentials, and notes from the builder.",
    },
}


def get_page_identity(page_key: str) -> dict:
    return PAGE_IDENTITIES.get(page_key, PAGE_IDENTITIES["home"])


def sync_parent_theme_js(page_key: str, meta: dict) -> None:
    payload = json.dumps({
        "pageKey": page_key,
        "chapter": meta["chapter"],
        "accent": meta["accent"],
        "headerBg": meta["header_bg"],
    })
    components.html(
        f"""
        <script>
        (() => {{
            const cfg = {payload};
            const doc = window.parent?.document;
            if (!doc) return;
            const root = doc.documentElement;
            root.style.setProperty("--page-accent", cfg.accent);
            root.style.setProperty("--chrome-header-bg", cfg.headerBg);
            root.dataset.hubPage = cfg.pageKey;
            root.dataset.hubChapter = cfg.chapter;
            window.parent?.postMessage(
                {{ type: "HUB_PAGE_CHANGED", pageKey: cfg.pageKey, chapter: cfg.chapter }},
                "*"
            );
        }})();
        </script>
        """,
        height=0,
        width=0,
    )


def render_page_identity(page_key: str, *, show_banner: bool = True) -> None:
    meta = get_page_identity(page_key)
    page = page_by_key(page_key) or {}
    icon = page.get("icon", "⚙️")
    title = page.get("title", "The Engineer's Hub")

    st.markdown(
        f"""
        <style>
            :root {{
                --page-accent: {meta["accent"]};
                --chrome-header-bg: {meta["header_bg"]};
            }}
            .hub-page-identity {{
                background: {meta["banner_bg"]};
                border: 1px solid color-mix(in srgb, {meta["accent"]} 45%, transparent);
                border-radius: 18px;
                padding: 20px 24px;
                margin: 18px 0 20px;
                color: #f8fafc;
            }}
            .hub-page-kicker {{
                font-size: 0.74rem;
                font-weight: 800;
                letter-spacing: 0.16em;
                text-transform: uppercase;
                color: {meta["accent"]};
            }}
            .hub-page-title {{
                margin: 4px 0 6px;
                font-size: 1.75rem;
                font-weight: 800;
                line-height: 1.2;
            }}
            .hub-page-story {{
                margin: 0;
                color: #cbd5e1;
                font-size: 0.96rem;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    sync_parent_theme_js(page_key, meta)

    if show_banner:
        st.markdown(
            f"""
            <div class="hub-page-identity">
                <div class="hub-page-kicker">THE ENGINEER'S HUB · {meta["chapter"]}</div>
                <h1 class="hub-page-title">{icon} {title}</h1>
                <p class="hub-page-story">{meta["story"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
