import numpy as np
import cv2
from scipy import ndimage
from skimage import filters, morphology, measure

def calculate_plant_density(ndvi_array, zone_mask, zone_type):
    """
    Calculate plant density for a specific zone using COUNT-UAV inspired approach
    Returns density percentage (0-100)
    """
    # Extract zone pixels
    zone_ndvi = ndvi_array[zone_mask == zone_type]
    
    if len(zone_ndvi) == 0:
        return 0.0
    
    # Convert to 8-bit image for processing
    zone_image = zone_mask.copy()
    zone_image[zone_mask != zone_type] = 0
    zone_image[zone_mask == zone_type] = 255
    
    # Apply threshold to identify plant pixels (high NDVI = plants)
    plant_threshold = 0.5
    plant_mask = (ndvi_array >= plant_threshold) & (zone_mask == zone_type)
    
    # Calculate plant coverage percentage
    zone_pixels = np.sum(zone_mask == zone_type)
    plant_pixels = np.sum(plant_mask)
    
    if zone_pixels == 0:
        return 0.0
    
    density_percentage = (plant_pixels / zone_pixels) * 100
    
    return float(density_percentage)

def detect_plant_centers(ndvi_array, zone_mask, zone_type):
    """
    Detect individual plant centers using blob detection
    Returns count of detected plants
    """
    # Extract zone
    zone_ndvi = ndvi_array.copy()
    zone_ndvi[zone_mask != zone_type] = 0
    
    # Normalize to 0-255
    zone_normalized = ((zone_ndvi + 1) / 2 * 255).astype(np.uint8)
    
    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(zone_normalized, (5, 5), 0)
    
    # Threshold to find plant regions
    _, thresh = cv2.threshold(blurred, 127, 255, cv2.THRESH_BINARY)
    
    # Find contours (plants)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Filter small contours (noise)
    min_area = 10
    valid_contours = [c for c in contours if cv2.contourArea(c) > min_area]
    
    return len(valid_contours)

def calculate_uniformity_index(ndvi_array, zone_mask, zone_type):
    """
    Calculate growth uniformity index (coefficient of variation)
    Lower CV = more uniform growth
    """
    zone_ndvi = ndvi_array[zone_mask == zone_type]
    
    if len(zone_ndvi) == 0:
        return 0.0
    
    mean_ndvi = np.mean(zone_ndvi)
    std_ndvi = np.std(zone_ndvi)
    
    if mean_ndvi == 0:
        return 0.0
    
    cv = (std_ndvi / mean_ndvi) * 100
    uniformity = max(0, 100 - cv)  # Convert to uniformity score
    
    return float(uniformity)

def get_zone_density_stats(ndvi_array, zone_mask):
    """Get density statistics for all zones"""
    stats = {}
    
    for zone_type in [1, 2, 3]:
        zone_name = {1: 'zone_a', 2: 'zone_b', 3: 'zone_c'}[zone_type]
        
        density = calculate_plant_density(ndvi_array, zone_mask, zone_type)
        plant_count = detect_plant_centers(ndvi_array, zone_mask, zone_type)
        uniformity = calculate_uniformity_index(ndvi_array, zone_mask, zone_type)
        
        stats[zone_name] = {
            'density_percentage': density,
            'plant_count': plant_count,
            'uniformity_index': uniformity
        }
    
    return stats

