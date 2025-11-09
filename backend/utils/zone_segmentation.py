import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

# Try to import rasterio/shapely, use fallback if not available
try:
    import rasterio
    from rasterio.features import shapes
    from shapely.geometry import shape, mapping
    import json
    HAS_GEOSPATIAL = True
except ImportError:
    HAS_GEOSPATIAL = False
    print("Warning: rasterio/shapely not available, using simplified zone processing")

def segment_zones(ndvi_array, healthy_threshold=0.6, mild_threshold=0.4):
    """
    Segment field into zones based on NDVI values
    Zone A: Healthy (NDVI >= healthy_threshold)
    Zone B: Mild stress (mild_threshold <= NDVI < healthy_threshold)
    Zone C: High stress (NDVI < mild_threshold)
    """
    zone_array = np.zeros_like(ndvi_array, dtype=np.uint8)
    
    # Zone A: Healthy
    zone_array[ndvi_array >= healthy_threshold] = 1
    
    # Zone B: Mild stress
    zone_array[(ndvi_array >= mild_threshold) & (ndvi_array < healthy_threshold)] = 2
    
    # Zone C: High stress
    zone_array[ndvi_array < mild_threshold] = 3
    
    # Handle NaN values
    zone_array[np.isnan(ndvi_array)] = 0
    
    return zone_array

def calculate_zone_percentages(zone_array):
    """Calculate percentage of each zone"""
    total_pixels = np.sum(zone_array > 0)
    
    if total_pixels == 0:
        return {'zone_a': 0, 'zone_b': 0, 'zone_c': 0}
    
    zone_a_pixels = np.sum(zone_array == 1)
    zone_b_pixels = np.sum(zone_array == 2)
    zone_c_pixels = np.sum(zone_array == 3)
    
    return {
        'zone_a': float(zone_a_pixels / total_pixels * 100),
        'zone_b': float(zone_b_pixels / total_pixels * 100),
        'zone_c': float(zone_c_pixels / total_pixels * 100)
    }

def create_zone_visualization(zone_array, output_path=None):
    """Create visualization of segmented zones"""
    # Color map: Green (A), Yellow (B), Red (C)
    colors = ['black', 'green', 'yellow', 'red']
    cmap = mcolors.ListedColormap(colors)
    
    fig, ax = plt.subplots(figsize=(12, 10))
    im = ax.imshow(zone_array, cmap=cmap, vmin=0, vmax=3, interpolation='nearest')
    ax.set_title('Zone-Wise Stress Segmentation', fontsize=16, fontweight='bold')
    ax.axis('off')
    
    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='green', label='Zone A: Healthy'),
        Patch(facecolor='yellow', label='Zone B: Mild Stress'),
        Patch(facecolor='red', label='Zone C: High Stress')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        return output_path
    else:
        from io import BytesIO
        import base64
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
        return img_base64

def generate_zone_geojson(zone_array, transform, zone_type):
    """Generate GeoJSON boundaries for a specific zone"""
    # Create binary mask for the zone
    mask = (zone_array == zone_type).astype(np.uint8)
    
    # Convert to GeoJSON shapes
    results = (
        {'properties': {'zone': zone_type}, 'geometry': s}
        for i, (s, v) in enumerate(
            shapes(mask, transform=transform)
        ) if v == 1
    )
    
    geojson = {
        'type': 'FeatureCollection',
        'features': [{'type': 'Feature', **r} for r in results]
    }
    
    return geojson

def calculate_zone_area(zone_array, transform, zone_type):
    """Calculate area in square meters for a zone"""
    if transform is not None and hasattr(transform, '__len__') and len(transform) >= 6:
        pixel_area = abs(transform[0] * transform[4])  # pixel width * pixel height
    else:
        # Fallback: assume 1m per pixel (common for drone imagery)
        pixel_area = 1.0
    
    zone_pixels = np.sum(zone_array == zone_type)
    area_m2 = zone_pixels * pixel_area
    return area_m2

