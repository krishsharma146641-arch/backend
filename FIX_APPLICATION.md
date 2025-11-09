# 🔧 Fix: Application Access Issue

## Problem
You tried to access `0.0.0.0:8501` which doesn't work in browsers.

## ✅ Solution
**Use `localhost:8501` instead!**

## Quick Fix Steps:

1. **Open your browser**
2. **Type in the address bar:** `http://localhost:8501`
3. **Press Enter**

That's it! The application should load.

## Alternative: Use the Launcher

Double-click `open_app.bat` - it will open the correct URL automatically.

## Server Status

✅ **Frontend is running** on port 8501
- Access at: http://localhost:8501

❓ **Backend status:** Check if running on port 8000
- Should be at: http://localhost:8000

## If Backend is Not Running

Run this in a terminal:
```bash
.\venv\Scripts\activate
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Important Notes

- `0.0.0.0` is a **bind address** (tells server to listen on all interfaces)
- You **cannot** access `0.0.0.0` from a browser
- Always use `localhost` or `127.0.0.1` to access local servers
- The server binds to `0.0.0.0` so it accepts connections from anywhere
- But you connect TO it using `localhost`

## Current Status

✅ Frontend: http://localhost:8501 (WORKING)
✅ Sample data: `data/sample_ndvi.tif` (READY)
✅ All preprocessing: COMPLETE

Just open http://localhost:8501 in your browser!

