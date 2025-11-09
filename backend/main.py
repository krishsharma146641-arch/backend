from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from dotenv import load_dotenv
import os

from .routes import ndvi, zones, disease, density, spray, weather, profitability
from .database import init_db

load_dotenv()

app = FastAPI(title="AgriDetect API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
init_db()

# Include routers
app.include_router(ndvi.router, prefix="/api/ndvi", tags=["NDVI"])
app.include_router(zones.router, prefix="/api/zones", tags=["Zones"])
app.include_router(disease.router, prefix="/api/disease", tags=["Disease"])
app.include_router(density.router, prefix="/api/density", tags=["Density"])
app.include_router(spray.router, prefix="/api/spray", tags=["Spray"])
app.include_router(weather.router, prefix="/api/weather", tags=["Weather"])
app.include_router(profitability.router, prefix="/api/profitability", tags=["Profitability"])

@app.get("/")
async def root():
    return {"message": "AgriDetect API is running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

