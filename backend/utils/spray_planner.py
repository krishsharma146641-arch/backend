"""
Pesticide spray planning based on Smart-Farmer-Spraying-System logic
"""

def calculate_spray_recommendation(zone_b_area_m2, zone_c_area_m2, crop_type="wheat"):
    """
    Calculate pesticide spray recommendation for zones B and C
    Returns: dose (ml), water volume (L), cost, cost saved
    """
    # Crop-specific spray rates (ml per hectare)
    SPRAY_RATES = {
        "wheat": {"dose_per_ha_ml": 500, "water_per_ha_l": 200},
        "corn": {"dose_per_ha_ml": 600, "water_per_ha_l": 250},
        "rice": {"dose_per_ha_ml": 400, "water_per_ha_l": 300},
        "soybean": {"dose_per_ha_ml": 450, "water_per_ha_l": 200},
        "cotton": {"dose_per_ha_ml": 700, "water_per_ha_l": 300},
        "default": {"dose_per_ha_ml": 500, "water_per_ha_l": 200}
    }
    
    rates = SPRAY_RATES.get(crop_type.lower(), SPRAY_RATES["default"])
    
    # Convert area from m² to hectares
    zone_b_area_ha = zone_b_area_m2 / 10000
    zone_c_area_ha = zone_c_area_m2 / 10000
    total_target_area_ha = zone_b_area_ha + zone_c_area_ha
    
    # Calculate required amounts
    dose_ml = total_target_area_ha * rates["dose_per_ha_ml"]
    water_l = total_target_area_ha * rates["water_per_ha_l"]
    
    # Cost calculation (assuming pesticide cost: $50/L, water cost: $0.01/L)
    pesticide_cost_per_ml = 0.05  # $50 per liter = $0.05 per ml
    water_cost_per_l = 0.01
    
    target_cost = (dose_ml * pesticide_cost_per_ml) + (water_l * water_cost_per_l)
    
    # Calculate blanket spray cost (assuming total field area)
    # For demo, assume total field is sum of all zones
    total_field_area_ha = total_target_area_ha * 1.5  # Estimate
    blanket_dose_ml = total_field_area_ha * rates["dose_per_ha_ml"]
    blanket_water_l = total_field_area_ha * rates["water_per_ha_l"]
    blanket_cost = (blanket_dose_ml * pesticide_cost_per_ml) + (blanket_water_l * water_cost_per_l)
    
    # Cost saved
    cost_saved = blanket_cost - target_cost
    
    # Savings percentage
    savings_percentage = (cost_saved / blanket_cost * 100) if blanket_cost > 0 else 0
    
    return {
        "dose_ml": round(dose_ml, 2),
        "water_volume_l": round(water_l, 2),
        "target_area_ha": round(total_target_area_ha, 2),
        "zone_b_area_ha": round(zone_b_area_ha, 2),
        "zone_c_area_ha": round(zone_c_area_ha, 2),
        "estimated_cost_usd": round(target_cost, 2),
        "blanket_spray_cost_usd": round(blanket_cost, 2),
        "cost_saved_usd": round(cost_saved, 2),
        "savings_percentage": round(savings_percentage, 2),
        "crop_type": crop_type
    }

def get_spray_strategy(zone_b_percentage, zone_c_percentage, disease_detected):
    """
    Generate spray strategy recommendations
    """
    strategy = []
    
    if zone_c_percentage > 20:
        strategy.append("High priority: Zone C requires immediate treatment")
    
    if disease_detected and disease_detected != "Healthy":
        strategy.append(f"Targeted treatment needed for {disease_detected}")
    
    if zone_b_percentage > 30:
        strategy.append("Moderate treatment recommended for Zone B")
    
    if zone_c_percentage < 5:
        strategy.append("Minimal intervention needed - field is mostly healthy")
    
    return strategy

