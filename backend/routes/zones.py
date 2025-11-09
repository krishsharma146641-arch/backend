from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import numpy as np

from ..utils.ndvi_processor import load_ndvi_geotiff
from ..utils.zone_segmentation import (
    segment_zones, 
    calculate_zone_percentages, 
    create_zone_visualization,
    calculate_zone_area
)

router = APIRouter()
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"

@router.post("/analyze/{session_id}")
async def analyze_zones(session_id: str, healthy_threshold: float = 0.6, mild_threshold: float = 0.4):
    """Analyze zones from NDVI data"""
    try:
        # Find NDVI file for session
        files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
        if not files:
            raise HTTPException(status_code=404, detail="NDVI file not found for session")
        
        file_path = files[0]
        
        # Load NDVI
        ndvi_array, metadata = load_ndvi_geotiff(str(file_path))
        transform = metadata["transform"]
        
        # Segment zones
        zone_array = segment_zones(ndvi_array, healthy_threshold, mild_threshold)
        
        # Calculate percentages
        percentages = calculate_zone_percentages(zone_array)
        
        # Create visualization
        zone_visualization = create_zone_visualization(zone_array)
        
        # Calculate areas
        zone_a_area = calculate_zone_area(zone_array, transform, 1)
        zone_b_area = calculate_zone_area(zone_array, transform, 2)
        zone_c_area = calculate_zone_area(zone_array, transform, 3)
        
        # Save zone array for later use
        zone_file_path = UPLOAD_DIR / f"{session_id}_zones.npy"
        np.save(zone_file_path, zone_array)
        
        return JSONResponse({
            "session_id": session_id,
            "zone_percentages": percentages,
            "zone_areas_m2": {
                "zone_a": round(zone_a_area, 2),
                "zone_b": round(zone_b_area, 2),
                "zone_c": round(zone_c_area, 2)
            },
            "zone_visualization": zone_visualization,
            "thresholds": {
                "healthy": healthy_threshold,
                "mild": mild_threshold
            }
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing zones: {str(e)}")

