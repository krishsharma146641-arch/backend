from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import numpy as np

from ..utils.profitability import calculate_profitability
from ..utils.zone_segmentation import calculate_zone_area

router = APIRouter()
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"

@router.get("/analyze/{session_id}")
async def analyze_profitability(session_id: str, crop_type: str = "wheat"):
    """Analyze profitability gains"""
    try:
        # Load zones
        zone_file = UPLOAD_DIR / f"{session_id}_zones.npy"
        if not zone_file.exists():
            raise HTTPException(status_code=404, detail="Zones not analyzed")
        
        zone_array = np.load(zone_file)
        
        # Load NDVI for transform
        ndvi_files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
        if not ndvi_files:
            raise HTTPException(status_code=404, detail="NDVI file not found")
        
        from ..utils.ndvi_processor import load_ndvi_geotiff
        
        _, metadata = load_ndvi_geotiff(str(ndvi_files[0]))
        transform = metadata["transform"]
        
        # Calculate areas in hectares
        zone_b_area_m2 = calculate_zone_area(zone_array, transform, 2)
        zone_c_area_m2 = calculate_zone_area(zone_array, transform, 3)
        zone_b_area_ha = zone_b_area_m2 / 10000
        zone_c_area_ha = zone_c_area_m2 / 10000
        
        # Get spray cost from spray recommendation
        from ..utils.spray_planner import calculate_spray_recommendation
        spray_rec = calculate_spray_recommendation(zone_b_area_m2, zone_c_area_m2, crop_type)
        intervention_cost = spray_rec["estimated_cost_usd"]
        
        # Calculate profitability
        profit_analysis = calculate_profitability(
            zone_b_area_ha, 
            zone_c_area_ha, 
            crop_type, 
            intervention_applied=True
        )
        
        # Update with intervention cost
        profit_analysis["intervention_cost_usd"] = intervention_cost
        profit_analysis["net_profit_usd"] = profit_analysis["revenue_improvement_usd"] - intervention_cost
        profit_analysis["roi_percentage"] = (
            (profit_analysis["net_profit_usd"] / intervention_cost * 100) 
            if intervention_cost > 0 else 0
        )
        
        return JSONResponse({
            "session_id": session_id,
            "profitability": profit_analysis
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing profitability: {str(e)}")

