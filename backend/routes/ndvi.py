from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import os
import uuid
from pathlib import Path

from ..utils.ndvi_processor import load_ndvi_geotiff, create_ndvi_heatmap, calculate_ndvi_statistics

router = APIRouter()

# Get project root (parent of backend directory)
PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/upload")
async def upload_ndvi(file: UploadFile = File(...)):
    """Upload NDVI GeoTIFF file"""
    try:
        # Generate unique session ID
        session_id = str(uuid.uuid4())
        
        # Save uploaded file
        file_extension = Path(file.filename).suffix
        saved_filename = f"{session_id}_ndvi{file_extension}"
        file_path = UPLOAD_DIR / saved_filename
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Load and process NDVI
        ndvi_array, metadata = load_ndvi_geotiff(str(file_path))
        
        # Create heatmap
        heatmap_base64 = create_ndvi_heatmap(ndvi_array)
        
        # Calculate statistics
        stats = calculate_ndvi_statistics(ndvi_array)
        
        return JSONResponse({
            "session_id": session_id,
            "file_path": str(file_path),
            "heatmap": heatmap_base64,
            "statistics": stats,
            "metadata": {
                "width": metadata["width"],
                "height": metadata["height"],
                "bounds": list(metadata["bounds"])
            }
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing NDVI file: {str(e)}")

@router.get("/session/{session_id}")
async def get_ndvi_session(session_id: str):
    """Get NDVI data for a session"""
    # Find file for this session
    files = list(UPLOAD_DIR.glob(f"{session_id}_ndvi.*"))
    
    if not files:
        raise HTTPException(status_code=404, detail="Session not found")
    
    file_path = files[0]
    
    try:
        ndvi_array, metadata = load_ndvi_geotiff(str(file_path))
        heatmap_base64 = create_ndvi_heatmap(ndvi_array)
        stats = calculate_ndvi_statistics(ndvi_array)
        
        return JSONResponse({
            "session_id": session_id,
            "heatmap": heatmap_base64,
            "statistics": stats,
            "metadata": {
                "width": metadata["width"],
                "height": metadata["height"],
                "bounds": list(metadata["bounds"])
            }
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading session: {str(e)}")

