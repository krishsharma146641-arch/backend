import streamlit as st
import requests
import base64
from io import BytesIO
from PIL import Image
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import os

# Page config
st.set_page_config(
    page_title="AgriDetect - Farm Health & Disease Early Warning System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for improved UI
st.markdown("""
<style>
    /* Progress indicator styling */
    .progress-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .step-indicator {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin: 0.5rem 0;
    }
    .step-circle {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        color: white;
    }
    .step-completed {
        background: #10b981;
    }
    .step-active {
        background: #3b82f6;
        box-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
    }
    .step-pending {
        background: #9ca3af;
    }
    .step-locked {
        background: #6b7280;
        opacity: 0.6;
    }
    
    /* File upload styling */
    .upload-area {
        border: 3px dashed #3b82f6;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background: #f0f9ff;
        margin: 1rem 0;
    }
    
    /* Card styling */
    .info-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    /* Button improvements */
    .stButton>button {
        border-radius: 8px;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# API base URL
API_BASE_URL = "http://localhost:8000/api"

# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = None
if "current_step" not in st.session_state:
    st.session_state.current_step = 1
if "completed_steps" not in st.session_state:
    st.session_state.completed_steps = set()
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

# Step definitions
STEPS = [
    {"num": 1, "name": "Upload NDVI Map", "icon": "📤", "description": "Upload and process your NDVI GeoTIFF file"},
    {"num": 2, "name": "Zone Analysis", "icon": "🗺️", "description": "Segment field into health zones"},
    {"num": 3, "name": "Disease Detection", "icon": "🦠", "description": "Detect crop diseases and assess risk"},
    {"num": 4, "name": "Plant Density", "icon": "📊", "description": "Calculate plant density per zone"},
    {"num": 5, "name": "Spray Recommendation", "icon": "💧", "description": "Get precision spray recommendations"},
    {"num": 6, "name": "Weather Timing", "icon": "🌤️", "description": "Find optimal spray timing"},
    {"num": 7, "name": "Profitability Analysis", "icon": "💰", "description": "Estimate ROI and yield gains"}
]

def render_progress_indicator():
    """Render visual progress indicator showing current step and completion status"""
    progress_html = '<div class="progress-container">'
    progress_html += '<h4 style="color: white; margin-bottom: 1rem;">Progress: Step {} of {}</h4>'.format(
        st.session_state.current_step, len(STEPS)
    )
    progress_html += '<div class="step-indicator">'
    
    for step in STEPS:
        step_num = step["num"]
        is_completed = step_num in st.session_state.completed_steps
        is_active = step_num == st.session_state.current_step
        is_locked = step_num > st.session_state.current_step and not is_completed
        
        if is_completed:
            circle_class = "step-completed"
            icon = "✓"
        elif is_active:
            circle_class = "step-active"
            icon = str(step_num)
        elif is_locked:
            circle_class = "step-locked"
            icon = "🔒"
        else:
            circle_class = "step-pending"
            icon = str(step_num)
        
        progress_html += f'''
        <div style="flex: 1; text-align: center;">
            <div class="step-circle {circle_class}">{icon}</div>
            <div style="margin-top: 0.5rem; color: white; font-size: 0.8rem;">{step["name"]}</div>
        </div>
        '''
    
    progress_html += '</div></div>'
    st.markdown(progress_html, unsafe_allow_html=True)

def render_sidebar_navigation():
    """Enhanced sidebar navigation with completion status"""
    with st.sidebar:
        st.header("📋 Navigation")
        st.markdown("---")
        
        for step in STEPS:
            step_num = step["num"]
            is_completed = step_num in st.session_state.completed_steps
            is_active = step_num == st.session_state.current_step
            is_accessible = step_num == 1 or step_num <= max(st.session_state.completed_steps, default=0) + 1
            
            # Determine button label
            if is_completed:
                label = f"✓ {step['icon']} {step['name']}"
                button_type = "secondary"
            elif is_active:
                label = f"▶ {step['icon']} {step['name']}"
                button_type = "primary"
            elif not is_accessible:
                label = f"🔒 {step['icon']} {step['name']}"
                button_type = "secondary"
            else:
                label = f"{step['icon']} {step['name']}"
                button_type = "secondary"
            
            # Add description tooltip
            with st.container():
                if st.button(
                    label,
                    key=f"nav_{step_num}",
                    use_container_width=True,
                    disabled=not is_accessible and not is_active,
                    type=button_type if is_active else "secondary"
                ):
                    st.session_state.current_step = step_num
                    st.rerun()
                
                # Show description on hover (via expander for now)
                if is_active:
                    with st.expander("ℹ️ What is this step?", expanded=False):
                        st.caption(step["description"])
        
        st.markdown("---")
        st.caption(f"**Current Step:** {st.session_state.current_step}/7")
        if st.session_state.completed_steps:
            st.caption(f"**Completed:** {len(st.session_state.completed_steps)} steps")

def check_prerequisites(step_num):
    """Check if prerequisites are met for a step"""
    if step_num == 1:
        return True, None
    elif step_num == 2:
        if st.session_state.session_id is None:
            return False, "Please upload an NDVI map on Screen 1 first"
        return True, None
    elif step_num == 3:
        if st.session_state.session_id is None:
            return False, "Please complete Screen 1 (Upload NDVI) first"
        return True, None
    elif step_num == 4:
        if st.session_state.session_id is None:
            return False, "Please complete Screen 1 (Upload NDVI) first"
        return True, None
    elif step_num == 5:
        if st.session_state.session_id is None:
            return False, "Please complete Screen 1 (Upload NDVI) first"
        return True, None
    elif step_num == 6:
        return True, None  # Weather screen works independently
    elif step_num == 7:
        if st.session_state.session_id is None:
            return False, "Please complete Screen 1 (Upload NDVI) first"
        return True, None
    return True, None

def render_preview_mode(step_num, message):
    """Render preview mode for blocked screens"""
    step = STEPS[step_num - 1]
    
    st.warning(f"🔒 **{step['name']} is locked**")
    st.info(f"**Why?** {message}")
    
    st.markdown("### 📋 Requirements Checklist")
    requirements = {
        2: ["✓ Upload NDVI file (Screen 1)"],
        3: ["✓ Upload NDVI file (Screen 1)", "✓ Complete zone analysis (Screen 2)"],
        4: ["✓ Upload NDVI file (Screen 1)", "✓ Complete zone analysis (Screen 2)"],
        5: ["✓ Upload NDVI file (Screen 1)", "✓ Complete zone analysis (Screen 2)"],
        7: ["✓ Upload NDVI file (Screen 1)", "✓ Complete zone analysis (Screen 2)"]
    }
    
    if step_num in requirements:
        for req in requirements[step_num]:
            st.markdown(f"- {req}")
    
    st.markdown("---")
    st.markdown("### 🎯 What you'll see here:")
    
    previews = {
        2: "Zone segmentation map showing healthy (green), mild stress (yellow), and high stress (red) areas with percentages and area calculations.",
        3: "Disease detection results with confidence scores, risk levels, and visual indicators for detected crop diseases.",
        4: "Plant density statistics and graphs showing density percentages and uniformity indices for each zone.",
        5: "Precision spray recommendations with pesticide doses, water volumes, cost savings compared to blanket spraying, and spray strategy.",
        7: "Profitability analysis showing yield gains, revenue improvements, ROI calculations, and cost/benefit breakdowns."
    }
    
    if step_num in previews:
        st.info(previews[step_num])
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"← Go to Screen {step_num - 1}", use_container_width=True):
            st.session_state.current_step = step_num - 1
            st.rerun()
    with col2:
        if st.button("Go to Screen 1 →", use_container_width=True):
            st.session_state.current_step = 1
            st.rerun()

def format_file_size(size_bytes):
    """Format file size in human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

def main():
    # Header with progress indicator
    st.title("🌾 AgriDetect – Large Scale Farm Health & Disease Early Warning System")
    render_progress_indicator()
    st.markdown("---")
    
    # Sidebar navigation
    render_sidebar_navigation()
    
    # Check prerequisites
    can_access, error_msg = check_prerequisites(st.session_state.current_step)
    
    # Main content based on current step
    if st.session_state.current_step == 1:
        screen_upload_ndvi()
    elif st.session_state.current_step == 2:
        if can_access:
            screen_zone_analysis()
        else:
            render_preview_mode(2, error_msg)
    elif st.session_state.current_step == 3:
        if can_access:
            screen_disease_detection()
        else:
            render_preview_mode(3, error_msg)
    elif st.session_state.current_step == 4:
        if can_access:
            screen_plant_density()
        else:
            render_preview_mode(4, error_msg)
    elif st.session_state.current_step == 5:
        if can_access:
            screen_spray_recommendation()
        else:
            render_preview_mode(5, error_msg)
    elif st.session_state.current_step == 6:
        screen_weather_timing()
    elif st.session_state.current_step == 7:
        if can_access:
            screen_profitability()
        else:
            render_preview_mode(7, error_msg)

def screen_upload_ndvi():
    """Enhanced Screen 1: Upload NDVI Map"""
    step = STEPS[0]
    st.header(f"{step['icon']} {step['name']}")
    st.caption(step['description'])
    st.markdown("---")
    
    # Enhanced file upload section
    st.markdown("### 📁 Upload Your NDVI File")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        uploaded_file = st.file_uploader(
            "Choose NDVI GeoTIFF file",
            type=["tif", "tiff", "geotiff"],
            help="Upload a pre-processed NDVI GeoTIFF file. NDVI values should range from -1 to 1."
        )
    
    with col2:
        st.markdown("#### 📥 Sample File")
        sample_path = "data/sample_ndvi.tif"
        if os.path.exists(sample_path):
            with open(sample_path, "rb") as f:
                st.download_button(
                    "Download Sample NDVI",
                    f.read(),
                    "sample_ndvi.tif",
                    "image/tiff",
                    use_container_width=True
                )
        else:
            st.info("Sample file not available")
    
    if uploaded_file is not None:
        # File metadata display
        st.success("✅ File selected successfully!")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("File Name", uploaded_file.name)
        with col2:
            st.metric("File Size", format_file_size(uploaded_file.size))
        with col3:
            st.metric("File Type", uploaded_file.type or "GeoTIFF")
        with col4:
            st.metric("Status", "Ready to Process")
        
        # File preview (if image)
        try:
            img = Image.open(uploaded_file)
            st.image(img, caption="File Preview", use_container_width=True)
        except:
            st.info("Preview not available for this file type")
        
        if st.button("🚀 Process NDVI File", type="primary", use_container_width=True):
            with st.spinner("Processing NDVI file... This may take a few moments."):
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    status_text.text("Uploading file to server...")
                    progress_bar.progress(20)
                    
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "image/tiff")}
                    response = requests.post(f"{API_BASE_URL}/ndvi/upload", files=files, timeout=60)
                    
                    progress_bar.progress(60)
                    status_text.text("Processing NDVI data...")
                    
                    if response.status_code == 200:
                        progress_bar.progress(80)
                        data = response.json()
                        st.session_state.session_id = data["session_id"]
                        st.session_state.ndvi_data = data
                        st.session_state.completed_steps.add(1)
                        
                        progress_bar.progress(100)
                        status_text.text("✅ Processing complete!")
                        
                        st.balloons()
                        st.success("✅ NDVI file processed successfully!")
                        
                        # Display heatmap
                        st.subheader("🗺️ NDVI Field Health Map")
                        heatmap_base64 = data["heatmap"]
                        st.image(base64.b64decode(heatmap_base64), use_container_width=True)
                        
                        # Display statistics in cards
                        st.subheader("📊 NDVI Statistics")
                        col1, col2, col3, col4 = st.columns(4)
                        stats = data["statistics"]
                        col1.metric("Mean NDVI", f"{stats['mean']:.3f}", 
                                   help="Average NDVI value across the field")
                        col2.metric("Min NDVI", f"{stats['min']:.3f}",
                                   help="Lowest NDVI value (most stressed)")
                        col3.metric("Max NDVI", f"{stats['max']:.3f}",
                                   help="Highest NDVI value (healthiest)")
                        col4.metric("Std Dev", f"{stats['std']:.3f}",
                                   help="Variability in NDVI values")
                        
                        # Metadata
                        with st.expander("📋 File Metadata", expanded=False):
                            metadata = data.get("metadata", {})
                            st.json(metadata)
                        
                        # Next step button
                        st.markdown("---")
                        col1, col2, col3 = st.columns([1, 2, 1])
                        with col2:
                            if st.button("➡️ Continue to Zone Analysis", type="primary", use_container_width=True):
                                st.session_state.current_step = 2
                                st.rerun()
                    else:
                        st.error(f"Server error: {response.status_code}")
                        st.info("Please make sure the backend server is running on http://localhost:8000")
                
                except requests.exceptions.ConnectionError as e:
                    st.error("❌ Cannot connect to backend server!")
                    st.warning("**Backend server is not running.**")
                    st.info("""
                    **To fix this:**
                    1. Double-click `START_BOTH_SERVERS.bat` to start both servers
                    2. Or run `start_backend.bat` to start just the backend
                    3. Wait for the backend to start (check http://localhost:8000/docs)
                    4. Then try uploading the file again
                    """)
                except Exception as e:
                    st.error(f"Error processing file: {str(e)}")
                    if "Connection" in str(e) or "refused" in str(e).lower():
                        st.info("💡 **Tip:** Make sure the backend server is running on port 8000")
    else:
        # Enhanced empty state
        st.info("""
        👆 **Get Started:**
        - Upload your NDVI GeoTIFF file above, or
        - Download the sample file to test the system
        
        **What is NDVI?** Normalized Difference Vegetation Index measures plant health.
        Values range from -1 (water/no vegetation) to +1 (healthy vegetation).
        """)
        
        with st.expander("ℹ️ Learn more about NDVI requirements"):
            st.markdown("""
            **NDVI File Requirements:**
            - Format: GeoTIFF (.tif, .tiff, .geotiff)
            - Values: Should be normalized between -1 and 1
            - Coordinate System: Any valid geospatial reference system
            - Resolution: Higher resolution provides better analysis
            
            **How to create NDVI files:**
            - Use drone imagery with multispectral sensors
            - Process with software like WebODM, Pix4D, or Agisoft
            - Calculate: NDVI = (NIR - Red) / (NIR + Red)
            """)

# Continue with other screen functions...
# (I'll add the rest in the next part due to length)

if __name__ == "__main__":
    main()

