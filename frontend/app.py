import streamlit as st
import requests
import base64
from io import BytesIO
from PIL import Image
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import os
import time
import folium
from streamlit_folium import st_folium
import json
from shapely.geometry import Polygon, Point

# Page config
st.set_page_config(
    page_title="AgroVision - Smart Farm Analytics",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DARK MODE FROSTED GLASS CSS
# ==========================================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* ==========================================
       DARK MODE THEME VARIABLES
       ========================================== */
    :root {
        --bg-primary: #0a0e27;
        --bg-secondary: #141b2d;
        --bg-tertiary: #1a2332;
        --accent-purple: #8b5cf6;
        --accent-purple-dark: #7c3aed;
        --accent-teal: #06b6d4;
        --accent-teal-dark: #0891b2;
        --text-primary: #ffffff;
        --text-secondary: rgba(255, 255, 255, 0.7);
        --text-tertiary: rgba(255, 255, 255, 0.5);
        --border-color: rgba(255, 255, 255, 0.1);
        --glass-bg: rgba(255, 255, 255, 0.05);
        --glass-border: rgba(255, 255, 255, 0.1);
    }
    
    /* ==========================================
       GLOBAL STYLES & DARK BACKGROUND
       ========================================== */
    * {
        font-family: 'Inter', 'Poppins', sans-serif;
    }
    
    /* Main app background - Dark purple-grey */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f1629 100%);
        background-attachment: fixed;
    }
    
    /* Main container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: transparent;
    }
    
    /* ==========================================
       FROSTED GLASS EFFECT (Base Class)
       ========================================== */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    /* ==========================================
       HEADER STYLING
       ========================================== */
    .main-header {
        background: rgba(139, 92, 246, 0.1);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(139, 92, 246, 0.2);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px 0 rgba(139, 92, 246, 0.1);
    }
    
    .main-header h1 {
        color: var(--text-primary);
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .main-header p {
        color: var(--text-secondary);
        margin: 0.5rem 0 0 0;
        font-size: 0.95rem;
    }
    
    /* ==========================================
       DASHBOARD SUMMARY CARDS (Frosted Glass)
       ========================================== */
    .summary-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem;
        border-radius: 12px;
        transition: all 0.3s ease;
        margin-bottom: 1rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .summary-card:hover {
        transform: translateY(-5px);
        border-color: rgba(139, 92, 246, 0.3);
        box-shadow: 0 12px 40px 0 rgba(139, 92, 246, 0.2);
    }
    
    .summary-card h3 {
        color: var(--text-secondary);
        font-size: 0.85rem;
        font-weight: 500;
        margin: 0 0 0.75rem 0;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .summary-card .value {
        color: var(--text-primary);
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
        background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* ==========================================
       FEATURE CARDS (Frosted Glass)
       ========================================== */
    .feature-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 2rem;
        border-radius: 12px;
        margin: 1rem 0;
        transition: all 0.3s ease;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .feature-card:hover {
        border-color: rgba(6, 182, 212, 0.3);
        box-shadow: 0 12px 40px 0 rgba(6, 182, 212, 0.15);
    }
    
    .feature-card h2 {
        color: var(--text-primary);
    }
    
    .feature-card p {
        color: var(--text-secondary);
    }
    
    /* ==========================================
       BUTTONS (Purple/Teal Gradient)
       ========================================== */
    .stButton>button {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.4);
        font-family: 'Inter', sans-serif;
        width: 100%;
        text-align: center;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.6);
        background: linear-gradient(135deg, #7c3aed 0%, #6d28d9 100%);
    }
    
    /* Secondary/Teal buttons */
    button[kind="secondary"] {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%) !important;
        box-shadow: 0 4px 15px rgba(6, 182, 212, 0.4) !important;
        width: 100% !important;
        text-align: center !important;
    }
    
    button[kind="secondary"]:hover {
        background: linear-gradient(135deg, #0891b2 0%, #0e7490 100%) !important;
        box-shadow: 0 6px 20px rgba(6, 182, 212, 0.6) !important;
    }
    
    /* Button container alignment */
    .stButton {
        width: 100%;
    }
    
    /* Column button alignment */
    [data-testid="column"] .stButton>button {
        width: 100%;
    }
    
    /* ==========================================
       SIDEBAR (Frosted Glass)
       ========================================== */
    .css-1d391kg {
        background: rgba(20, 27, 45, 0.8) !important;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
    }
    
    /* Sidebar container - styling only, visibility controlled by main() */
    section[data-testid="stSidebar"],
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
    
    section[data-testid="stSidebar"] > div,
    [data-testid="stSidebar"] > div {
        background: transparent !important;
    }
    
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p {
        color: var(--text-primary) !important;
    }
    
    /* Sidebar buttons */
    section[data-testid="stSidebar"] .stButton>button,
    [data-testid="stSidebar"] .stButton>button {
        background: rgba(139, 92, 246, 0.1) !important;
        border: 1px solid rgba(139, 92, 246, 0.2) !important;
        color: var(--text-primary) !important;
        margin-bottom: 0.5rem;
        width: 100% !important;
    }
    
    section[data-testid="stSidebar"] .stButton>button:hover,
    [data-testid="stSidebar"] .stButton>button:hover {
        background: rgba(139, 92, 246, 0.2) !important;
        border-color: rgba(139, 92, 246, 0.4) !important;
    }
    
    /* Active sidebar button */
    section[data-testid="stSidebar"] button[kind="primary"],
    [data-testid="stSidebar"] button[kind="primary"] {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%) !important;
        border: 1px solid rgba(139, 92, 246, 0.5) !important;
    }
    
    /* ==========================================
       LOADING MODAL (Full Page Frosted Glass)
       ========================================== */
    .loading-modal-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(10, 14, 39, 0.8);
        backdrop-filter: blur(5px);
        -webkit-backdrop-filter: blur(5px);
        z-index: 9999;
        display: flex;
        justify-content: center;
        align-items: center;
        animation: fadeIn 0.3s ease;
    }
    
    .loading-modal {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 3rem 4rem;
        text-align: center;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.5);
        min-width: 400px;
        animation: slideUp 0.4s ease;
    }
    
    .loading-modal h2 {
        color: var(--text-primary);
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .loading-modal p {
        color: var(--text-secondary);
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    
    .loading-spinner {
        border: 3px solid rgba(139, 92, 246, 0.2);
        border-top: 3px solid #8b5cf6;
        border-radius: 50%;
        width: 50px;
        height: 50px;
        animation: spin 1s linear infinite;
        margin: 0 auto;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* ==========================================
       INPUTS & SLIDERS (Dark Theme)
       ========================================== */
    /* File uploader */
    .stFileUploader > div {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px dashed rgba(255, 255, 255, 0.2) !important;
        border-radius: 12px !important;
        padding: 2rem !important;
    }
    
    .stFileUploader > div:hover {
        border-color: rgba(139, 92, 246, 0.4) !important;
        background: rgba(139, 92, 246, 0.05) !important;
    }
    
    /* Sliders */
    .stSlider > div > div {
        background: rgba(255, 255, 255, 0.05) !important;
    }
    
    .stSlider label {
        color: var(--text-primary) !important;
    }
    
    .stSlider [data-baseweb="slider"] {
        background: rgba(139, 92, 246, 0.2) !important;
    }
    
    .stSlider [data-baseweb="slider"] > div {
        background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%) !important;
    }
    
    /* Selectbox */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* Number input */
    .stNumberInput > div > div {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* ==========================================
       TEXT & TYPOGRAPHY
       ========================================== */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary) !important;
        font-family: 'Inter', 'Poppins', sans-serif;
    }
    
    p, span, div, label {
        color: var(--text-secondary) !important;
    }
    
    /* ==========================================
       MAP CONTAINER (Frosted Glass)
       ========================================== */
    .map-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    /* ==========================================
       LEGEND (Frosted Glass)
       ========================================== */
    .legend {
        display: flex;
        justify-content: space-around;
        padding: 1.5rem;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    .legend-item {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        color: var(--text-secondary);
    }
    
    .legend-color {
        width: 24px;
        height: 24px;
        border-radius: 6px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
    }
    
    /* ==========================================
       SUCCESS NOTIFICATION (Teal Gradient)
       ========================================== */
    .success-notification {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.2) 0%, rgba(8, 145, 178, 0.2) 100%);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(6, 182, 212, 0.3);
        color: var(--text-primary);
        padding: 1rem 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(6, 182, 212, 0.2);
        margin: 1rem 0;
        animation: slideIn 0.5s ease;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* ==========================================
       METRICS (Dark Theme)
       ========================================== */
    [data-testid="stMetricValue"] {
        color: var(--text-primary) !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: var(--text-secondary) !important;
    }
    
    /* ==========================================
       HIDE STREAMLIT DEFAULT ELEMENTS
       ========================================== */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* ==========================================
       CUSTOM SCROLLBAR (Dark Theme)
       ========================================== */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #7c3aed 0%, #0891b2 100%);
    }
    
    /* ==========================================
       EXPANDER (Dark Theme)
       ========================================== */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* ==========================================
       INFO/WARNING/ERROR BOXES (Dark Theme)
       ========================================== */
    .stAlert {
        background: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
    }
    
    /* ==========================================
       PLOTLY CHARTS (Dark Background)
       ========================================== */
    .js-plotly-plot {
        background: rgba(255, 255, 255, 0.02) !important;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* ==========================================
       FOLIUM MAP CONTAINER - Remove white space
       ========================================== */
    /* Hide export buttons and areas in Folium Draw plugin */
    .leaflet-draw-actions a[title="Export"] {
        display: none !important;
    }
    
    /* Ensure map container fills available space */
    .folium-map {
        width: 100% !important;
        height: 100% !important;
    }
    
    /* Remove any white space around map */
    iframe[id^="folium"] {
        border: none !important;
        width: 100% !important;
    }
    
    /* Hide any export-related divs */
    div[title="Export"],
    .leaflet-draw-export {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

# API base URL
API_BASE_URL = "http://localhost:8000/api"

# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = None
if "current_page" not in st.session_state:
    st.session_state.current_page = "Map Selection"  # Start with map selection
if "map_selected" not in st.session_state:
    st.session_state.map_selected = False
# Allow sidebar to show after NDVI upload even if map not selected
if "show_sidebar" not in st.session_state:
    st.session_state.show_sidebar = False
if "selected_coordinates" not in st.session_state:
    st.session_state.selected_coordinates = None
if "selected_polygon" not in st.session_state:
    st.session_state.selected_polygon = None
if "ndvi_data" not in st.session_state:
    st.session_state.ndvi_data = None
if "zone_data" not in st.session_state:
    st.session_state.zone_data = None
if "disease_data" not in st.session_state:
    st.session_state.disease_data = None
if "density_data" not in st.session_state:
    st.session_state.density_data = None
if "spray_data" not in st.session_state:
    st.session_state.spray_data = None
if "weather_data" not in st.session_state:
    st.session_state.weather_data = None
if "profitability_data" not in st.session_state:
    st.session_state.profitability_data = None
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def render_header():
    """Render professional header with branding"""
    col1, col2, col3 = st.columns([2, 1, 1], gap="medium")
    with col1:
        st.markdown("""
        <div class="main-header">
            <h1>🌾 AgroVision</h1>
            <p>Smart Farm Health & Disease Early Warning System</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        current_time = datetime.now().strftime("%H:%M")
        current_date = datetime.now().strftime("%B %d, %Y")
        st.markdown(f"""
        <div style="text-align: right; padding: 1rem; display: flex; flex-direction: column; justify-content: center; height: 100%;">
            <p style="font-size: 1.2rem; font-weight: 600; background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;">{current_time}</p>
            <p style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin: 0.25rem 0 0 0;">{current_date}</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        # Show selected farm area info
        if st.session_state.map_selected and hasattr(st.session_state, 'selected_area_ha'):
            st.markdown(f"""
            <div style="text-align: right; padding: 1rem; display: flex; flex-direction: column; justify-content: center; height: 100%;">
                <p style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin: 0;">📍 Farm Area</p>
                <p style="font-size: 0.8rem; color: rgba(255, 255, 255, 0.5); margin: 0.25rem 0 0 0;">{st.session_state.selected_area_ha:.2f} Ha</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="text-align: right; padding: 1rem; display: flex; flex-direction: column; justify-content: center; height: 100%;">
                <p style="font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin: 0;">🌤️ Weather</p>
                <p style="font-size: 0.8rem; color: rgba(255, 255, 255, 0.5); margin: 0.25rem 0 0 0;">Check in Weather tab</p>
            </div>
            """, unsafe_allow_html=True)

def render_summary_cards():
    """Render summary dashboard cards"""
    if st.session_state.ndvi_data:
        stats = st.session_state.ndvi_data.get("statistics", {})
        mean_ndvi = stats.get("mean", 0)
        
        # Calculate percentages (simplified)
        healthy_pct = max(0, min(100, (mean_ndvi - 0.3) / 0.7 * 100)) if mean_ndvi > 0.3 else 0
        stressed_pct = 100 - healthy_pct
        
        # Get area if available
        if st.session_state.zone_data:
            areas = st.session_state.zone_data.get("zone_areas_m2", {})
            total_area = (areas.get("zone_a", 0) + areas.get("zone_b", 0) + areas.get("zone_c", 0)) / 10000
        else:
            total_area = 0
        
        # Get expected yield if profitability data available
        if st.session_state.profitability_data:
            profit = st.session_state.profitability_data.get("profitability", {})
            expected_yield = profit.get("revenue_improvement_usd", 0)
        else:
            expected_yield = 0
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="summary-card">
                <h3>Total Area</h3>
                <p class="value">{total_area:.2f} Ha</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="summary-card">
                <h3>% Healthy</h3>
                <p class="value">{healthy_pct:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="summary-card">
                <h3>% Stressed</h3>
                <p class="value" style="color: #d32f2f;">{stressed_pct:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="summary-card">
                <h3>Expected Yield Gain</h3>
                <p class="value">${expected_yield:.2f}</p>
            </div>
            """, unsafe_allow_html=True)

def render_sidebar():
    """Render sidebar navigation"""
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0 2rem 0;">
            <h2 style="background: linear-gradient(135deg, #8b5cf6 0%, #06b6d4 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0;">🌾 AgroVision</h2>
            <p style="color: rgba(255, 255, 255, 0.7); font-size: 0.9rem; margin: 0.5rem 0;">Navigation</p>
        </div>
        """, unsafe_allow_html=True)
        
        pages = [
            {"name": "Home", "icon": "🏠", "desc": "Dashboard Overview"},
            {"name": "NDVI Map", "icon": "🗺️", "desc": "Field Health Map (NDVI/Vegetation Index)"},
            {"name": "Zone Analysis", "icon": "📊", "desc": "Zone-wise Stress Levels"},
            {"name": "Disease", "icon": "🦠", "desc": "Disease/Pest Risk Detection"},
            {"name": "Density", "icon": "🌱", "desc": "Plant Density & Growth Uniformity"},
            {"name": "Spray Plan", "icon": "💧", "desc": "Pesticide Spraying Recommendations"},
            {"name": "Weather", "icon": "🌤️", "desc": "Rain-Proof Spray Timing Advisor"},
            {"name": "Profit", "icon": "💰", "desc": "Profitability Analysis"}
        ]
        
        st.markdown("---")
        
        # Option to change map selection (only if map was selected)
        if st.session_state.map_selected:
            if st.button("🗺️ Change Farm Area", use_container_width=True, type="secondary"):
                st.session_state.map_selected = False
                st.session_state.current_page = "Map Selection"
                st.rerun()
        
        # Show message if NDVI uploaded but map not selected
        if st.session_state.show_sidebar and not st.session_state.map_selected:
            st.info("💡 Tip: Select a farm area for more accurate analysis")
        
        st.markdown("---")
        
        for page in pages:
            is_active = st.session_state.current_page == page["name"]
            button_style = "primary" if is_active else "secondary"
            
            # Create button with icon and name
            button_label = f"{page['icon']} {page['name']}"
            if st.button(
                button_label,
                key=f"nav_{page['name']}",
                use_container_width=True,
                type=button_style,
                help=page.get("desc", "")
            ):
                st.session_state.current_page = page["name"]
                st.rerun()
        
        st.markdown("---")
        
        # Run All Analysis Button
        if st.button("🚀 Run All Analysis", use_container_width=True, type="primary", key="run_all_analysis_btn"):
            run_full_analysis()
        
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0; color: rgba(255, 255, 255, 0.5); font-size: 0.8rem;">
            <p>Developed for Hackathon</p>
            <p>by Team AgroVision</p>
        </div>
        """, unsafe_allow_html=True)

def show_loading_modal(title="Analyzing Current Situation...", message="Please wait while we process your data"):
    """Show full-page loading modal with frosted glass effect"""
    st.markdown(f"""
    <div class="loading-modal-overlay">
        <div class="loading-modal">
            <h2>{title}</h2>
            <p>{message}</p>
            <div class="loading-spinner"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.rerun()

def show_success_notification(message):
    """Show success notification"""
    st.markdown(f"""
    <div class="success-notification">
        <strong>✅ {message}</strong>
    </div>
    """, unsafe_allow_html=True)
    time.sleep(0.5)

def run_full_analysis():
    """Run complete analysis pipeline"""
    if st.session_state.session_id is None:
        st.warning("Please upload NDVI map first!")
        return
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Step 1: Zone Analysis
        status_text.text("🔄 Analyzing zones...")
        progress_bar.progress(20)
        response = requests.post(
            f"{API_BASE_URL}/zones/analyze/{st.session_state.session_id}",
            params={"healthy_threshold": 0.6, "mild_threshold": 0.4}
        )
        if response.status_code == 200:
            st.session_state.zone_data = response.json()
        
        # Step 2: Disease Detection
        status_text.text("🔄 Detecting diseases...")
        progress_bar.progress(40)
        response = requests.post(f"{API_BASE_URL}/disease/detect/{st.session_state.session_id}")
        if response.status_code == 200:
            st.session_state.disease_data = response.json()
        
        # Step 3: Density
        status_text.text("🔄 Calculating density...")
        progress_bar.progress(60)
        response = requests.get(f"{API_BASE_URL}/density/calculate/{st.session_state.session_id}")
        if response.status_code == 200:
            st.session_state.density_data = response.json()
        
        # Step 4: Spray Recommendation
        status_text.text("🔄 Generating spray plan...")
        progress_bar.progress(80)
        response = requests.get(
            f"{API_BASE_URL}/spray/recommend/{st.session_state.session_id}",
            params={"crop_type": "wheat"}
        )
        if response.status_code == 200:
            st.session_state.spray_data = response.json()
        
        # Step 5: Profitability
        status_text.text("🔄 Analyzing profitability...")
        progress_bar.progress(95)
        response = requests.get(
            f"{API_BASE_URL}/profitability/analyze/{st.session_state.session_id}",
            params={"crop_type": "wheat"}
        )
        if response.status_code == 200:
            st.session_state.profitability_data = response.json()
        
        progress_bar.progress(100)
        status_text.text("✅ Analysis complete!")
        st.session_state.analysis_complete = True
        st.balloons()
        show_success_notification("Full analysis completed successfully!")
        time.sleep(1)
        st.rerun()
        
    except Exception as e:
        st.error(f"Error during analysis: {str(e)}")

# ==========================================
# PAGE FUNCTIONS
# ==========================================

def page_map_selection():
    """Map Selection Page - First screen where user selects/draws farm area"""
    st.markdown("## 🗺️ Select Your Farm Area")
    st.markdown("""
    <div class="feature-card">
        <p style="color: rgba(255, 255, 255, 0.8); margin-bottom: 1rem;">
            <strong>Instructions:</strong> Use the drawing tools on the map to select or draw your farm area. 
            You can draw a polygon, rectangle, or circle. Once you've selected your area, click "Proceed to AgroVision Dashboard" to continue.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create a folium map with drawing capabilities
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Allow user to set location or use default
        st.markdown("### 📍 Set Map Location (Optional)")
        location_col1, location_col2 = st.columns(2)
        with location_col1:
            center_lat = st.number_input("Latitude", value=23.8103, format="%.4f", key="map_lat")
        with location_col2:
            center_lon = st.number_input("Longitude", value=90.4125, format="%.4f", key="map_lon")
        
        # Create map
        m = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=10,
            tiles='OpenStreetMap'
        )
        
        # Try to add drawing plugin
        try:
            from folium.plugins import Draw
            
            draw = Draw(
                export=False,  # Remove export button to eliminate white space
                position='topleft',
                draw_options={
                    'polyline': False,
                    'polygon': {
                        'allowIntersection': False,
                        'showArea': True,
                        'drawError': {
                            'color': '#e1e100',
                            'message': '<strong>Oh snap!</strong> you can\'t draw that!'
                        },
                        'shapeOptions': {
                            'color': '#8b5cf6',
                            'fillColor': '#8b5cf6',
                            'fillOpacity': 0.3
                        }
                    },
                    'rectangle': {
                        'shapeOptions': {
                            'color': '#06b6d4',
                            'fillColor': '#06b6d4',
                            'fillOpacity': 0.3
                        }
                    },
                    'circle': {
                        'shapeOptions': {
                            'color': '#8b5cf6',
                            'fillColor': '#8b5cf6',
                            'fillOpacity': 0.3
                        }
                    },
                    'marker': False,
                    'circlemarker': False
                },
                edit_options={
                    'featureGroup': None,
                    'remove': True
                }
            )
            draw.add_to(m)
        except ImportError:
            # Fallback: Add a marker that user can place
            st.info("💡 Click on the map to place a marker, or use manual coordinates below")
            if st.button("Add Marker at Center"):
                folium.Marker(
                    [center_lat, center_lon],
                    popup="Farm Location",
                    icon=folium.Icon(color='purple', icon='info-sign')
                ).add_to(m)
        
        # Display map and get drawn features - map will fill the column width
        # Using a large width value so map fills the available column space
        map_data = st_folium(m, width=1000, height=500, returned_objects=["last_active_drawing", "last_object_clicked", "bounds"])
        
        # Process drawn features
        if map_data.get("last_active_drawing"):
            drawing = map_data["last_active_drawing"]
            if drawing:
                geometry = drawing.get("geometry", {})
                coordinates = geometry.get("coordinates", [])
                geom_type = geometry.get("type", "")
                
                if coordinates:
                    st.session_state.selected_coordinates = coordinates
                    st.session_state.selected_polygon = drawing
                    
                    # Calculate area if polygon
                    if geom_type == "Polygon" and len(coordinates) > 0:
                        try:
                            coords = coordinates[0]
                            polygon = Polygon([(coord[1], coord[0]) for coord in coords])  # lat, lon
                            area_m2 = polygon.area * 111320 * 111320  # Rough conversion to m²
                            area_ha = area_m2 / 10000
                            
                            st.session_state.selected_area_ha = area_ha
                            
                            st.success(f"✅ Area selected! Estimated size: {area_ha:.2f} hectares")
                        except Exception as e:
                            st.warning(f"Could not calculate area: {str(e)}")
                    elif geom_type == "Rectangle":
                        # Rectangle coordinates
                        bounds = drawing.get("bounds", {})
                        if bounds:
                            st.success("✅ Rectangle area selected!")
                    elif geom_type == "Circle":
                        # Circle coordinates
                        center = geometry.get("coordinates", [])
                        radius = drawing.get("radius", 0)
                        if center:
                            st.success(f"✅ Circle area selected! Radius: {radius:.0f}m")
        
        # Alternative: Manual coordinate input
        st.markdown("---")
        st.markdown("### 📝 Or Enter Coordinates Manually")
        manual_col1, manual_col2 = st.columns(2)
        with manual_col1:
            use_manual = st.checkbox("Use manual coordinates")
        with manual_col2:
            if use_manual:
                manual_area = st.number_input("Area (Hectares)", value=1.0, min_value=0.1, step=0.1)
                if st.button("Set Manual Selection"):
                    st.session_state.selected_coordinates = [[center_lon, center_lat]]
                    st.session_state.selected_area_ha = manual_area
                    st.session_state.selected_polygon = {
                        "type": "Feature",
                        "geometry": {
                            "type": "Point",
                            "coordinates": [center_lon, center_lat]
                        },
                        "properties": {"area_ha": manual_area}
                    }
                    st.success(f"✅ Manual area set: {manual_area} Ha at ({center_lat:.4f}, {center_lon:.4f})")
    
    with col2:
        st.markdown("""
        <div class="feature-card" style="padding: 1.5rem;">
            <h3 style="color: var(--text-primary); margin-bottom: 1rem;">Drawing Tools</h3>
            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 0.5rem;">
                <strong>📐 Polygon:</strong> Draw custom farm boundaries
            </p>
            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 0.5rem;">
                <strong>⬜ Rectangle:</strong> Select rectangular area
            </p>
            <p style="color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 1rem;">
                <strong>⭕ Circle:</strong> Select circular area
            </p>
            <p style="color: var(--text-secondary); font-size: 0.85rem;">
                Use the toolbar on the map to start drawing. Click on the map to place points for polygons.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Show selected area info
        if st.session_state.selected_coordinates:
            st.markdown("### Selected Area")
            if hasattr(st.session_state, 'selected_area_ha'):
                st.metric("Area", f"{st.session_state.selected_area_ha:.2f} Ha")
            
            # Show coordinates preview
            with st.expander("View Coordinates"):
                if st.session_state.selected_polygon:
                    st.json(st.session_state.selected_polygon)
                else:
                    st.write("Coordinates:", st.session_state.selected_coordinates)
    
    # Proceed button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Proceed to AgroVision Dashboard", type="primary", use_container_width=True):
            if st.session_state.selected_coordinates:
                st.session_state.map_selected = True
                st.session_state.show_sidebar = True  # Enable sidebar
                st.session_state.current_page = "Home"
                show_success_notification("Farm area selected! All features are now available in the sidebar.")
                time.sleep(1)
                st.rerun()
            else:
                st.warning("⚠️ Please select or draw an area on the map first!")

def page_home():
    """Home/Dashboard page"""
    st.markdown("## 🏠 Dashboard Overview")
    
    if st.session_state.session_id:
        render_summary_cards()
        
        st.markdown("---")
        st.markdown("### 📈 Quick Actions")
        
        col1, col2, col3 = st.columns(3, gap="medium")
        
        with col1:
            if st.button("🗺️ View NDVI Map", use_container_width=True, key="quick_ndvi"):
                st.session_state.current_page = "NDVI Map"
                st.rerun()
        
        with col2:
            if st.button("📊 Zone Analysis", use_container_width=True, key="quick_zone"):
                st.session_state.current_page = "Zone Analysis"
                st.rerun()
        
        with col3:
            if st.button("💰 View Profitability", use_container_width=True, key="quick_profit"):
                st.session_state.current_page = "Profit"
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 📋 Analysis Status")
        
        status_items = [
            ("NDVI Upload", st.session_state.ndvi_data is not None, "✅" if st.session_state.ndvi_data else "⏳"),
            ("Zone Analysis", st.session_state.zone_data is not None, "✅" if st.session_state.zone_data else "⏳"),
            ("Disease Detection", st.session_state.disease_data is not None, "✅" if st.session_state.disease_data else "⏳"),
            ("Density Analysis", st.session_state.density_data is not None, "✅" if st.session_state.density_data else "⏳"),
            ("Spray Plan", st.session_state.spray_data is not None, "✅" if st.session_state.spray_data else "⏳"),
            ("Profitability", st.session_state.profitability_data is not None, "✅" if st.session_state.profitability_data else "⏳"),
        ]
        
        for item, completed, icon in status_items:
            col1, col2 = st.columns([1, 4])
            with col1:
                st.markdown(f"### {icon}")
            with col2:
                status = "Completed" if completed else "Pending"
                color = "#06b6d4" if completed else "rgba(255, 255, 255, 0.5)"
                st.markdown(f"<p style='color: {color}; margin: 0.5rem 0;'><strong>{item}</strong> - {status}</p>", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="feature-card">
            <h2>👋 Welcome to AgroVision</h2>
            <p>Get started by uploading your NDVI map to begin analysis.</p>
            <p><strong>Features:</strong></p>
            <ul>
                <li>🌾 NDVI Health Mapping</li>
                <li>📊 Zone Stress Analysis</li>
                <li>🦠 Disease Detection</li>
                <li>🌱 Plant Density Analysis</li>
                <li>💧 Precision Spray Recommendations</li>
                <li>🌤️ Weather-Based Timing</li>
                <li>💰 Profitability Estimates</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Get Started - Upload NDVI Map", use_container_width=True, type="primary", key="get_started_btn"):
            st.session_state.current_page = "NDVI Map"
            st.rerun()

def page_ndvi_map():
    """NDVI Map upload and visualization"""
    st.markdown("## 🗺️ NDVI Map Upload & Visualization")
    
    # Display heatmap if NDVI data already exists
    if st.session_state.ndvi_data:
        st.markdown("### 🗺️ NDVI Field Health Map")
        st.markdown("""
        <div class="map-container">
        """, unsafe_allow_html=True)
        heatmap_base64 = st.session_state.ndvi_data["heatmap"]
        st.image(base64.b64decode(heatmap_base64), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Color Legend
        st.markdown("""
        <div class="legend">
            <div class="legend-item">
                <div class="legend-color" style="background: #00ff00;"></div>
                <span>Healthy (NDVI > 0.6)</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #ffff00;"></div>
                <span>Moderate (0.4-0.6)</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #ff0000;"></div>
                <span>Stressed (NDVI < 0.4)</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Statistics
        st.markdown("### 📊 NDVI Statistics")
        stats = st.session_state.ndvi_data["statistics"]
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Mean NDVI", f"{stats['mean']:.3f}")
        col2.metric("Min NDVI", f"{stats['min']:.3f}")
        col3.metric("Max NDVI", f"{stats['max']:.3f}")
        col4.metric("Std Dev", f"{stats['std']:.3f}")
        
        st.markdown("---")
        st.markdown("### ✅ NDVI Data Processed")
        st.success("🎉 Your NDVI map has been processed! Use the sidebar to access all analysis features:")
        st.markdown("""
        <div style="padding: 1rem; background: rgba(139, 92, 246, 0.1); border-radius: 8px; margin: 1rem 0;">
            <p><strong>Available Features:</strong></p>
            <ul>
                <li>📊 <strong>Zone Analysis</strong> - Zone-wise stress segmentation</li>
                <li>🦠 <strong>Disease Detection</strong> - AI-powered disease/pest risk detection</li>
                <li>🌱 <strong>Density Analysis</strong> - Plant density and growth uniformity</li>
                <li>💧 <strong>Spray Plan</strong> - Pesticide spraying recommendations</li>
                <li>🌤️ <strong>Weather</strong> - Rain-proof spray timing advisor</li>
                <li>💰 <strong>Profit Analysis</strong> - Crop profitability analysis</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # File upload section - only show if no NDVI data exists
    if not st.session_state.ndvi_data:
        st.markdown("### 📤 Upload NDVI File")
        st.info("👆 Please upload an NDVI GeoTIFF file to begin analysis")
    
    uploaded_file = st.file_uploader(
        "Upload NDVI GeoTIFF file",
        type=["tif", "tiff", "geotiff"],
        help="Upload a pre-processed NDVI GeoTIFF file",
        key="ndvi_file_uploader"  # Unique key to avoid duplicate ID error
    )
    
    if uploaded_file is not None:
        st.markdown("---")
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1], gap="medium")
        with col_btn2:
            if st.button("🚀 Process NDVI", type="primary", use_container_width=True, key="process_ndvi_btn"):
                # Show loading modal
                loading_placeholder = st.empty()
                with loading_placeholder.container():
                    st.markdown("""
                    <div class="loading-modal-overlay">
                        <div class="loading-modal">
                            <h2>Processing NDVI File</h2>
                            <p>Analyzing your NDVI data and generating health map...</p>
                            <div class="loading-spinner"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "image/tiff")}
                    response = requests.post(f"{API_BASE_URL}/ndvi/upload", files=files, timeout=60)
                    
                    if response.status_code == 200:
                        loading_placeholder.empty()  # Remove loading modal
                        data = response.json()
                        st.session_state.session_id = data["session_id"]
                        st.session_state.ndvi_data = data
                        # Enable sidebar after NDVI upload - user can now access all features
                        st.session_state.show_sidebar = True
                        # If map not selected yet, set a default area so sidebar shows
                        if not st.session_state.map_selected:
                            st.session_state.map_selected = True
                            if "selected_area_ha" not in st.session_state:
                                st.session_state.selected_area_ha = 1.0  # Default area
                        
                        show_success_notification("✅ NDVI file processed successfully! All features are now available in the sidebar.")
                        # Rerun to show sidebar and display results
                        st.rerun()
                        
                    else:
                        loading_placeholder.empty()
                        st.error(f"Error: {response.text}")
                
                except requests.exceptions.ConnectionError:
                    loading_placeholder.empty()
                    st.error("❌ Cannot connect to backend server!")
                    st.warning("Please start the backend server using `START_BOTH_SERVERS.bat`")
                except Exception as e:
                    loading_placeholder.empty()
                    st.error(f"Error: {str(e)}")
    elif not st.session_state.ndvi_data:
        st.info("👆 Please upload an NDVI GeoTIFF file to begin")

def page_zone_analysis():
    """Zone analysis page"""
    st.markdown("## 📊 Zone-Wise Stress Segmentation")
    
    if st.session_state.session_id is None:
        st.warning("Please upload NDVI file first!")
        return
    
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        healthy_threshold = st.slider("Healthy Threshold (Zone A)", 0.0, 1.0, 0.6, 0.05, key="healthy_threshold_slider")
    with col2:
        mild_threshold = st.slider("Mild Stress Threshold (Zone B)", 0.0, 1.0, 0.4, 0.05, key="mild_threshold_slider")
    
    st.markdown("---")
    if st.button("🔍 Analyze Zones", type="primary", use_container_width=True, key="analyze_zones_btn"):
        # Show loading modal
        loading_placeholder = st.empty()
        with loading_placeholder.container():
            st.markdown("""
            <div class="loading-modal-overlay">
                <div class="loading-modal">
                    <h2>Analyzing Zones</h2>
                    <p>Segmenting field into health zones based on NDVI thresholds...</p>
                    <div class="loading-spinner"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        try:
            response = requests.post(
                f"{API_BASE_URL}/zones/analyze/{st.session_state.session_id}",
                params={
                    "healthy_threshold": healthy_threshold,
                    "mild_threshold": mild_threshold
                }
            )
            
            if response.status_code == 200:
                loading_placeholder.empty()  # Remove loading modal
                data = response.json()
                st.session_state.zone_data = data
                
                show_success_notification("Zone analysis complete!")
                
                # Zone visualization
                st.markdown("### 🗺️ Zone Map")
                zone_viz = data["zone_visualization"]
                st.image(base64.b64decode(zone_viz), use_container_width=True)
                
                # Percentages
                st.markdown("### 📊 Zone Percentages")
                percentages = data["zone_percentages"]
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Zone A (Healthy)", f"{percentages['zone_a']:.1f}%")
                col2.metric("Zone B (Mild Stress)", f"{percentages['zone_b']:.1f}%")
                col3.metric("Zone C (High Stress)", f"{percentages['zone_c']:.1f}%")
                
                # Areas chart
                areas = data["zone_areas_m2"]
                areas_ha = {
                    "Zone A": areas["zone_a"] / 10000,
                    "Zone B": areas["zone_b"] / 10000,
                    "Zone C": areas["zone_c"] / 10000
                }
                
                fig = go.Figure(data=[
                    go.Bar(x=list(areas_ha.keys()), y=list(areas_ha.values()), 
                           marker_color=['#4caf50', '#ffc107', '#f44336'])
                ])
                fig.update_layout(
                    title="Zone Areas (Hectares)",
                    yaxis_title="Area (ha)",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)'
                )
                st.plotly_chart(fig, use_container_width=True)
                
            else:
                loading_placeholder.empty()
                st.error(f"Error: {response.text}")
        
        except Exception as e:
            loading_placeholder.empty()
            st.error(f"Error: {str(e)}")

def page_disease():
    """Disease detection page"""
    st.markdown("## 🦠 Disease Risk Detection")
    
    if st.session_state.session_id is None:
        st.warning("Please complete previous steps first")
        return
    
    st.markdown("### Option 1: Upload Leaf Image")
    uploaded_image = st.file_uploader(
        "Upload leaf close-up image",
        type=["jpg", "jpeg", "png"],
        key="disease_image_uploader"  # Unique key to avoid duplicate ID error
    )
    
    st.markdown("### Option 2: Analyze from NDVI Zones")
    use_ndvi = st.checkbox("Use NDVI zone analysis for disease detection")
    
    if st.button("🔍 Detect Disease", type="primary", use_container_width=True, key="detect_disease_btn"):
        with st.spinner("Detecting disease..."):
            try:
                if uploaded_image:
                    files = {"image": (uploaded_image.name, uploaded_image.getvalue(), uploaded_image.type)}
                    response = requests.post(
                        f"{API_BASE_URL}/disease/detect/{st.session_state.session_id}",
                        files=files
                    )
                elif use_ndvi:
                    response = requests.post(
                        f"{API_BASE_URL}/disease/detect/{st.session_state.session_id}"
                    )
                else:
                    st.warning("Please upload an image or select NDVI zone analysis")
                    return
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.disease_data = data
                    
                    show_success_notification("Disease detection complete!")
                    
                    disease_name = data["disease_detected"]
                    confidence = data["confidence"]
                    risk_level = data["risk_level"]
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Disease Detected", disease_name)
                    with col2:
                        st.metric("Confidence", f"{confidence*100:.1f}%")
                    
                    if risk_level == "High":
                        st.error(f"⚠️ High Risk: {disease_name} detected with {confidence*100:.1f}% confidence")
                    else:
                        st.success(f"✅ Low Risk: {disease_name}")
                    
                    # Confidence gauge
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = confidence * 100,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Confidence Score"},
                        gauge = {
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "#4caf50" if confidence > 0.7 else "#ffc107"},
                            'steps': [
                                {'range': [0, 50], 'color': "lightgray"},
                                {'range': [50, 80], 'color': "gray"}
                            ],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 70
                            }
                        }
                    ))
                    fig.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                    st.plotly_chart(fig, use_container_width=True)
                    
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")

def page_density():
    """Plant density page"""
    st.markdown("## 🌱 Plant Density Analysis")
    
    if st.session_state.session_id is None:
        st.warning("Please complete previous steps first")
        return
    
    if st.button("📊 Calculate Plant Density", type="primary", use_container_width=True, key="calculate_density_btn"):
        with st.spinner("Calculating plant density..."):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/density/calculate/{st.session_state.session_id}"
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.density_data = data
                    
                    show_success_notification("Plant density analysis complete!")
                    
                    density_stats = data["density_stats"]
                    
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Zone A Density", f"{density_stats['zone_a']['density_percentage']:.1f}%")
                    col2.metric("Zone B Density", f"{density_stats['zone_b']['density_percentage']:.1f}%")
                    col3.metric("Zone C Density", f"{density_stats['zone_c']['density_percentage']:.1f}%")
                    
                    # Density chart
                    zones = ['Zone A', 'Zone B', 'Zone C']
                    densities = [
                        density_stats['zone_a']['density_percentage'],
                        density_stats['zone_b']['density_percentage'],
                        density_stats['zone_c']['density_percentage']
                    ]
                    
                    fig = go.Figure(data=[
                        go.Bar(x=zones, y=densities, marker_color=['#4caf50', '#ffc107', '#f44336'],
                               text=[f"{d:.1f}%" for d in densities], textposition='auto')
                    ])
                    fig.update_layout(
                        title="Plant Density by Zone",
                        yaxis_title="Density (%)",
                        yaxis_range=[0, 100],
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")

def page_spray_plan():
    """Spray recommendation page"""
    st.markdown("## 💧 Pesticide Spray Recommendation")
    
    if st.session_state.session_id is None:
        st.warning("Please complete previous steps first")
        return
    
    crop_type = st.selectbox("Select Crop Type", ["wheat", "corn", "rice", "soybean", "cotton"])
    
    if st.button("💧 Get Spray Recommendation", type="primary", use_container_width=True, key="get_spray_btn"):
        with st.spinner("Calculating spray recommendation..."):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/spray/recommend/{st.session_state.session_id}",
                    params={"crop_type": crop_type}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.spray_data = data
                    
                    show_success_notification("Spray recommendation generated!")
                    
                    rec = data["recommendation"]
                    
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Pesticide Dose", f"{rec['dose_ml']:.0f} ml")
                    col2.metric("Water Volume", f"{rec['water_volume_l']:.0f} L")
                    col3.metric("Target Area", f"{rec['target_area_ha']:.2f} ha")
                    col4.metric("Estimated Cost", f"${rec['estimated_cost_usd']:.2f}")
                    
                    # Cost savings
                    st.markdown("### 💰 Cost Savings")
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Blanket Spray Cost", f"${rec['blanket_spray_cost_usd']:.2f}")
                    with col2:
                        st.metric("Cost Saved", f"${rec['cost_saved_usd']:.2f}", 
                                 delta=f"{rec['savings_percentage']:.1f}% savings")
                    
                    # Savings chart
                    fig = go.Figure(data=[
                        go.Bar(x=['Precision Spray', 'Blanket Spray'],
                               y=[rec['estimated_cost_usd'], rec['blanket_spray_cost_usd']],
                               marker_color=['#4caf50', '#f44336'],
                               text=[f"${rec['estimated_cost_usd']:.2f}", f"${rec['blanket_spray_cost_usd']:.2f}"],
                               textposition='auto')
                    ])
                    fig.update_layout(
                        title="Cost Comparison: Precision vs Blanket Spray",
                        yaxis_title="Cost (USD)",
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                    if rec.get("strategy"):
                        st.markdown("### 📋 Spray Strategy")
                        for strategy in rec["strategy"]:
                            st.info(strategy)
                    
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")

def page_weather():
    """Weather timing page"""
    st.markdown("## 🌤️ Rain-Safe Spray Timing Advisor")
    
    col1, col2 = st.columns(2)
    with col1:
        latitude = st.number_input("Latitude", value=40.7128, format="%.4f")
    with col2:
        longitude = st.number_input("Longitude", value=-74.0060, format="%.4f")
    
    if st.button("🌤️ Check Weather", type="primary", use_container_width=True, key="check_weather_btn"):
        with st.spinner("Checking weather conditions..."):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/weather/spray-timing",
                    params={"lat": latitude, "lon": longitude}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.weather_data = data
                    
                    if data.get("mock"):
                        st.warning("⚠️ Using mock weather data. Configure OpenWeather API key for real data.")
                    
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Weather", data.get("current_weather", "Unknown"))
                    col2.metric("Temperature", f"{data.get('temperature', 0):.1f}°C")
                    col3.metric("Rain Probability (4h)", f"{data.get('rain_probability_4h', 0):.1f}%")
                    
                    recommendation = data.get("recommendation", "Unknown")
                    safe_to_spray = data.get("safe_to_spray", False)
                    
                    if safe_to_spray:
                        st.success(f"✅ {recommendation}")
                        st.info(f"⏰ Recommended Spray Window: {data.get('spray_window', 'Unknown')}")
                    else:
                        st.error(f"❌ {recommendation}")
                        st.warning(f"⏰ {data.get('spray_window', 'Wait for better conditions')}")
                    
                    # Rain probability gauge
                    rain_prob = data.get("rain_probability_4h", 0)
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = rain_prob,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Rain Probability (4h)"},
                        gauge = {
                            'axis': {'range': [None, 100]},
                            'bar': {'color': "#f44336" if rain_prob > 40 else "#4caf50"},
                            'steps': [
                                {'range': [0, 40], 'color': "lightgreen"},
                                {'range': [40, 100], 'color': "lightcoral"}
                            ],
                            'threshold': {
                                'line': {'color': "red", 'width': 4},
                                'thickness': 0.75,
                                'value': 40
                            }
                        }
                    ))
                    fig.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
                    st.plotly_chart(fig, use_container_width=True)
                    
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")

def page_profit():
    """Profitability analysis page"""
    st.markdown("## 💰 Profitability Estimate Summary")
    
    if st.session_state.session_id is None:
        st.warning("Please complete previous steps first")
        return
    
    crop_type = st.selectbox("Select Crop Type", ["wheat", "corn", "rice", "soybean", "cotton"], key="profit_crop_select")
    
    st.markdown("---")
    if st.button("💰 Analyze Profitability", type="primary", use_container_width=True, key="analyze_profit_btn"):
        with st.spinner("Calculating profitability..."):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/profitability/analyze/{st.session_state.session_id}",
                    params={"crop_type": crop_type}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.session_state.profitability_data = data
                    
                    show_success_notification("Profitability analysis complete!")
                    
                    profit = data["profitability"]
                    
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Yield Gain", f"{profit['yield_gain_tons']:.2f} tons")
                    col2.metric("Revenue Improvement", f"${profit['revenue_improvement_usd']:.2f}")
                    col3.metric("Intervention Cost", f"${profit['intervention_cost_usd']:.2f}")
                    col4.metric("Net Profit", f"${profit['net_profit_usd']:.2f}", 
                               delta=f"{profit['roi_percentage']:.1f}% ROI")
                    
                    # ROI chart
                    fig = go.Figure(data=[
                        go.Bar(x=['Intervention Cost', 'Revenue Gain', 'Net Profit'],
                               y=[profit['intervention_cost_usd'], 
                                  profit['revenue_improvement_usd'],
                                  profit['net_profit_usd']],
                               marker_color=['#f44336', '#4caf50', '#2196f3'],
                               text=[f"${v:.2f}" for v in [
                                   profit['intervention_cost_usd'],
                                   profit['revenue_improvement_usd'],
                                   profit['net_profit_usd']
                               ]],
                               textposition='auto')
                    ])
                    fig.update_layout(
                        title="Profitability Breakdown",
                        yaxis_title="Amount (USD)",
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Yield by zone
                    zone_yields = {
                        'Zone B': profit['zone_b_yield_gain_tons'],
                        'Zone C': profit['zone_c_yield_gain_tons']
                    }
                    
                    fig2 = go.Figure(data=[
                        go.Bar(x=list(zone_yields.keys()), y=list(zone_yields.values()),
                               marker_color=['#ffc107', '#f44336'],
                               text=[f"{v:.2f} tons" for v in zone_yields.values()],
                               textposition='auto')
                    ])
                    fig2.update_layout(
                        title="Yield Gain by Zone",
                        yaxis_title="Yield Gain (tons)",
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)'
                    )
                    st.plotly_chart(fig2, use_container_width=True)
                    
                    st.balloons()
                    
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")

# ==========================================
# MAIN APP
# ==========================================

def main():
    # ALWAYS render sidebar FIRST if we should show it (after map selection OR after NDVI upload)
    # This ensures Streamlit creates the sidebar element in the DOM
    should_show_sidebar = st.session_state.map_selected or st.session_state.show_sidebar
    
    if not should_show_sidebar:
        # Hide sidebar ONLY when we haven't selected map AND haven't uploaded NDVI
        st.markdown("""
        <style>
        section[data-testid="stSidebar"],
        div[data-testid="stSidebar"],
        [data-testid="stSidebar"] {
            visibility: hidden !important;
            display: none !important;
        }
        .main .block-container {
            max-width: 100% !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        button[data-testid="baseButton-header"] {
            display: none !important;
        }
        </style>
        """, unsafe_allow_html=True)
        # Show map selection page
        if st.session_state.current_page == "Map Selection":
            page_map_selection()
        else:
            # If somehow on another page without sidebar, redirect to map selection
            st.session_state.current_page = "Map Selection"
            page_map_selection()
        return
    
    # SIDEBAR IS VISIBLE - Render it FIRST before any other content
    # Remove any hiding styles and ensure it's visible
    st.markdown("""
    <style>
    /* Force sidebar to be visible - override any hiding styles */
    section[data-testid="stSidebar"],
    div[data-testid="stSidebar"],
    [data-testid="stSidebar"] {
        visibility: visible !important;
        display: flex !important;
        width: 21rem !important;
        min-width: 21rem !important;
    }
    section[data-testid="stSidebar"] > div,
    [data-testid="stSidebar"] > div {
        visibility: visible !important;
        display: block !important;
    }
    /* Ensure sidebar content is visible */
    section[data-testid="stSidebar"] *,
    [data-testid="stSidebar"] * {
        visibility: visible !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # CRITICAL: Render sidebar BEFORE any page content
    # This must be called to create the sidebar in Streamlit's DOM
    render_sidebar()
    
    # Show header for pages with sidebar
    render_header()
    
    # Route to appropriate page
    if st.session_state.current_page == "Map Selection":
        # If on map selection but sidebar should show, redirect to Home or NDVI Map
        if st.session_state.show_sidebar or st.session_state.map_selected:
            if st.session_state.ndvi_data:
                st.session_state.current_page = "NDVI Map"
            else:
                st.session_state.current_page = "Home"
            st.rerun()
        else:
            page_map_selection()
    elif st.session_state.current_page == "Home":
        page_home()
    elif st.session_state.current_page == "NDVI Map":
        page_ndvi_map()
    elif st.session_state.current_page == "Zone Analysis":
        page_zone_analysis()
    elif st.session_state.current_page == "Disease":
        page_disease()
    elif st.session_state.current_page == "Density":
        page_density()
    elif st.session_state.current_page == "Spray Plan":
        page_spray_plan()
    elif st.session_state.current_page == "Weather":
        page_weather()
    elif st.session_state.current_page == "Profit":
        page_profit()

if __name__ == "__main__":
    main()
