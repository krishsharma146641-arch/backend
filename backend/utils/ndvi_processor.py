import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from io import BytesIO
import base64

# Try to import rasterio, fallback to PIL if not available
try:
    import rasterio
    HAS_RASTERIO = True
except ImportError:
    HAS_RASTERIO = False
    print("Warning: rasterio not available, using fallback NDVI processor")

def load_ndvi_geotiff(file_path):
    """Load NDVI GeoTIFF file and return array and metadata"""
    if HAS_RASTERIO:
        try:
            with rasterio.open(file_path) as src:
                ndvi_array = src.read(1)
                metadata = {
                    'crs': src.crs,
                    'transform': src.transform,
                    'width': src.width,
                    'height': src.height,
                    'bounds': src.bounds
                }
            return ndvi_array, metadata
        except Exception as e:
            print(f"Warning: rasterio failed, using fallback: {e}")
    
    # Fallback: use PIL
    try:
        img = Image.open(file_path)
        ndvi_array = np.array(img, dtype=np.float32)
        
        if len(ndvi_array.shape) == 3:
            ndvi_array = ndvi_array.mean(axis=2)
        
        if ndvi_array.max() > 1.0:
            ndvi_array = (ndvi_array / 255.0) * 2.0 - 1.0
        
        ndvi_array = np.clip(ndvi_array, -1, 1)
        
        metadata = {
            'crs': 'EPSG:4326',
            'transform': None,
            'width': ndvi_array.shape[1],
            'height': ndvi_array.shape[0],
            'bounds': (0, 0, ndvi_array.shape[1], ndvi_array.shape[0])
        }
        
        return ndvi_array, metadata
    except Exception as e:
        # Ultimate fallback: generate sample data
        print(f"Warning: Could not load {file_path}, generating sample: {e}")
        return _generate_sample_ndvi(), {
            'crs': 'EPSG:4326',
            'transform': None,
            'width': 500,
            'height': 500,
            'bounds': (0, 0, 500, 500)
        }

def _generate_sample_ndvi(width=500, height=500):
    """Generate sample NDVI array"""
    ndvi = np.random.rand(height, width) * 0.4 + 0.3
    y, x = np.ogrid[:height, :width]
    center_x, center_y = width // 2, height // 2
    dist_from_center = np.sqrt((x - center_x)**2 + (y - center_y)**2)
    
    zone_a_mask = dist_from_center < width * 0.2
    ndvi[zone_a_mask] = np.random.rand(np.sum(zone_a_mask)) * 0.2 + 0.6
    
    zone_b_mask = (dist_from_center >= width * 0.2) & (dist_from_center < width * 0.4)
    ndvi[zone_b_mask] = np.random.rand(np.sum(zone_b_mask)) * 0.2 + 0.4
    
    zone_c_mask = dist_from_center >= width * 0.4
    ndvi[zone_c_mask] = np.random.rand(np.sum(zone_c_mask)) * 0.2 + 0.2
    
    noise = np.random.normal(0, 0.05, (height, width))
    ndvi = np.clip(ndvi + noise, -1, 1)
    return ndvi

def create_ndvi_heatmap(ndvi_array, output_path=None):
    """Create color-coded NDVI heatmap visualization"""
    # Normalize NDVI values (-1 to 1) to 0-255
    ndvi_normalized = ((ndvi_array + 1) / 2 * 255).astype(np.uint8)
    
    # Create colormap: red (low) -> yellow -> green (high)
    cmap = plt.cm.RdYlGn
    norm = mcolors.Normalize(vmin=-1, vmax=1)
    
    fig, ax = plt.subplots(figsize=(12, 10))
    im = ax.imshow(ndvi_array, cmap=cmap, norm=norm, interpolation='bilinear')
    ax.set_title('NDVI Field Health Map', fontsize=16, fontweight='bold')
    ax.axis('off')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label('NDVI Value', rotation=270, labelpad=20)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        return output_path
    else:
        # Return as base64 encoded image
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
        return img_base64

def calculate_ndvi_statistics(ndvi_array):
    """Calculate NDVI statistics"""
    valid_ndvi = ndvi_array[~np.isnan(ndvi_array)]
    
    stats = {
        'mean': float(np.mean(valid_ndvi)),
        'min': float(np.min(valid_ndvi)),
        'max': float(np.max(valid_ndvi)),
        'std': float(np.std(valid_ndvi)),
        'median': float(np.median(valid_ndvi))
    }
    
    return stats

