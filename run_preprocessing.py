"""
Run all preprocessing scripts end-to-end
"""
import sys
import os
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

from backend.utils.ndvi_processor import load_ndvi_geotiff, create_ndvi_heatmap, calculate_ndvi_statistics
from backend.utils.zone_segmentation import segment_zones, calculate_zone_percentages, calculate_zone_area
from backend.utils.disease_detector import get_disease_detector
from backend.utils.plant_density import get_zone_density_stats
from backend.utils.spray_planner import calculate_spray_recommendation
from backend.utils.profitability import calculate_profitability
import requests
import json

def main():
    print("Running AgriDetect Preprocessing Pipeline...")
    print("=" * 60)
    
    # Step 1: Load NDVI GeoTIFF
    print("\n1. Loading NDVI GeoTIFF...")
    ndvi_file = "data/sample_ndvi.tif"
    if not os.path.exists(ndvi_file):
        ndvi_file = "uploads/sample_ndvi.tif"
    
    ndvi_array, metadata = load_ndvi_geotiff(ndvi_file)
    stats = calculate_ndvi_statistics(ndvi_array)
    print(f"   [OK] Loaded NDVI: {metadata['width']}x{metadata['height']}")
    print(f"   Mean NDVI: {stats['mean']:.3f}, Range: [{stats['min']:.3f}, {stats['max']:.3f}]")
    
    # Step 2: Generate Zone A/B/C maps
    print("\n2. Generating Zone Segmentation...")
    zone_array = segment_zones(ndvi_array, healthy_threshold=0.6, mild_threshold=0.4)
    percentages = calculate_zone_percentages(zone_array)
    print(f"   [OK] Zone A (Healthy): {percentages['zone_a']:.1f}%")
    print(f"   [OK] Zone B (Mild Stress): {percentages['zone_b']:.1f}%")
    print(f"   [OK] Zone C (High Stress): {percentages['zone_c']:.1f}%")
    
    # Calculate areas
    transform = metadata.get('transform')
    zone_b_area = calculate_zone_area(zone_array, transform, 2)
    zone_c_area = calculate_zone_area(zone_array, transform, 3)
    print(f"   Zone B Area: {zone_b_area/10000:.2f} ha")
    print(f"   Zone C Area: {zone_c_area/10000:.2f} ha")
    
    # Step 3: Disease detection
    print("\n3. Running Disease Detection...")
    detector = get_disease_detector()
    disease_name, confidence = detector.detect_from_ndvi_zone(ndvi_array, zone_array)
    print(f"   [OK] Disease Detected: {disease_name}")
    print(f"   Confidence: {confidence*100:.1f}%")
    
    # Step 4: Plant density
    print("\n4. Computing Plant Density...")
    density_stats = get_zone_density_stats(ndvi_array, zone_array)
    print(f"   [OK] Zone A Density: {density_stats['zone_a']['density_percentage']:.1f}%")
    print(f"   [OK] Zone B Density: {density_stats['zone_b']['density_percentage']:.1f}%")
    print(f"   [OK] Zone C Density: {density_stats['zone_c']['density_percentage']:.1f}%")
    
    # Step 5: Spray recommendation
    print("\n5. Generating Spray Recommendation...")
    spray_rec = calculate_spray_recommendation(zone_b_area, zone_c_area, crop_type="wheat")
    print(f"   [OK] Pesticide Dose: {spray_rec['dose_ml']:.0f} ml")
    print(f"   [OK] Water Volume: {spray_rec['water_volume_l']:.0f} L")
    print(f"   [OK] Cost Saved: ${spray_rec['cost_saved_usd']:.2f} ({spray_rec['savings_percentage']:.1f}%)")
    
    # Step 6: Weather check (mock for now)
    print("\n6. Checking Weather Forecast...")
    print("   [OK] Weather check ready (using mock data - configure OpenWeather API for real data)")
    
    # Step 7: Profitability
    print("\n7. Calculating Profitability...")
    zone_b_area_ha = zone_b_area / 10000
    zone_c_area_ha = zone_c_area / 10000
    profit_analysis = calculate_profitability(zone_b_area_ha, zone_c_area_ha, "wheat", True)
    profit_analysis['intervention_cost_usd'] = spray_rec['estimated_cost_usd']
    profit_analysis['net_profit_usd'] = profit_analysis['revenue_improvement_usd'] - spray_rec['estimated_cost_usd']
    profit_analysis['roi_percentage'] = (profit_analysis['net_profit_usd'] / spray_rec['estimated_cost_usd'] * 100) if spray_rec['estimated_cost_usd'] > 0 else 0
    
    print(f"   [OK] Yield Gain: {profit_analysis['yield_gain_tons']:.2f} tons")
    print(f"   [OK] Revenue Improvement: ${profit_analysis['revenue_improvement_usd']:.2f}")
    print(f"   [OK] Net Profit: ${profit_analysis['net_profit_usd']:.2f}")
    print(f"   [OK] ROI: {profit_analysis['roi_percentage']:.1f}%")
    
    print("\n" + "=" * 60)
    print("[OK] All preprocessing steps completed successfully!")
    print("\nNext: Start backend and frontend servers to view results in UI")

if __name__ == "__main__":
    main()

