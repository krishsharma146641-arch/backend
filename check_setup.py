"""
Quick setup verification script
"""
import sys
import importlib

def check_import(module_name, package_name=None):
    """Check if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name}")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name}: {e}")
        return False

def main():
    print("🔍 Checking AgriDetect setup...")
    print()
    
    required_modules = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("streamlit", "Streamlit"),
        ("rasterio", "Rasterio"),
        ("numpy", "NumPy"),
        ("cv2", "OpenCV"),
        ("torch", "PyTorch"),
        ("sklearn", "Scikit-learn"),
        ("skimage", "Scikit-image"),
        ("geopandas", "GeoPandas"),
        ("PIL", "Pillow"),
        ("requests", "Requests"),
        ("dotenv", "python-dotenv"),
        ("sqlalchemy", "SQLAlchemy"),
        ("matplotlib", "Matplotlib"),
        ("plotly", "Plotly"),
        ("pandas", "Pandas"),
    ]
    
    results = []
    for module, name in required_modules:
        results.append(check_import(module, name))
    
    print()
    if all(results):
        print("✅ All dependencies installed successfully!")
        print()
        print("Next steps:")
        print("1. Copy .env.example to .env and add your OpenWeather API key")
        print("2. Run: ./run.sh (Linux/Mac) or run.bat (Windows)")
        return 0
    else:
        print("❌ Some dependencies are missing.")
        print("Please run: pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())

