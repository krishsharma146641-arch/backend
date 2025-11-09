from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import numpy as np

from ..utils.spray_planner import calculate_spray_recommendation, get_spray_strategy

router = APIRouter()
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"

@router.get("/recommend/{session_id}")
async def get_spray_recommendation(session_id: str, crop_type: str = "wheat"):
    """Get pesticide spray recommendation"""
    try:
        # Load zones to get areas
        zone_file = UPLOAD_DIR / f"{session_id}_zones.npy"
        if not zone_file.exists():
            raise HTTPException(status_code=404, detail="Zones not analyzed")
        
        zone_array = np.load(zone_file)
        
        # Load NDVI for transform
        ndvi_files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
        if not ndvi_files:
            raise HTTPException(status_code=404, detail="NDVI file not found")
        
        from ..utils.ndvi_processor import load_ndvi_geotiff
        from ..utils.zone_segmentation import calculate_zone_area, calculate_zone_percentages
        
        _, metadata = load_ndvi_geotiff(str(ndvi_files[0]))
        transform = metadata["transform"]
        
        # Calculate areas
        zone_b_area = calculate_zone_area(zone_array, transform, 2)
        zone_c_area = calculate_zone_area(zone_array, transform, 3)
        
        # Get percentages
        percentages = calculate_zone_percentages(zone_array)
        
        # Calculate spray recommendation
        recommendation = calculate_spray_recommendation(zone_b_area, zone_c_area, crop_type)
        
        # Get disease info if available (simplified)
        disease_detected = "Unknown"  # Could be fetched from disease detection endpoint
        
        # Get strategy
        strategy = get_spray_strategy(
            percentages["zone_b"], 
            percentages["zone_c"], 
            disease_detected
        )
        
        recommendation["strategy"] = strategy
        
        return JSONResponse({
            "session_id": session_id,
            "recommendation": recommendation
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating spray recommendation: {str(e)}")

