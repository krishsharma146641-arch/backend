# 🔧 FIX: Backend Connection Error

## ❌ Error You're Seeing:
```
HTTPConnectionPool(host='localhost', port=8000): Max retries exceeded
Failed to establish a new connection: [WinError 10061] 
No connection could be made because the target machine actively refused it
```

## ✅ Solution: Start the Backend Server

The backend API server is not running. You need to start it.

### Quick Fix (Easiest):

1. **Double-click:** `start_backend.bat`
2. **Keep that window open** (don't close it)
3. **Go back to your browser** and try uploading the NDVI file again

### Alternative: Manual Start

1. Open a **new Command Prompt** or **PowerShell**
2. Navigate to project folder:
   ```bash
   cd C:\Users\Sanja\Documents\Project
   ```
3. Activate virtual environment:
   ```bash
   venv\Scripts\activate
   ```
4. Start backend:
   ```bash
   cd backend
   python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
   ```
5. **Keep this window open**
6. Go back to browser and try again

## ✅ Verify Backend is Running

After starting, check:
- Open: http://localhost:8000/docs
- You should see the API documentation page
- If you see it, backend is running correctly!

## 📋 Complete Setup (Both Servers)

You need **TWO** servers running:

### Terminal 1 - Backend (FastAPI):
```bash
cd C:\Users\Sanja\Documents\Project
venv\Scripts\activate
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### Terminal 2 - Frontend (Streamlit):
```bash
cd C:\Users\Sanja\Documents\Project
venv\Scripts\activate
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0
```

Or use the batch files:
- `start_backend.bat` - Starts backend
- `START_HERE.bat` - Starts both servers

## 🎯 Step-by-Step Fix:

1. ✅ **Start Backend:**
   - Double-click `start_backend.bat`
   - Wait for "Application startup complete" message
   - **Keep window open**

2. ✅ **Verify Backend:**
   - Open: http://localhost:8000/docs
   - Should show API documentation

3. ✅ **Go to Frontend:**
   - Open: http://localhost:8501
   - Click "Upload NDVI Map"
   - Upload: `data/sample_ndvi.tif`
   - Click "Process NDVI"
   - **Should work now!**

## ⚠️ Important Notes:

- **Backend must be running** for frontend to work
- **Keep backend window open** while using the app
- Backend runs on: http://localhost:8000
- Frontend runs on: http://localhost:8501
- They communicate with each other

## 🐛 Still Not Working?

1. Check if port 8000 is already in use:
   ```bash
   netstat -ano | findstr ":8000"
   ```

2. If port is busy, kill the process or use a different port

3. Check backend window for error messages

4. Make sure virtual environment is activated

5. Verify all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

## ✅ Expected Result:

After starting backend:
- Backend window shows: "Uvicorn running on http://127.0.0.1:8000"
- http://localhost:8000/docs shows API documentation
- Frontend can successfully upload and process NDVI files

---

**The backend server must be running for the frontend to work!**

