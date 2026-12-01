"""
AI-Powered Crop Disease Advisor for Small Farmers
Award-Winning Botanical AI SaaS Interface.

Design System:
  - Deep Forest Green:       #123C2E
  - Primary Botanical Green: #26734D
  - Fresh Accent Green:      #8EBF78
  - Soft Sage Green:         #7D9D8B & #A8C5B5
  - Light Sage Backgrounds:  #EBF2EE & #F4F7F4
  - Warm Off-White Canvas:   #F8F9F5
  - Crisp White Surface:     #FFFFFF
  - Dark Charcoal Text:      #17251D
  - Muted Moss Text:         #5A6B60
  - Subtle Borders:          #E2E7DF & #CCD5C8
"""

import os
import json
import base64
from PIL import Image
import streamlit as st

# Import verified backend modules (read-only, untouched)
from utils.prediction import get_predictor
from utils.disease_info import get_all_classes, get_disease_info

# ==============================================================================
# 1. Page Configuration
# ==============================================================================
st.set_page_config(
    page_title="AgriAdvisor AI | Precision Crop Healthcare",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Navigation state management
if "page" not in st.session_state:
    st.session_state["page"] = "Home"

def navigate_to(page_name: str):
    st.session_state["page"] = page_name

# Active specimen state management
if "active_source" not in st.session_state:
    st.session_state["active_source"] = None
if "selected_sample_key" not in st.session_state:
    st.session_state["selected_sample_key"] = "-- Select a test image --"


# ==============================================================================
# 2. Image Asset Helpers (Local Base64 for Zero Latency & Zero Broken Links)
# ==============================================================================
def get_base64_image(image_path: str) -> str:
    """Encodes a local image to base64 for reliable, zero-latency HTML rendering."""
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            data = f.read()
        ext = os.path.splitext(image_path)[1].lstrip(".").lower()
        if ext == "jpg":
            ext = "jpeg"
        return f"data:image/{ext};base64,{base64.b64encode(data).decode()}"
    return ""

HERO_LEAF_B64 = get_base64_image(os.path.join("assets", "ui", "hero_leaf.jpg"))
PEPPER_B64 = get_base64_image(os.path.join("assets", "ui", "pepper_crop.jpg"))
POTATO_B64 = get_base64_image(os.path.join("assets", "ui", "potato_crop.jpg"))
TOMATO_B64 = get_base64_image(os.path.join("assets", "ui", "tomato_crop.jpg"))


# ==============================================================================
# 3. Botanical SaaS Design System & Global CSS Styling
# ==============================================================================
st.markdown("""
<style>
    /* Google Fonts: Plus Jakarta Sans (body/UI) & Outfit (editorial headings) */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800;900&display=swap');

    :root {
        --forest-dark: #123C2E;
        --forest-deep: #0D2D22;
        --botanical-green: #26734D;
        --botanical-hover: #1B5639;
        --fresh-accent: #8EBF78;
        --sage-soft: #7D9D8B;
        --sage-medium: #A8C5B5;
        --sage-light: #EBF2EE;
        --sage-surface: #F4F7F4;
        --offwhite-canvas: #F8F9F5;
        --white-card: #FFFFFF;
        --text-charcoal: #17251D;
        --text-muted: #5A6B60;
        --border-subtle: #E2E7DF;
        --border-medium: #CCD5C8;
        --shadow-soft: 0 4px 20px -2px rgba(18, 60, 46, 0.05), 0 2px 6px -1px rgba(18, 60, 46, 0.03);
        --shadow-elevated: 0 16px 36px -8px rgba(18, 60, 46, 0.10), 0 4px 12px -2px rgba(18, 60, 46, 0.04);
        --radius-lg: 20px;
        --radius-md: 14px;
        --radius-sm: 8px;
    }

    /* Global Base Typography & Canvas */
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        -webkit-font-smoothing: antialiased;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif !important;
        color: var(--forest-dark) !important;
        font-weight: 700 !important;
        letter-spacing: -0.025em;
    }

    .stApp {
        background-color: var(--offwhite-canvas) !important;
        color: var(--text-charcoal) !important;
    }

    .stApp p:not(.cta-banner p):not(.cta-banner *), .stApp label, .stApp span:not([class*="badge"]):not(section[data-testid="stSidebar"] span):not(.cta-banner span):not(.cta-banner-title span):not(.cta-banner-desc span) {
        color: var(--text-charcoal);
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    footer {visibility: hidden;}

    /* =========================================================================
       1. SIDEBAR - Deep Forest Green with High Contrast White & Sage Highlights
       ========================================================================= */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #123C2E 0%, #0D2D22 100%) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
        padding-top: 1.5rem;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] h5,
    section[data-testid="stSidebar"] h6 {
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div {
        color: #E2EBE5 !important;
    }

    section[data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.12) !important;
    }

    /* Sidebar Navigation Radio Buttons */
    section[data-testid="stSidebar"] .stRadio > div {
        background: transparent !important;
        gap: 6px;
    }

    section[data-testid="stSidebar"] .stRadio label {
        background-color: transparent !important;
        padding: 10px 14px !important;
        border-radius: 12px !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
        cursor: pointer;
        border: 1px solid transparent !important;
    }

    section[data-testid="stSidebar"] .stRadio label:hover {
        background-color: rgba(255, 255, 255, 0.08) !important;
        border-color: rgba(142, 191, 120, 0.3) !important;
    }

    section[data-testid="stSidebar"] .stRadio label span {
        color: #FFFFFF !important;
        font-weight: 500;
        font-size: 0.95rem;
    }

    /* Top Brand Header */
    .brand-container {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0 0 22px 4px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 22px;
    }

    .brand-icon {
        width: 42px;
        height: 42px;
        background: linear-gradient(135deg, #26734D 0%, #8EBF78 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        box-shadow: 0 4px 12px rgba(38, 115, 77, 0.4);
    }

    .brand-title {
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.35rem !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
        margin: 0 !important;
        letter-spacing: -0.02em;
    }

    .brand-badge {
        font-size: 0.72rem;
        color: #8EBF78 !important;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 700;
    }

    /* =========================================================================
       2. MODERN CARD ARCHITECTURE & HOVER ELEVATION
       ========================================================================= */
    .saas-card {
        background: var(--white-card);
        border-radius: var(--radius-lg);
        padding: 28px;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
        height: 100%;
        position: relative;
    }

    .saas-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-elevated);
        border-color: var(--sage-medium);
    }

    .saas-card-icon {
        width: 48px;
        height: 48px;
        border-radius: 12px;
        background: var(--sage-light);
        color: var(--botanical-green) !important;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        margin-bottom: 18px;
        border: 1px solid rgba(125, 157, 139, 0.25);
    }

    .saas-card-title {
        font-size: 1.22rem !important;
        font-weight: 700 !important;
        color: var(--forest-dark) !important;
        margin: 0 0 8px 0 !important;
    }

    .saas-card-desc {
        color: var(--text-muted) !important;
        font-size: 0.94rem;
        line-height: 1.6;
        margin: 0;
    }

    /* =========================================================================
       3. HERO SECTION - Editorial Botanical Split
       ========================================================================= */
    .hero-wrapper {
        display: grid;
        grid-template-columns: 1.2fr 0.8fr;
        gap: 36px;
        background: var(--white-card);
        border-radius: 28px;
        padding: 50px;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        margin-bottom: 36px;
        align-items: center;
        overflow: hidden;
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: var(--sage-light);
        border: 1px solid rgba(125, 157, 139, 0.35);
        color: var(--botanical-green) !important;
        padding: 6px 14px;
        border-radius: 100px;
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 16px;
    }

    .hero-headline {
        font-size: 3.2rem !important;
        font-weight: 800 !important;
        color: var(--forest-dark) !important;
        line-height: 1.1;
        margin: 0 0 16px 0 !important;
        letter-spacing: -0.035em;
    }

    .hero-description {
        font-size: 1.12rem !important;
        color: var(--text-muted) !important;
        line-height: 1.65;
        margin-bottom: 28px !important;
        max-width: 550px;
    }

    .hero-image-box {
        position: relative;
        border-radius: 22px;
        overflow: hidden;
        box-shadow: 0 16px 40px -12px rgba(18, 60, 46, 0.22);
        height: 100%;
        max-height: 380px;
        border: 1px solid rgba(18, 60, 46, 0.08);
    }

    .hero-image-box img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
        transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .hero-image-box:hover img {
        transform: scale(1.03);
    }

    /* Crop Showcase Cards */
    .crop-card {
        background: var(--white-card);
        border-radius: var(--radius-lg);
        overflow: hidden;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        height: 100%;
    }

    .crop-card:hover {
        transform: translateY(-5px);
        box-shadow: var(--shadow-elevated);
        border-color: var(--botanical-green);
    }

    .crop-card-img {
        width: 100%;
        height: 160px;
        object-fit: cover;
        display: block;
    }

    .crop-card-body {
        padding: 22px;
    }

    .crop-pill {
        display: inline-block;
        background: var(--sage-light);
        color: var(--botanical-green) !important;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-right: 6px;
        margin-bottom: 6px;
        border: 1px solid rgba(125, 157, 139, 0.3);
    }

    /* Step Process Pipeline */
    .step-node {
        background: var(--white-card);
        border-radius: 18px;
        padding: 26px;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        position: relative;
        height: 100%;
    }

    .step-number {
        font-size: 0.8rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        color: var(--botanical-green) !important;
        text-transform: uppercase;
        margin-bottom: 10px;
        display: block;
    }

    /* Bottom CTA Banner */
    .cta-banner {
        background: linear-gradient(135deg, #123C2E 0%, #1A5440 100%);
        border-radius: 24px;
        padding: 40px 48px;
        color: #FFFFFF !important;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 16px 36px -10px rgba(18, 60, 46, 0.3);
    }

    .cta-banner h2,
    .cta-banner-title,
    .cta-banner h2 *,
    .cta-banner-title *,
    .cta-banner span[data-heading-text],
    .cta-banner p,
    .cta-banner p *,
    .cta-banner-desc,
    .cta-banner-desc * {
        color: #FFFFFF !important;
    }

    /* =========================================================================
       4. WORKBENCH & UPLOADER STYLING
       ========================================================================= */
    div[data-testid="stFileUploader"] {
        background: var(--white-card) !important;
        border-radius: var(--radius-lg) !important;
        padding: 24px !important;
        border: 2px dashed var(--border-medium) !important;
        box-shadow: var(--shadow-soft) !important;
        transition: all 0.2s ease !important;
    }

    div[data-testid="stFileUploader"]:hover {
        border-color: var(--botanical-green) !important;
        background: #FAFCF9 !important;
    }

    div[data-testid="stFileUploader"] section {
        background: var(--sage-surface) !important;
        border-radius: var(--radius-md) !important;
        padding: 20px !important;
    }

    div[data-testid="stFileUploader"] section * {
        color: var(--text-charcoal) !important;
    }

    div[data-testid="stFileUploader"] button {
        background: var(--botanical-green) !important;
        color: #FFFFFF !important;
        border: none !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 6px rgba(38, 115, 77, 0.2) !important;
    }

    div[data-testid="stFileUploader"] button:hover {
        background: var(--botanical-hover) !important;
        color: #FFFFFF !important;
    }

    .format-pill {
        display: inline-block;
        background: var(--sage-light);
        color: #123C2E;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        margin-right: 4px;
        border: 1px solid rgba(125, 157, 139, 0.3);
    }

    .tip-card {
        background: var(--sage-surface);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-md);
        padding: 16px 18px;
        margin-top: 14px;
    }

    /* =========================================================================
       5. DIAGNOSIS RESULTS & TOP-3 DIFFERENTIALS
       ========================================================================= */
    .diagnosis-hero {
        background: var(--white-card);
        border-radius: 24px;
        padding: 34px;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        margin-bottom: 28px;
    }

    .diagnosis-badge-healthy {
        background: #F0F8F1;
        border: 1px solid #B8DCBF;
        color: #1E663F !important;
        padding: 6px 16px;
        border-radius: 100px;
        font-weight: 700;
        font-size: 0.86rem;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }

    .diagnosis-badge-disease {
        background: #FDF2F0;
        border: 1px solid #F5C6C0;
        color: #8A1C14 !important;
        padding: 6px 16px;
        border-radius: 100px;
        font-weight: 700;
        font-size: 0.86rem;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }

    .diagnosis-badge-warning {
        background: #FFF9EC;
        border: 1px solid #F6DBA2;
        color: #8A5B00 !important;
        padding: 6px 16px;
        border-radius: 100px;
        font-weight: 700;
        font-size: 0.86rem;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }

    .metric-pill-box {
        background: var(--sage-surface);
        border-radius: 16px;
        padding: 20px;
        border: 1px solid var(--border-subtle);
        text-align: center;
    }

    /* Differential Prediction Card */
    .diff-card {
        background: var(--white-card);
        border-radius: 18px;
        padding: 22px;
        border: 1px solid var(--border-subtle);
        box-shadow: var(--shadow-soft);
        height: 100%;
        transition: all 0.2s ease;
    }

    .diff-card:hover {
        border-color: var(--sage-medium);
        transform: translateY(-2px);
    }

    .diff-medal {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 100px;
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    .diff-medal-1 { background: #EBF4E8; color: #26734D; border: 1px solid #C5E2BE; }
    .diff-medal-2 { background: #F4F7F4; color: #5A6B60; border: 1px solid #D8E0D6; }
    .diff-medal-3 { background: #FAFBF9; color: #7D8F83; border: 1px solid #E4EBE2; }

    /* =========================================================================
       6. STRUCTURED TREATMENT CARDS
       ========================================================================= */
    .treatment-item-card {
        background: var(--white-card);
        border-radius: 14px;
        padding: 16px 20px;
        border: 1px solid var(--border-subtle);
        margin-bottom: 12px;
        display: flex;
        gap: 14px;
        align-items: flex-start;
        box-shadow: 0 2px 6px rgba(18, 60, 46, 0.02);
    }

    .treatment-icon {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 16px;
        flex-shrink: 0;
    }

    .treatment-icon-org { background: #F0F8F1; color: #1E663F; border: 1px solid #C2E2C9; }
    .treatment-icon-chem { background: #FFF9EC; color: #8A5B00; border: 1px solid #F5DCAD; }
    .treatment-icon-prev { background: #EBF2EE; color: #26734D; border: 1px solid #CCD5C8; }

    /* =========================================================================
       7. BUTTONS & UI CONTROLS
       ========================================================================= */
    div.stButton > button[kind="primary"],
    div.stButton > button[data-testid="baseButton-primary"] {
        background: var(--botanical-green) !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        font-size: 0.98rem !important;
        padding: 12px 28px !important;
        border-radius: 12px !important;
        border: 1px solid #1E5C3E !important;
        box-shadow: 0 4px 12px rgba(38, 115, 77, 0.22) !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }

    div.stButton > button[kind="primary"]:hover,
    div.stButton > button[data-testid="baseButton-primary"]:hover {
        background: var(--botanical-hover) !important;
        color: #FFFFFF !important;
        box-shadow: 0 8px 18px rgba(38, 115, 77, 0.32) !important;
        transform: translateY(-1px) !important;
    }

    div.stButton > button[kind="secondary"],
    div.stButton > button[data-testid="baseButton-secondary"],
    div.stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]) {
        background: var(--white-card) !important;
        color: var(--forest-dark) !important;
        font-weight: 600 !important;
        font-size: 0.98rem !important;
        padding: 12px 28px !important;
        border-radius: 12px !important;
        border: 1px solid var(--border-medium) !important;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.02) !important;
        transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }

    div.stButton > button[kind="secondary"]:hover,
    div.stButton > button[data-testid="baseButton-secondary"]:hover,
    div.stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):hover {
        background: var(--sage-light) !important;
        border-color: var(--botanical-green) !important;
        color: var(--forest-dark) !important;
        transform: translateY(-1px) !important;
    }

    /* Tabs Styling */
    div[data-baseweb="tab-list"] {
        background: transparent !important;
        gap: 8px;
        border-bottom: 1px solid var(--border-subtle);
        padding-bottom: 6px;
    }

    div[data-baseweb="tab-list"] button {
        background: transparent !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        color: var(--text-muted) !important;
        font-size: 0.94rem !important;
        padding: 8px 18px !important;
    }

    div[data-baseweb="tab-list"] button[aria-selected="true"] {
        color: var(--botanical-green) !important;
        background: var(--sage-light) !important;
    }

    /* Expanders */
    div[data-testid="stExpander"] {
        background: var(--white-card) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 16px !important;
        margin-bottom: 12px !important;
        box-shadow: var(--shadow-soft) !important;
    }

    div[data-testid="stExpander"] summary {
        color: var(--forest-dark) !important;
        font-weight: 600 !important;
        padding: 14px 18px !important;
    }

    div[data-testid="stExpander"] div[data-testid="stExpanderDetails"] {
        padding: 18px 20px !important;
        border-top: 1px solid var(--sage-surface) !important;
    }

    /* =========================================================================
       8. RESPONSIVE BREAKPOINTS (Mobile & Tablet)
       ========================================================================= */
    @media (max-width: 900px) {
        .hero-wrapper {
            grid-template-columns: 1fr;
            padding: 32px 24px;
            gap: 24px;
        }
        .hero-headline {
            font-size: 2.3rem !important;
        }
        .hero-image-box {
            max-height: 260px;
        }
        .saas-card {
            padding: 22px;
        }
    }

    @media (max-width: 768px) {
        .diff-card h4 {
            min-height: auto !important;
        }
    }
</style>
""", unsafe_allow_html=True)


# ==============================================================================
# 4. Cached Model & Performance Resources
# ==============================================================================
@st.cache_resource(show_spinner="Connecting Neural Engine (MobileNetV2)...")
def get_cached_predictor():
    return get_predictor()

@st.cache_data
def get_cached_metrics():
    path = os.path.join("assets", "evaluation_metrics", "summary_metrics.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "test_accuracy": 90.98,
        "top3_accuracy": 98.93,
        "weighted_f1": 90.93,
        "macro_f1": 91.15,
        "total_test_samples": 654
    }


# ==============================================================================
# 5. Sidebar Navigation Component
# ==============================================================================
with st.sidebar:
    st.markdown("""
    <div class="brand-container">
        <div class="brand-icon">🌱</div>
        <div>
            <h2 class="brand-title">AgriAdvisor AI</h2>
            <span class="brand-badge">Horticultural Diagnostic Suite</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    nav_items = [
        "Home",
        "Disease Detection",
        "Disease Advisory",
        "About Project",
        "Disclaimer"
    ]

    selected_page = st.radio(
        "Navigation",
        nav_items,
        index=nav_items.index(st.session_state["page"]) if st.session_state["page"] in nav_items else 0,
        label_visibility="collapsed"
    )

    if selected_page != st.session_state["page"]:
        st.session_state["page"] = selected_page
        st.rerun()

    st.markdown("---")

    # Scope Summary Card
    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.05); border-radius: 14px; padding: 18px; border: 1px solid rgba(255, 255, 255, 0.08);">
        <div style="font-size: 0.72rem; text-transform: uppercase; color: #8EBF78 !important; font-weight: 700; letter-spacing: 0.05em; margin-bottom: 6px;">Indexed Scope</div>
        <div style="font-size: 0.92rem; font-weight: 600; color: #FFFFFF !important; margin-bottom: 2px;">3 Target Crops</div>
        <div style="font-size: 0.8rem; color: #B3C8BA !important; margin-bottom: 12px;">Bell Pepper • Potato • Tomato</div>
        <div style="font-size: 0.92rem; font-weight: 600; color: #FFFFFF !important; margin-bottom: 2px;">15 Pathologies</div>
        <div style="font-size: 0.8rem; color: #B3C8BA !important;">Bacterial, Fungal, Viral & Pests</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="padding-top: 28px; text-align: center;">
        <span style="font-size: 0.75rem; color: #A8C5B5 !important;">MobileNetV2 • 90.98% Accuracy</span>
    </div>
    """, unsafe_allow_html=True)


# ==============================================================================
# 6. PAGE: Home (Award-Winning SaaS Landing Page)
# ==============================================================================
if st.session_state["page"] == "Home":

    # HERO SPLIT SECTION
    hero_img_tag = f'<img src="{HERO_LEAF_B64}" alt="Botanical Leaf">' if HERO_LEAF_B64 else '<div style="background: #E5E8DF; height: 100%;"></div>'

    st.markdown(f"""
    <div class="hero-wrapper">
        <div>
            <div class="hero-badge">⚡ Next-Gen Agricultural Intelligence</div>
            <h1 class="hero-headline">Healthy Crops.<br>Smarter Decisions.</h1>
            <p class="hero-description">
                Empowering smallholder farmers with instant plant disease detection.
                Upload a photograph of any Bell Pepper, Potato, or Tomato leaf to receive high-precision pathology diagnoses,
                diagnostic certainty metrics, and ICAR-backed treatment protocols.
            </p>
        </div>
        <div class="hero-image-box">
            {hero_img_tag}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Hero Action Buttons
    c_btn1, c_btn2 = st.columns(2)
    with c_btn1:
        if st.button("🚀 Start Disease Detection", type="primary", use_container_width=True):
            navigate_to("Disease Detection")
            st.rerun()
    with c_btn2:
        if st.button("📚 Explore Diseases", type="secondary", use_container_width=True):
            navigate_to("Disease Advisory")
            st.rerun()

    st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)

    # THREE PREMIUM FEATURE CARDS
    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("""
        <div class="saas-card">
            <div class="saas-card-icon">🧠</div>
            <h3 class="saas-card-title">Deep Neural Vision</h3>
            <p class="saas-card-desc">
                MobileNetV2 transfer learning extracts deep visual foliar patterns, achieving 90.98% verified accuracy on unseen test leaves.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="saas-card">
            <div class="saas-card-icon">🌿</div>
            <h3 class="saas-card-title">15 Disease Classes</h3>
            <p class="saas-card-desc">
                Specialized coverage across early & late blights, bacterial spots, viruses, mold, and spider mites on staple horticultural crops.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="saas-card">
            <div class="saas-card-icon">🛡️</div>
            <h3 class="saas-card-title">Dual-Track Advisory</h3>
            <p class="saas-card-desc">
                Receive differential top-3 probability distributions alongside vetted organic biocontrols and responsible chemical spray schedules.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)

    # TARGET HORTICULTURAL CROPS SHOWCASE
    st.markdown("### 🌾 Target Horticultural Crops")
    st.markdown("<p style='color: #5A6B60 !important; margin-bottom: 20px;'>Specialized diagnostic models trained on the three most vulnerable nightshade crops in smallholder agriculture.</p>", unsafe_allow_html=True)

    crop_c1, crop_c2, crop_c3 = st.columns(3)
    with crop_c1:
        img_pep = f'<img src="{PEPPER_B64}" class="crop-card-img">' if PEPPER_B64 else ''
        st.markdown(f"""
        <div class="crop-card">
            {img_pep}
            <div class="crop-card-body">
                <h4 style="margin: 0 0 4px 0; font-size: 1.2rem;">Bell Pepper</h4>
                <p style="font-size: 0.85rem; color: #5A6B60 !important; margin-bottom: 14px;">Capsicum annuum</p>
                <div>
                    <span class="crop-pill">Bacterial Spot</span>
                    <span class="crop-pill">Healthy Foliage</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with crop_c2:
        img_pot = f'<img src="{POTATO_B64}" class="crop-card-img">' if POTATO_B64 else ''
        st.markdown(f"""
        <div class="crop-card">
            {img_pot}
            <div class="crop-card-body">
                <h4 style="margin: 0 0 4px 0; font-size: 1.2rem;">Potato</h4>
                <p style="font-size: 0.85rem; color: #5A6B60 !important; margin-bottom: 14px;">Solanum tuberosum</p>
                <div>
                    <span class="crop-pill">Early Blight</span>
                    <span class="crop-pill">Late Blight</span>
                    <span class="crop-pill">Healthy Foliage</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with crop_c3:
        img_tom = f'<img src="{TOMATO_B64}" class="crop-card-img">' if TOMATO_B64 else ''
        st.markdown(f"""
        <div class="crop-card">
            {img_tom}
            <div class="crop-card-body">
                <h4 style="margin: 0 0 4px 0; font-size: 1.2rem;">Tomato</h4>
                <p style="font-size: 0.85rem; color: #5A6B60 !important; margin-bottom: 14px;">Solanum lycopersicum</p>
                <div>
                    <span class="crop-pill">9 Pathologies</span>
                    <span class="crop-pill">Healthy Foliage</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)

    # HOW IT WORKS (3-Step Pipeline)
    st.markdown("### 🔄 How It Works")
    step1, step2, step3 = st.columns(3)
    with step1:
        st.markdown("""
        <div class="step-node">
            <span class="step-number">Step 01</span>
            <h4 style="margin: 0 0 8px 0;">Capture Leaf Photo</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 0;">
                Photograph the suspected leaf in natural, diffused daylight. Ensure the leaf blade fills 70%+ of the frame.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with step2:
        st.markdown("""
        <div class="step-node">
            <span class="step-number">Step 02</span>
            <h4 style="margin: 0 0 8px 0;">AI Neural Analysis</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 0;">
                Our validation layer checks leaf authenticity, then MobileNetV2 evaluates lesion morphology and confidence scores.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with step3:
        st.markdown("""
        <div class="step-node">
            <span class="step-number">Step 03</span>
            <h4 style="margin: 0 0 8px 0;">Actionable Advisory</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 0;">
                Review differential top-3 diagnoses, eco-friendly organic biocontrols, and responsible chemical spray schedules.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)

    # BOTTOM CTA BANNER
    st.markdown("""
    <div class="cta-banner" style="background: linear-gradient(135deg, #123C2E 0%, #1A5440 100%); border-radius: 24px; padding: 40px 48px; color: #FFFFFF !important; display: flex; justify-content: space-between; align-items: center; box-shadow: 0 16px 36px -10px rgba(18, 60, 46, 0.3);">
        <div>
            <h2 class="cta-banner-title" style="color: #FFFFFF !important; margin: 0 0 8px 0; font-size: 2rem;"><span style="color: #FFFFFF !important;">Ready to Protect Your Harvest?</span></h2>
            <p class="cta-banner-desc" style="color: #FFFFFF !important; margin: 0; font-size: 1.05rem;"><span style="color: #FFFFFF !important;">Diagnose foliar symptoms in seconds with our validated neural network.</span></p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
    if st.button("🌱 Launch Disease Diagnostic Suite", use_container_width=True):
        navigate_to("Disease Detection")
        st.rerun()


# ==============================================================================
# 7. PAGE: Disease Detection (SaaS Diagnostic Workspace)
# ==============================================================================
elif st.session_state["page"] == "Disease Detection":

    st.markdown("""
    <div style="margin-bottom: 24px;">
        <div class="hero-badge" style="margin-bottom: 12px;">Neural Vision Workbench</div>
        <h1 style="margin: 0 0 8px 0; font-size: 2.5rem;">Intelligent Leaf Disease Diagnosis</h1>
        <p style="color: #5A6B60 !important; font-size: 1.05rem; max-width: 680px; margin: 0;">
            Upload a high-resolution photograph of a Pepper, Potato, or Tomato leaf.
            Our neural model analyzes foliar lesion patterns, computes probability distributions, and delivers a clinical treatment plan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_input, col_preview = st.columns([1.1, 0.9], gap="large")

    with col_input:
        st.markdown("#### 1. Input Specimen")

        # Two dedicated input tabs to prevent accidental overrides
        input_tab1, input_tab2 = st.tabs(["📤 Upload Leaf Photo", "🔬 Benchmark Specimen"])

        uploaded_file = None
        selected_sample_path = None

        with input_tab1:
            st.markdown("""
            <div style="margin-bottom: 8px;">
                <span class="format-pill">JPG</span>
                <span class="format-pill">JPEG</span>
                <span class="format-pill">PNG</span>
            </div>
            """, unsafe_allow_html=True)

            uploaded_file = st.file_uploader(
                "Upload field leaf photograph",
                type=["jpg", "jpeg", "png"],
                help="High-contrast, well-lit photos of a single leaf produce the most reliable diagnostic predictions.",
                key="field_uploader"
            )

            st.markdown("""
            <div class="tip-card">
                <strong style="color: #123C2E !important; font-size: 0.88rem;">📸 Best Photography Practices:</strong>
                <ul style="color: #5A6B60 !important; font-size: 0.82rem; margin: 6px 0 0 0; padding-left: 18px; line-height: 1.5;">
                    <li><strong>Natural Daylight:</strong> Avoid harsh direct flashlight glare or deep dark shadows.</li>
                    <li><strong>Fill the Frame:</strong> Let the affected leaf blade cover 70%+ of the picture.</li>
                    <li><strong>Single Specimen:</strong> Avoid photographing multiple overlapping plants or hands.</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with input_tab2:
            st.markdown("<p style='color: #5A6B60; font-size: 0.88rem; margin-bottom: 8px;'>Select a pre-verified test image from the independent benchmark evaluation set:</p>", unsafe_allow_html=True)

            sample_catalog = {
                "-- Select a test image --": None,
                "Potato: Early Blight (Alternaria solani)": r"dataset\processed_subset\test\Potato___Early_blight",
                "Potato: Late Blight (Phytophthora infestans)": r"dataset\processed_subset\test\Potato___Late_blight",
                "Potato: Healthy Foliage": r"dataset\processed_subset\test\Potato___healthy",
                "Tomato: Early Blight (Concentric target rings)": r"dataset\processed_subset\test\Tomato_Early_blight",
                "Tomato: Late Blight (Water-soaked decay)": r"dataset\processed_subset\test\Tomato_Late_blight",
                "Tomato: Bacterial Spot (Xanthomonas campestris)": r"dataset\processed_subset\test\Tomato_Bacterial_spot",
                "Tomato: Leaf Mold (Passalora fulva)": r"dataset\processed_subset\test\Tomato_Leaf_Mold",
                "Tomato: Septoria Leaf Spot (Septoria lycopersici)": r"dataset\processed_subset\test\Tomato_Septoria_leaf_spot",
                "Tomato: Spider Mites (Tetranychus urticae)": r"dataset\processed_subset\test\Tomato_Spider_mites_Two_spotted_spider_mite",
                "Tomato: Yellow Leaf Curl Virus (TYLCV)": r"dataset\processed_subset\test\Tomato__Tomato_YellowLeaf__Curl_Virus",
                "Tomato: Mosaic Virus (ToMV)": r"dataset\processed_subset\test\Tomato__Tomato_mosaic_virus",
                "Tomato: Healthy Foliage": r"dataset\processed_subset\test\Tomato_healthy",
                "Bell Pepper: Bacterial Spot (Xanthomonas)": r"dataset\processed_subset\test\Pepper__bell___Bacterial_spot",
                "Bell Pepper: Healthy Foliage": r"dataset\processed_subset\test\Pepper__bell___healthy"
            }

            chosen_sample = st.selectbox(
                "Benchmark Test Specimens",
                list(sample_catalog.keys()),
                index=list(sample_catalog.keys()).index(st.session_state["selected_sample_key"]) if st.session_state["selected_sample_key"] in sample_catalog else 0,
                label_visibility="collapsed"
            )

            if chosen_sample != "-- Select a test image --" and sample_catalog[chosen_sample]:
                st.session_state["selected_sample_key"] = chosen_sample
                f_dir = sample_catalog[chosen_sample]
                if os.path.exists(f_dir):
                    f_list = os.listdir(f_dir)
                    if f_list:
                        selected_sample_path = os.path.join(f_dir, f_list[0])

        # Priority routing: Uploaded image takes precedence if present, otherwise selected sample
        if uploaded_file is not None:
            active_image = uploaded_file
            st.session_state["active_source"] = "upload"
        elif selected_sample_path is not None:
            active_image = selected_sample_path
            st.session_state["active_source"] = "sample"
        else:
            active_image = None
            st.session_state["active_source"] = None

        # Reset button
        if active_image is not None:
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            if st.button("🔄 Clear Specimen / Reset", type="secondary", use_container_width=True):
                st.session_state["active_source"] = None
                st.session_state["selected_sample_key"] = "-- Select a test image --"
                st.rerun()

    with col_preview:
        st.markdown("#### 2. Specimen Preview")
        if active_image is not None:
            try:
                pil_view = Image.open(active_image)
                st.image(pil_view, caption="Active Foliage Specimen", use_container_width=True)
                st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                run_diag = st.button("🔬 Analyze Leaf Specimen", type="primary", use_container_width=True)
            except Exception as e:
                st.error(f"Cannot parse image: {e}")
                run_diag = False
        else:
            st.markdown("""
            <div style="background: #FFFFFF; border: 2px dashed #D2D9CE; border-radius: 20px; padding: 48px 24px; text-align: center; height: 100%; display: flex; flex-direction: column; justify-content: center; align-items: center;">
                <div style="font-size: 3rem; margin-bottom: 12px; color: #8EBF78 !important;">🍃</div>
                <h4 style="margin: 0 0 6px 0; color: #123C2E !important;">Awaiting Specimen</h4>
                <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 0; max-width: 280px;">Upload a leaf photo or pick a pre-loaded test specimen to inspect.</p>
            </div>
            """, unsafe_allow_html=True)
            run_diag = False

    # Diagnostic Output Section
    if active_image is not None and run_diag:
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
        st.markdown("---")

        with st.spinner("Executing MobileNetV2 inference & extracting morphological patterns..."):
            predictor = get_cached_predictor()
            res = predictor.predict(active_image)

        if not res["success"]:
            # CATEGORY B: Genuine but Unsupported Plant Image
            if res.get("category") == "CATEGORY_B" or "Unsupported Plant Detected" in res.get("error_message", ""):
                st.markdown("""
                <div class="diagnosis-hero" style="border-left: 6px solid #D9822B;">
                    <div class="diagnosis-badge-warning">
                        🌿 Unsupported Plant Detected
                    </div>
                    <h2 style="color: #8A5B00 !important; margin: 16px 0 10px 0; font-size: 1.85rem;">
                        Unsupported Plant Detected!
                    </h2>
                    <p style="color: #17251D !important; font-size: 1.05rem; line-height: 1.6; margin: 0 0 14px 0;">
                        This appears to be a genuine plant image, but our system currently supports only <strong>Bell Pepper, Potato, and Tomato</strong>. Please upload a supported crop leaf.
                    </p>
                    <div style="background: #FFF9EC; border-radius: 12px; padding: 16px 20px; border: 1px solid #F6DBA2; margin-bottom: 16px;">
                        <strong style="color: #8A5B00 !important;">Botanical Validation Analysis:</strong>
                        <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 6px 0 0 0; line-height: 1.5;">
                            Our optical foliar analysis confirmed genuine plant tissue and chlorophyll pigments. However, deep manifold analysis indicates this specimen belongs to an unsupported botanical family (such as Plumeria/Champa, Rose, Neem, or Tulsi). Automated pathology advisory is paused to prevent incorrect agricultural recommendations.
                        </p>
                    </div>
                    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
                        <div style="background: #F4F8F5; border-radius: 8px; padding: 8px 14px; border: 1px solid #D6E8DC; font-size: 0.86rem; color: #123C2E;">
                            🫑 <strong>Bell Pepper</strong> (Capsicum annuum)
                        </div>
                        <div style="background: #F4F8F5; border-radius: 8px; padding: 8px 14px; border: 1px solid #D6E8DC; font-size: 0.86rem; color: #123C2E;">
                            🥔 <strong>Potato</strong> (Solanum tuberosum)
                        </div>
                        <div style="background: #F4F8F5; border-radius: 8px; padding: 8px 14px; border: 1px solid #D6E8DC; font-size: 0.86rem; color: #123C2E;">
                            🍅 <strong>Tomato</strong> (Solanum lycopersicum)
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # CATEGORY A: Non-Plant Image
            elif res.get("category") == "CATEGORY_A" or res.get("is_leaf") is False or "Invalid Image Detected" in res.get("error_message", ""):
                st.markdown("""
                <div class="diagnosis-hero" style="border-left: 6px solid #D9534F;">
                    <div class="diagnosis-badge-disease">
                        🚫 Invalid Image Detected
                    </div>
                    <h2 style="color: #8A1C14 !important; margin: 16px 0 10px 0; font-size: 1.85rem;">
                        Invalid Image Detected!
                    </h2>
                    <p style="color: #17251D !important; font-size: 1.05rem; line-height: 1.6; margin: 0 0 14px 0;">
                        Please upload a clear image of a supported crop leaf to detect plant diseases.
                    </p>
                    <div style="background: #FDF2F0; border-radius: 12px; padding: 16px 20px; border: 1px solid #F5C6C0;">
                        <strong style="color: #8A1C14 !important;">Why was this rejected?</strong>
                        <p style="color: #5A6B60 !important; font-size: 0.92rem; margin: 6px 0 0 0; line-height: 1.5;">
                            Our pre-classification validation analyzed this photograph and determined it does not contain plant leaf tissue. Objects like notebooks, documents, mobile phones, laptops, human faces, animals, or random photographs are safely rejected before entering the disease classification model.
                        </p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error(f"❌ Error during image processing: {res['error_message']}")

        # CATEGORY C: Genuine Supported Crop Specimen
        else:
            top = res["top_prediction"]
            is_confident = res["is_confident"]
            advisory = res["advisory"]
            top3 = res["top3_predictions"]
            conf = top["confidence_percentage"]

            # Scenario 1: Low-Confidence Warning (<60%)
            if not is_confident:
                st.markdown(f"""
                <div class="diagnosis-hero" style="border-left: 6px solid #D9822B;">
                    <div class="diagnosis-badge-warning">⚠️ Low Certainty Warning • {conf}% Confidence</div>
                    <h2 style="color: #8A5B00 !important; margin: 16px 0 8px 0; font-size: 2rem;">Inconclusive Specimen Diagnosis</h2>
                    <p style="color: #5A6B60 !important; font-size: 1.05rem; line-height: 1.6; margin: 0;">
                        The diagnostic confidence is <strong>{conf}%</strong>, falling below our mandatory 60% clinical safety threshold.
                        The system has suspended automated chemical advisory generation to prevent incorrect pesticide applications.
                    </p>
                    <div style="background: #FFF9EC; border-radius: 12px; padding: 16px; margin-top: 16px; border: 1px solid #F6DBA2;">
                        <strong style="color: #8A5B00 !important;">Recommended Action:</strong>
                        <span style="color: #5A6B60 !important;"> Retake the photograph under diffused daylight without shadows, clean the camera lens, or consult a physical plant pathologist at your nearest Krishi Vigyan Kendra (KVK).</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Scenario 2: Healthy Foliage
            elif advisory["is_healthy"]:
                st.markdown(f"""
                <div class="diagnosis-hero" style="border-left: 6px solid #26734D;">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;">
                        <div>
                            <div class="diagnosis-badge-healthy">✅ Specimen Healthy • No Pathogens Detected</div>
                            <h2 style="margin: 12px 0 4px 0; font-size: 2.2rem; color: #123C2E !important;">{advisory['condition']}</h2>
                            <p style="color: #5A6B60 !important; font-size: 1.05rem; margin: 0;">Host Crop: <strong>{advisory['crop']}</strong></p>
                        </div>
                        <div class="metric-pill-box">
                            <span style="font-size: 0.78rem; text-transform: uppercase; color: #5A6B60 !important; font-weight: 700;">Diagnostic Certainty</span>
                            <div style="font-size: 2.2rem; font-weight: 800; color: #26734D !important; margin: 2px 0;">{conf}%</div>
                            <span style="font-size: 0.8rem; color: #26734D !important; font-weight: 600;">Optimal Health</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # Scenario 3: Confirmed Disease
            else:
                st.markdown(f"""
                <div class="diagnosis-hero" style="border-left: 6px solid #D9534F;">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;">
                        <div>
                            <div class="diagnosis-badge-disease">⚠️ Pathogen Detected</div>
                            <h2 style="margin: 12px 0 4px 0; font-size: 2.2rem; color: #8A1C14 !important;">{advisory['condition']}</h2>
                            <p style="color: #5A6B60 !important; font-size: 1.05rem; margin: 0 0 4px 0;">Host Crop: <strong>{advisory['crop']}</strong></p>
                            <p style="color: #5A6B60 !important; font-size: 0.95rem; margin: 0;">Pathogen: <em>{advisory['pathogen']}</em></p>
                        </div>
                        <div class="metric-pill-box">
                            <span style="font-size: 0.78rem; text-transform: uppercase; color: #5A6B60 !important; font-weight: 700;">Diagnostic Certainty</span>
                            <div style="font-size: 2.2rem; font-weight: 800; color: #8A1C14 !important; margin: 2px 0;">{conf}%</div>
                            <span style="font-size: 0.8rem; color: #8A1C14 !important; font-weight: 600;">High Severity</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            # TOP-3 DIFFERENTIAL DIAGNOSES (Responsive Cards)
            st.markdown("### 📊 Top-3 Neural Predictions")
            d1, d2, d3 = st.columns(3)
            col_list = [d1, d2, d3]
            medals = ["diff-medal-1", "diff-medal-2", "diff-medal-3"]
            labels = ["Primary Diagnosis", "Alternative 2", "Alternative 3"]

            for idx, p_item in enumerate(top3):
                with col_list[idx]:
                    st.markdown(f"""
                    <div class="diff-card">
                        <span class="diff-medal {medals[idx]}">Rank #{p_item['rank']} • {labels[idx]}</span>
                        <h4 style="font-size: 1.05rem; margin: 6px 0 10px 0; min-height: 48px;">{p_item['display_name']}</h4>
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                            <span style="font-size: 1.4rem; font-weight: 800; color: #123C2E !important;">{p_item['confidence_percentage']}%</span>
                            <span style="font-size: 0.8rem; color: #5A6B60 !important;">Certainty</span>
                        </div>
                        <div style="background: #E5E8DF; border-radius: 100px; height: 6px; width: 100%; overflow: hidden;">
                            <div style="background: #26734D; height: 100%; width: {min(p_item['confidence_percentage'], 100)}%; min-width: 4px; border-radius: 100px;"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            # AGRONOMIC MANAGEMENT PROTOCOL TABS (Strictly hidden when confidence is below 60%)
            if is_confident:
                st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
                st.markdown("### 📋 Clinical Treatment & Management Protocol")

                t_symp, t_org, t_chem, t_prev = st.tabs([
                    "🔍 Symptoms & Causes",
                    "🌿 Organic Biocontrols",
                    "🧪 Chemical Management",
                    "🛡️ Cultural Prevention"
                ])

                with t_symp:
                    symp_c1, symp_c2 = st.columns([1, 1], gap="medium")
                    with symp_c1:
                        st.markdown("#### Primary Morphological Symptoms")
                        for s in advisory["symptoms"]:
                            st.markdown(f"""
                            <div class="treatment-item-card">
                                <div class="treatment-icon treatment-icon-prev">🔍</div>
                                <div><strong style="color: #123C2E;">{s}</strong></div>
                            </div>
                            """, unsafe_allow_html=True)
                    with symp_c2:
                        st.markdown("#### Environmental Infection Drivers")
                        for c in advisory["causes"]:
                            st.markdown(f"""
                            <div class="treatment-item-card">
                                <div class="treatment-icon treatment-icon-prev">🌧️</div>
                                <div><span style="color: #5A6B60;">{c}</span></div>
                            </div>
                            """, unsafe_allow_html=True)

                with t_org:
                    st.markdown("""
                    <div style="background: #F0F8F1; border-left: 4px solid #26734D; padding: 14px 18px; border-radius: 10px; margin-bottom: 16px;">
                        <strong style="color: #1E663F !important;">🌱 Sustainable Agriculture Standard:</strong>
                        <span style="color: #4A6355 !important;">Organic treatments protect beneficial soil microbiomes, prevent pathogen resistance, and eliminate synthetic pesticide residues.</span>
                    </div>
                    """, unsafe_allow_html=True)
                    for org in advisory["organic_management"]:
                        st.markdown(f"""
                        <div class="treatment-item-card">
                            <div class="treatment-icon treatment-icon-org">🌱</div>
                            <div><strong style="color: #123C2E;">{org}</strong></div>
                        </div>
                        """, unsafe_allow_html=True)

                with t_chem:
                    st.markdown("""
                    <div style="background: #FFF9EC; border-left: 4px solid #D9822B; padding: 14px 18px; border-radius: 10px; margin-bottom: 16px;">
                        <strong style="color: #8A5B00 !important;">⚠️ Pesticide Safety & Label Compliance:</strong><br>
                        <span style="color: #5A6B60 !important;">Always verify current Central Insecticides Board (CIBRC) registration. Wear full personal protective equipment (PPE), adhere strictly to dilution rates, and observe mandatory Pre-Harvest Intervals (PHI).</span>
                    </div>
                    """, unsafe_allow_html=True)
                    for chem in advisory["chemical_management"]:
                        st.markdown(f"""
                        <div class="treatment-item-card">
                            <div class="treatment-icon treatment-icon-chem">🧪</div>
                            <div><strong style="color: #123C2E;">{chem}</strong></div>
                        </div>
                        """, unsafe_allow_html=True)

                with t_prev:
                    st.markdown("#### Preventative Cultural Practices")
                    for prev in advisory["prevention"]:
                        st.markdown(f"""
                        <div class="treatment-item-card">
                            <div class="treatment-icon treatment-icon-prev">🛡️</div>
                            <div><strong style="color: #123C2E;">{prev}</strong></div>
                        </div>
                        """, unsafe_allow_html=True)
                    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
                    st.caption(f"**Knowledge Base Source:** {advisory['references']}")
            else:
                st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)
                st.markdown("""
                <div class="saas-card" style="border-left: 4px solid #D9822B; margin-top: 16px;">
                    <h4 style="color: #8A5B00 !important; margin: 0 0 8px 0;">🛡️ Automated Treatment Protocol Withheld</h4>
                    <p style="color: #5A6B60 !important; font-size: 0.95rem; line-height: 1.6; margin: 0;">
                        Because the model's diagnostic certainty is below the mandatory <strong>60% clinical safety threshold</strong>, chemical and organic treatment protocols are suppressed. This phytosanitary safety standard prevents the improper or harmful application of agricultural chemicals based on inconclusive diagnoses.
                    </p>
                    <div style="margin-top: 12px; font-size: 0.92rem; color: #17251D;">
                        👉 <strong>Next Steps:</strong> Re-photograph the specimen in diffused natural daylight with the leaf filling 70%+ of the frame, or bring a physical sample to your local agricultural extension service.
                    </div>
                </div>
                """, unsafe_allow_html=True)


# ==============================================================================
# 8. PAGE: Disease Advisory (Searchable Knowledge Base)
# ==============================================================================
elif st.session_state["page"] == "Disease Advisory":

    st.markdown("""
    <div style="margin-bottom: 24px;">
        <div class="hero-badge" style="margin-bottom: 12px;">Agronomic Repository</div>
        <h1 style="margin: 0 0 8px 0; font-size: 2.5rem;">Crop Disease Advisory Library</h1>
        <p style="color: #5A6B60 !important; font-size: 1.05rem; max-width: 680px; margin: 0;">
            Search and review pathology profiles, symptoms, biocontrols, and management protocols for all 15 indexed conditions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c_search, c_filter = st.columns([2, 1], gap="medium")
    with c_search:
        search_query = st.text_input("🔍 Search by disease or pathogen name:", placeholder="e.g. Early Blight, Xanthomonas, Virus...")
    with c_filter:
        crop_sel = st.selectbox("Filter by crop:", ["All Crops", "Bell Pepper", "Potato", "Tomato"])

    all_cls = get_all_classes()

    # Filter by crop
    if crop_sel == "Bell Pepper":
        working_classes = [c for c in all_cls if "Pepper" in c]
    elif crop_sel == "Potato":
        working_classes = [c for c in all_cls if "Potato" in c]
    elif crop_sel == "Tomato":
        working_classes = [c for c in all_cls if "Tomato" in c]
    else:
        working_classes = all_cls

    # Filter by search query
    if search_query:
        working_classes = [
            c for c in working_classes
            if search_query.lower() in c.lower() or search_query.lower() in get_disease_info(c)["condition"].lower()
        ]

    st.markdown(f"<p style='color: #5A6B60; font-weight: 600; font-size: 0.92rem; margin: 12px 0;'>Showing <strong>{len(working_classes)}</strong> condition profiles:</p>", unsafe_allow_html=True)

    def get_pathology_badge(cls_name: str, is_healthy: bool) -> str:
        if is_healthy:
            return "✅ Healthy Foliage"
        elif "Virus" in cls_name or "mosaic" in cls_name:
            return "🧬 Viral Infection"
        elif "Bacterial" in cls_name:
            return "🔬 Bacterial Infection"
        elif "Spider" in cls_name:
            return "🕷️ Pest Infestation"
        else:
            return "🦠 Fungal Infection"

    for cls_name in working_classes:
        info = get_disease_info(cls_name)
        clean = cls_name.replace("___", " - ").replace("__", " - ").replace("_", " ")
        badge_text = get_pathology_badge(cls_name, info["is_healthy"])

        with st.expander(f"{clean}  •  [{badge_text}]"):
            c_info1, c_info2 = st.columns([2, 1])
            with c_info1:
                st.subheader(info["condition"])
                st.markdown(f"**Host Crop:** {info['crop']}")
                st.markdown(f"**Pathogen:** *{info['pathogen']}*")
            with c_info2:
                if info["is_healthy"]:
                    st.success("Normal Vigorous Growth")
                else:
                    st.error("Active Crop Pathology")

            st.markdown("---")
            t1, t2, t3, t4 = st.tabs(["🔍 Symptoms", "🌧️ Causes", "🌱 Organic Control", "🧪 Chemical & Prevention"])
            with t1:
                for s in info["symptoms"]:
                    st.markdown(f"• **{s}**")
            with t2:
                for c in info["causes"]:
                    st.markdown(f"• {c}")
            with t3:
                for o in info["organic_management"]:
                    st.markdown(f"🌱 {o}")
            with t4:
                st.markdown("**Chemical Guidance:**")
                for ch in info["chemical_management"]:
                    st.markdown(f"🧪 {ch}")
                st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
                st.markdown("**Cultural Prevention:**")
                for p in info["prevention"]:
                    st.markdown(f"🛡️ {p}")
                st.caption(f"**Knowledge Base Source:** {info['references']}")


# ==============================================================================
# 9. PAGE: About Project (Editorial Tech Architecture & Evaluation)
# ==============================================================================
elif st.session_state["page"] == "About Project":

    st.markdown("""
    <div style="margin-bottom: 24px;">
        <div class="hero-badge" style="margin-bottom: 12px;">Engineering & Architecture</div>
        <h1 style="margin: 0 0 8px 0; font-size: 2.5rem;">Deep Learning System Architecture</h1>
        <p style="color: #5A6B60 !important; font-size: 1.05rem; max-width: 680px; margin: 0;">
            A transfer learning pipeline built on MobileNetV2, audited on 654 unseen leaf specimens with zero data leakage.
        </p>
    </div>
    """, unsafe_allow_html=True)

    metrics = get_cached_metrics()

    # EXECUTIVE METRICS DISPLAY (4 Stat Tiles)
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="metric-pill-box">
            <span style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #5A6B60 !important;">Test Accuracy</span>
            <div style="font-size: 2.1rem; font-weight: 800; color: #26734D !important; margin: 4px 0;">{metrics['test_accuracy']}%</div>
            <span style="font-size: 0.78rem; color: #5A6B60 !important;">654 Unseen Test Images</span>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="metric-pill-box">
            <span style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #5A6B60 !important;">Top-3 Accuracy</span>
            <div style="font-size: 2.1rem; font-weight: 800; color: #26734D !important; margin: 4px 0;">{metrics['top3_accuracy']}%</div>
            <span style="font-size: 0.78rem; color: #5A6B60 !important;">647 / 654 in Top 3</span>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="metric-pill-box">
            <span style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #5A6B60 !important;">Weighted F1</span>
            <div style="font-size: 2.1rem; font-weight: 800; color: #26734D !important; margin: 4px 0;">{metrics['weighted_f1']}%</div>
            <span style="font-size: 0.78rem; color: #5A6B60 !important;">Precision / Recall Balance</span>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
        <div class="metric-pill-box">
            <span style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #5A6B60 !important;">Macro F1</span>
            <div style="font-size: 2.1rem; font-weight: 800; color: #26734D !important; margin: 4px 0;">{metrics['macro_f1']}%</div>
            <span style="font-size: 0.78rem; color: #5A6B60 !important;">Unweighted Class Mean</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 32px;'></div>", unsafe_allow_html=True)

    # ARCHITECTURE OVERVIEW & REAL EVALUATION CURVES
    arch_col1, arch_col2 = st.columns([1, 1], gap="large")

    with arch_col1:
        st.markdown("### 📐 MobileNetV2 Transfer Pipeline")
        st.markdown("""
        ```
        Input Leaf Image (RGB)
                  │
                  ▼
        Resizing to (224 × 224 × 3)
                  │
                  ▼
        MobileNetV2 Preprocessing [-1, 1]
                  │
                  ▼
        Pretrained MobileNetV2 Base (ImageNet)
        (Extracts 1,280 feature embeddings)
                  │
                  ▼
        Global Average Pooling 2D
                  │
                  ▼
        Dense Feature Layer (256 units + ReLU)
                  │
                  ▼
        Batch Normalization + Dropout (0.3)
                  │
                  ▼
        Dense Softmax Output (15 Disease Classes)
        ```
        """)
        st.markdown("""
        <div class="saas-card" style="margin-top: 18px;">
            <h4 style="margin: 0 0 6px 0;">Why MobileNetV2 for Agriculture?</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; line-height: 1.55; margin: 0;">
                MobileNetV2 utilizes <em>depthwise separable convolutions</em> and <em>inverted residuals</em> with linear bottlenecks.
                This reduces parameter count to just 3.25 million (12.4 MB model size), enabling rapid, sub-second inference on commodity CPUs and edge mobile devices without sacrificing diagnostic precision.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with arch_col2:
        st.markdown("### 📈 Evaluation & Performance Plots")
        curves = os.path.join("assets", "evaluation_metrics", "training_curves.png")
        if os.path.exists(curves):
            st.image(curves, caption="Training vs Validation Accuracy & Loss Curves", use_container_width=True)

        cm = os.path.join("assets", "evaluation_metrics", "confusion_matrix.png")
        cm_norm = os.path.join("assets", "evaluation_metrics", "confusion_matrix_normalized.png")
        cm_tab1, cm_tab2 = st.tabs(["Raw Count Matrix", "Normalized Recall (%) Matrix"])
        with cm_tab1:
            if os.path.exists(cm):
                st.image(cm, caption="Confusion Matrix across all 15 Classes on Unseen Test Data (Raw Counts)", use_container_width=True)
        with cm_tab2:
            if os.path.exists(cm_norm):
                st.image(cm_norm, caption="Normalized Confusion Matrix (Per-Class Recall %)", use_container_width=True)

    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
    st.markdown("### 🔍 Error Analysis & Known Real-World Limitations")

    lim_c1, lim_c2 = st.columns([1, 1], gap="medium")
    with lim_c1:
        st.markdown("""
        <div class="saas-card">
            <h4 style="margin: 0 0 8px 0; color: #123C2E;">Tomato Target Spot Biological Overlap</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; line-height: 1.6; margin: 0 0 10px 0;">
                Target Spot (<em>Corynespora cassiicola</em>) achieved <strong>73.33% accuracy</strong> (12 misclassifications out of 45 test images). In 11 of those 12 cases, the true class was present in the Top-2 or Top-3 predictions.
            </p>
            <p style="color: #5A6B60 !important; font-size: 0.90rem; line-height: 1.5; margin: 0;">
                <strong>Biological Cause:</strong> Early-stage Target Spot lesions produce circular necrotic brown spots with yellow halos that visually mimic <em>Early Blight</em> and <em>Two-Spotted Spider Mite</em> damage.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with lim_c2:
        st.markdown("""
        <div class="saas-card">
            <h4 style="margin: 0 0 8px 0; color: #123C2E;">Top-3 Recovery & 60% Safety Threshold</h4>
            <p style="color: #5A6B60 !important; font-size: 0.92rem; line-height: 1.6; margin: 0 0 10px 0;">
                Across all 59 Top-1 errors, exactly <strong>52 errors (88.14%)</strong> have the true diagnosis captured in the model's Top-3 predictions, elevating total Top-3 accuracy to <strong>98.93%</strong>.
            </p>
            <p style="color: #5A6B60 !important; font-size: 0.90rem; line-height: 1.5; margin: 0;">
                <strong>Clinical Safeguard:</strong> Any diagnosis falling below 60% confidence automatically suppresses automated chemical/organic recommendations to prevent improper treatment on farm fields.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==============================================================================
# 10. PAGE: Disclaimer (Professional Safety Notice)
# ==============================================================================
elif st.session_state["page"] == "Disclaimer":

    st.markdown("""
    <div style="margin-bottom: 24px;">
        <div class="hero-badge" style="margin-bottom: 12px; background: #FFF9EC; border-color: #F6DBA2; color: #8A5B00 !important;">Phytosanitary Protocol</div>
        <h1 style="margin: 0 0 8px 0; font-size: 2.5rem;">Clinical & Agricultural Disclaimer</h1>
        <p style="color: #5A6B60 !important; font-size: 1.05rem; max-width: 680px; margin: 0;">
            Transparency, safety standards, and ethical AI in agricultural decision support.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="saas-card" style="border-left: 6px solid #26734D; margin-bottom: 20px;">
        <h3 style="margin: 0 0 10px 0;">1. Advisory Purpose Only</h3>
        <p style="color: #5A6B60 !important; font-size: 0.95rem; line-height: 1.6; margin: 0;">
            The <strong>AgriAdvisor AI</strong> platform is engineered as an educational and preliminary decision-support tool for smallholder farmers and agricultural extension workers.
            It is not a legally binding phytosanitary certificate and does not replace on-site clinical examination by certified plant pathologists.
        </p>
    </div>

    <div class="saas-card" style="border-left: 6px solid #D9822B; margin-bottom: 20px;">
        <h3 style="margin: 0 0 10px 0;">2. Chemical Management & Environmental Safety</h3>
        <p style="color: #5A6B60 !important; font-size: 0.95rem; line-height: 1.6; margin: 0;">
            Chemical control formulations provided within this application reflect general recommendations from the Indian Council of Agricultural Research (ICAR) and state agricultural extension guides.
            <strong>Farmers must always:</strong>
        </p>
        <ul style="color: #5A6B60 !important; font-size: 0.95rem; line-height: 1.7; margin-top: 8px;">
            <li>Verify local Central Insecticides Board (CIBRC) approvals for their region.</li>
            <li>Strictly adhere to manufacturer bottle labels for concentration and spray volumes.</li>
            <li>Wear full personal protective equipment (PPE) during mixing and application.</li>
            <li>Observe mandatory Pre-Harvest Intervals (PHI) to guarantee food safety.</li>
        </ul>
    </div>

    <div class="saas-card" style="border-left: 6px solid #D9534F; margin-bottom: 24px;">
        <h3 style="margin: 0 0 10px 0;">3. Confidence Safeguard Architecture</h3>
        <p style="color: #5A6B60 !important; font-size: 0.95rem; line-height: 1.6; margin: 0;">
            Deep learning computer vision models may produce false positives when presented with blurry lenses, heavy shadows, background soil clutter, or unfamiliar diseases.
            Our platform incorporates an automated <strong>60% confidence safety guard</strong> that explicitly refuses to make definitive claims when uncertain.
        </p>
    </div>

    <div style="background: #F0F8F1; border-radius: 16px; padding: 24px; border: 1px solid #D2E4CC;">
        <h4 style="margin: 0 0 6px 0; color: #1E663F !important;">🌾 Agricultural Extension Assistance</h4>
        <p style="color: #4A6355 !important; font-size: 0.92rem; margin: 0;">
            For definitive laboratory diagnostic cultures and field inspections, contact your nearest <strong>Krishi Vigyan Kendra (KVK)</strong> or State Agricultural Extension Office.
        </p>
    </div>
    """, unsafe_allow_html=True)
