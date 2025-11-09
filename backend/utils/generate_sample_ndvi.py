"""
Utility script to generate sample NDVI GeoTIFF for testing
"""
import numpy as np
from PIL import Image
from pathlib import Path

# Try to import rasterio, fallback to PIL
try:
    import rasterio
    from rasterio.transform import from_bounds
    HAS_RASTERIO = True
except ImportError:
    HAS_RASTERIO = False
    print("Warning: rasterio not available, using PIL to create sample NDVI image")

def generate_sample_ndvi(output_path="sample_ndvi.tif", width=500, height=500):
    """
    Generate a sample NDVI GeoTIFF file for testing
    Creates a realistic field pattern with zones
    """
    # Create NDVI array with realistic patterns
    ndvi = np.random.rand(height, width) * 0.4 + 0.3  # Base NDVI 0.3-0.7
    
    # Add zone patterns
    y, x = np.ogrid[:height, :width]
    center_x, center_y = width // 2, height // 2
    
    # Create circular zones
    dist_from_center = np.sqrt((x - center_x)**2 + (y - center_y)**2)
    
    # Zone A (healthy) - center area
    zone_a_mask = dist_from_center < width * 0.2
    ndvi[zone_a_mask] = np.random.rand(np.sum(zone_a_mask)) * 0.2 + 0.6  # 0.6-0.8
    
    # Zone B (mild stress) - middle ring
    zone_b_mask = (dist_from_center >= width * 0.2) & (dist_from_center < width * 0.4)
    ndvi[zone_b_mask] = np.random.rand(np.sum(zone_b_mask)) * 0.2 + 0.4  # 0.4-0.6
    
    # Zone C (high stress) - outer ring
    zone_c_mask = dist_from_center >= width * 0.4
    ndvi[zone_c_mask] = np.random.rand(np.sum(zone_c_mask)) * 0.2 + 0.2  # 0.2-0.4
    
    # Add some noise
    noise = np.random.normal(0, 0.05, (height, width))
    ndvi = np.clip(ndvi + noise, -1, 1)
    
    if HAS_RASTERIO:
        # Write as proper GeoTIFF
        west, south, east, north = -93.5, 41.5, -93.4, 41.6
        transform = from_bounds(west, south, east, north, width, height)
        
        with rasterio.open(
            output_path,
            'w',
            driver='GTiff',
            height=height,
            width=width,
            count=1,
            dtype=ndvi.dtype,
            crs='EPSG:4326',
            transform=transform,
            compress='lzw'
        ) as dst:
            dst.write(ndvi, 1)
    else:
        # Fallback: Save as TIFF image (NDVI values normalized to 0-255)
        ndvi_normalized = ((ndvi + 1) / 2 * 255).astype(np.uint8)
        img = Image.fromarray(ndvi_normalized, mode='L')
        img.save(output_path)
    
    print(f"Sample NDVI file created: {output_path}")
    print(f"Dimensions: {width}x{height}")
    print(f"NDVI range: {ndvi.min():.3f} to {ndvi.max():.3f}")
    print(f"Mean NDVI: {ndvi.mean():.3f}")
    
    return output_path

if __name__ == "__main__":
    output_dir = Path("uploads")
    output_dir.mkdir(exist_ok=True)
    generate_sample_ndvi(output_dir / "sample_ndvi.tif")

