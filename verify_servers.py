"""
Verify that backend and frontend servers are running
"""
import requests
import time
import sys

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("[OK] Backend server is running on http://localhost:8000")
            return True
    except:
        pass
    print("[ERROR] Backend server is not responding on http://localhost:8000")
    return False

def check_frontend():
    """Check if frontend is running"""
    try:
        response = requests.get("http://localhost:8501", timeout=2)
        if response.status_code == 200:
            print("[OK] Frontend server is running on http://localhost:8501")
            return True
    except:
        pass
    print("[ERROR] Frontend server is not responding on http://localhost:8501")
    return False

if __name__ == "__main__":
    print("Checking server status...")
    print("=" * 50)
    
    # Wait a bit for servers to start
    time.sleep(2)
    
    backend_ok = check_backend()
    frontend_ok = check_frontend()
    
    print("=" * 50)
    if backend_ok and frontend_ok:
        print("\n[SUCCESS] Both servers are running!")
        print("\nAccess the application at:")
        print("  Frontend: http://localhost:8501")
        print("  Backend API: http://localhost:8000")
        print("  API Docs: http://localhost:8000/docs")
        sys.exit(0)
    else:
        print("\n[WARNING] Some servers may not be running yet.")
        print("Please check the server processes manually.")
        sys.exit(1)

