from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import numpy as np

from ..utils.ndvi_processor import load_ndvi_geotiff
from ..utils.zone_segmentation import segment_zones
from ..utils.disease_detector import get_disease_detector

router = APIRouter()
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"

@router.post("/detect/{session_id}")
async def detect_disease(session_id: str, image: UploadFile = File(None)):
    """Detect disease from uploaded image or NDVI zone analysis"""
    try:
        detector = get_disease_detector()
        
        # If image uploaded, use it directly
        if image:
            # Save uploaded image
            image_path = UPLOAD_DIR / f"{session_id}_disease_{image.filename}"
            with open(image_path, "wb") as f:
                content = await image.read()
                f.write(content)
            
            disease_name, confidence = detector.detect(str(image_path))
        
        else:
            # Use NDVI zone analysis
            # Load NDVI and zones
            ndvi_files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
            if not ndvi_files:
                raise HTTPException(status_code=404, detail="NDVI file not found")
            
            ndvi_array, _ = load_ndvi_geotiff(str(ndvi_files[0]))
            
            # Load or create zones
            zone_file = UPLOAD_DIR / f"{session_id}_zones.npy"
            if zone_file.exists():
                zone_array = np.load(zone_file)
            else:
                zone_array = segment_zones(ndvi_array)
            
            # Detect from zone C (high stress)
            disease_name, confidence = detector.detect_from_ndvi_zone(ndvi_array, zone_array)
        
        return JSONResponse({
            "session_id": session_id,
            "disease_detected": disease_name,
            "confidence": confidence,
            "risk_level": "High" if confidence > 0.7 and disease_name != "Healthy" else "Low"
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error detecting disease: {str(e)}")

