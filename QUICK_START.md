# AgriDetect - Quick Start Guide

## 🚀 How to Access the Application

### Option 1: Use the Startup Script (Recommended)
1. Double-click `start_servers.bat`
2. Wait for both servers to start (you'll see two new command windows)
3. The browser will open automatically to http://localhost:8501

### Option 2: Manual Access
1. Make sure servers are running (check the command windows)
2. Open your browser
3. Navigate to: **http://localhost:8501**

## ⚠️ Important Notes

- **DO NOT use `0.0.0.0:8501`** - This won't work in browsers
- **USE `localhost:8501`** or `127.0.0.1:8501` instead

## 🔧 If Servers Are Not Running

1. **Start Backend:**
   ```bash
   .\venv\Scripts\activate
   cd backend
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Start Frontend (in a new terminal):**
   ```bash
   .\venv\Scripts\activate
   streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0
   ```

3. **Then open:** http://localhost:8501

## 📋 Server URLs

- **Frontend UI:** http://localhost:8501
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## ✅ Testing the Application

1. Upload the sample NDVI file: `data/sample_ndvi.tif`
2. Follow through all 7 screens
3. View all analysis results

## 🐛 Troubleshooting

**If you see "This site can't be reached":**
- Make sure servers are actually running (check task manager or command windows)
- Use `localhost` instead of `0.0.0.0`
- Check that ports 8000 and 8501 are not blocked by firewall

**If backend is not responding:**
- Check the backend command window for errors
- Make sure virtual environment is activated
- Verify all dependencies are installed

