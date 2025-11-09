"""
Profitability analysis based on FarmVibes-AI yield benefit calculator
"""

def calculate_profitability(zone_b_area_ha, zone_c_area_ha, crop_type="wheat", 
                           intervention_applied=True):
    """
    Calculate profitability gains from precision agriculture intervention
    Returns: yield gain, revenue improvement, ROI
    """
    # Crop-specific baseline yields (tons per hectare)
    BASELINE_YIELDS = {
        "wheat": 3.5,
        "corn": 6.0,
        "rice": 4.5,
        "soybean": 2.5,
        "cotton": 1.2,
        "default": 3.0
    }
    
    # Crop prices (USD per ton)
    CROP_PRICES = {
        "wheat": 250,
        "corn": 200,
        "rice": 400,
        "soybean": 450,
        "cotton": 1500,
        "default": 300
    }
    
    # Yield improvement percentages with intervention
    YIELD_IMPROVEMENT = {
        "zone_b": 0.15,  # 15% improvement in mild stress zones
        "zone_c": 0.30,  # 30% improvement in high stress zones
    }
    
    baseline_yield = BASELINE_YIELDS.get(crop_type.lower(), BASELINE_YIELDS["default"])
    crop_price = CROP_PRICES.get(crop_type.lower(), CROP_PRICES["default"])
    
    # Calculate yield gains
    zone_b_baseline_yield = zone_b_area_ha * baseline_yield
    zone_c_baseline_yield = zone_c_area_ha * baseline_yield
    
    if intervention_applied:
        zone_b_improved_yield = zone_b_baseline_yield * (1 + YIELD_IMPROVEMENT["zone_b"])
        zone_c_improved_yield = zone_c_baseline_yield * (1 + YIELD_IMPROVEMENT["zone_c"])
        
        zone_b_yield_gain = zone_b_improved_yield - zone_b_baseline_yield
        zone_c_yield_gain = zone_c_improved_yield - zone_c_baseline_yield
    else:
        zone_b_yield_gain = 0
        zone_c_yield_gain = 0
    
    total_yield_gain = zone_b_yield_gain + zone_c_yield_gain
    
    # Revenue improvement
    revenue_improvement = total_yield_gain * crop_price
    
    # Intervention cost (spray cost from spray planner)
    # This will be passed from spray recommendation
    intervention_cost = 0  # Will be updated by caller
    
    # Net profit
    net_profit = revenue_improvement - intervention_cost
    
    # ROI
    roi_percentage = (net_profit / intervention_cost * 100) if intervention_cost > 0 else 0
    
    return {
        "yield_gain_tons": round(total_yield_gain, 2),
        "zone_b_yield_gain_tons": round(zone_b_yield_gain, 2),
        "zone_c_yield_gain_tons": round(zone_c_yield_gain, 2),
        "revenue_improvement_usd": round(revenue_improvement, 2),
        "intervention_cost_usd": round(intervention_cost, 2),
        "net_profit_usd": round(net_profit, 2),
        "roi_percentage": round(roi_percentage, 2),
        "crop_type": crop_type,
        "baseline_yield_per_ha": baseline_yield,
        "crop_price_per_ton": crop_price
    }

def estimate_seasonal_profit(total_field_area_ha, crop_type="wheat"):
    """
    Estimate seasonal profit for entire field
    """
    baseline_yield = 3.5 if crop_type.lower() == "wheat" else 3.0
    crop_price = 250 if crop_type.lower() == "wheat" else 300
    
    baseline_revenue = total_field_area_ha * baseline_yield * crop_price
    
    # With precision agriculture (assume 10% overall improvement)
    improved_revenue = baseline_revenue * 1.10
    
    profit_gain = improved_revenue - baseline_revenue
    
    return {
        "baseline_revenue_usd": round(baseline_revenue, 2),
        "improved_revenue_usd": round(improved_revenue, 2),
        "profit_gain_usd": round(profit_gain, 2)
    }

