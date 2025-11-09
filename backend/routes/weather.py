from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
import os
import requests
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

@router.get("/spray-timing")
async def get_spray_timing(lat: float = 40.7128, lon: float = -74.0060):
    """Get rain-safe spray timing recommendation using OpenWeather API"""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    
    if not api_key or api_key == "your_openweather_api_key_here":
        # Return mock data if API key not configured
        return JSONResponse({
            "location": {"lat": lat, "lon": lon},
            "current_weather": "Clear",
            "rain_probability_4h": 15.0,
            "recommendation": "Safe to spray",
            "spray_window": "Next 4 hours",
            "warning": "OpenWeather API key not configured. Using mock data.",
            "mock": True
        })
    
    try:
        # Get current weather and forecast
        current_url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        
        current_response = requests.get(current_url, timeout=10)
        forecast_response = requests.get(forecast_url, timeout=10)
        
        if current_response.status_code != 200 or forecast_response.status_code != 200:
            raise HTTPException(status_code=500, detail="Weather API error")
        
        current_data = current_response.json()
        forecast_data = forecast_response.json()
        
        # Check next 4 hours (next 1-2 forecast entries, each is 3 hours)
        rain_probability = 0
        has_rain = False
        
        for entry in forecast_data.get("list", [])[:2]:  # Next 6 hours
            if "rain" in entry:
                has_rain = True
                rain_probability = max(rain_probability, entry.get("rain", {}).get("3h", 0))
        
        # Determine recommendation
        if rain_probability > 40 or has_rain:
            recommendation = "Do NOT spray now - Rain expected"
            spray_window = "Wait for clear weather"
            safe_to_spray = False
        else:
            recommendation = "Safe to spray"
            spray_window = "Next 4-6 hours"
            safe_to_spray = True
        
        return JSONResponse({
            "location": {"lat": lat, "lon": lon},
            "current_weather": current_data.get("weather", [{}])[0].get("main", "Unknown"),
            "temperature": current_data.get("main", {}).get("temp", 0),
            "rain_probability_4h": round(rain_probability, 1),
            "recommendation": recommendation,
            "spray_window": spray_window,
            "safe_to_spray": safe_to_spray,
            "mock": False
        })
    
    except Exception as e:
        # Fallback to mock data on error
        return JSONResponse({
            "location": {"lat": lat, "lon": lon},
            "current_weather": "Unknown",
            "rain_probability_4h": 0,
            "recommendation": "Check weather manually",
            "spray_window": "Unknown",
            "error": str(e),
            "mock": True
        })

