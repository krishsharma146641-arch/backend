from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import numpy as np

from ..utils.ndvi_processor import load_ndvi_geotiff
from ..utils.plant_density import get_zone_density_stats

router = APIRouter()
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"

@router.get("/calculate/{session_id}")
async def calculate_density(session_id: str):
    """Calculate plant density for all zones"""
    try:
        # Load NDVI
        ndvi_files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
        if not ndvi_files:
            raise HTTPException(status_code=404, detail="NDVI file not found")
        
        ndvi_array, _ = load_ndvi_geotiff(str(ndvi_files[0]))
        
        # Load zones
        zone_file = UPLOAD_DIR / f"{session_id}_zones.npy"
        if not zone_file.exists():
            raise HTTPException(status_code=404, detail="Zones not analyzed. Please analyze zones first.")
        
        zone_array = np.load(zone_file)
        
        # Calculate density stats
        density_stats = get_zone_density_stats(ndvi_array, zone_array)
        
        return JSONResponse({
            "session_id": session_id,
            "density_stats": density_stats
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating density: {str(e)}")

