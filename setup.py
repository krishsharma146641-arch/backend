"""
Setup script for AgriDetect
"""
from setuptools import setup, find_packages

setup(
    name="agridetect",
    version="1.0.0",
    description="Large Scale Farm Health & Disease Early Warning System",
    packages=find_packages(),
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0",
        "python-multipart==0.0.6",
        "streamlit==1.28.1",
        "rasterio==1.3.9",
        "numpy==1.24.3",
        "opencv-python==4.8.1.78",
        "torch==2.1.0",
        "torchvision==0.16.0",
        "scikit-learn==1.3.2",
        "scikit-image==0.21.0",
        "geopandas==0.14.1",
        "shapely==2.0.2",
        "fiona==1.9.5",
        "Pillow==10.1.0",
        "requests==2.31.0",
        "python-dotenv==1.0.0",
        "pydantic==2.5.0",
        "sqlalchemy==2.0.23",
        "geojson==3.1.0",
        "matplotlib==3.8.2",
        "plotly==5.18.0",
        "pandas==2.1.3",
    ],
)

