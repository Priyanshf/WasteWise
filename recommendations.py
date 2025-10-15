"""
Recommendations Module
---------------------
Functions for generating personalized recommendations based on user responses and footprint.
"""

from constants import THRESHOLD_VALUES

def generate_recommendations(user_responses, footprint_result):
    """
    Generate personalized recommendations based on user responses and footprint.
    
    Args:
        user_responses (dict): User's responses to all questions
        footprint_result (dict): Calculated carbon footprint
        
    Returns:
        list: List of recommendation strings
    """
    recommendations = []
    
    # Get category-specific recommendations
    transport_recs = get_transportation_recommendations(user_responses, footprint_result["categories"]["Transportation"])
    energy_recs = get_energy_recommendations(user_responses, footprint_result["categories"]["Home Energy"])
    diet_recs = get_diet_recommendations(user_responses, footprint_result["categories"]["Diet"])
    shopping_recs = get_shopping_recommendations(user_responses, footprint_result["categories"]["Shopping"])
    waste_recs = get_waste_recommendations(user_responses, footprint_result["categories"]["Waste"])
    
    # Add category headings and recommendations
    if transport_recs:
        recommendations.append("Transportation:")
        recommendations.extend(transport_recs)
    
    if energy_recs:
        recommendations.append("Home Energy:")
        recommendations.extend(energy_recs)
    
    if diet_recs:
        recommendations.append("Diet:")
        recommendations.extend(diet_recs)
    
    if shopping_recs:
        recommendations.append("Shopping:")
        recommendations.extend(shopping_recs)
    
    if waste_recs:
        recommendations.append("Waste:")
        recommendations.extend(waste_recs)
    
    # Add general recommendations if needed
    if len(recommendations) < 3:
        recommendations.append("General:")
        recommendations.append("Track your carbon footprint regularly to monitor your progress.")
        recommendations.append("Consider offsetting unavoidable emissions through reputable carbon offset programs.")
    
    return recommendations

def get_transportation_recommendations(user_responses, transport_footprint):
    """Generate transportation-specific recommendations."""
    recommendations = []
    threshold = THRESHOLD_VALUES["transportation"]
    
    # Only provide recommendations if this category is above threshold
    if transport_footprint <= threshold:
        return []
    
    # Car usage recommendations
    if "Transportation_car_ownership" in user_responses and user_responses["Transportation_car_ownership"] == "yes":
        car_distance = float(user_responses.get("Transportation_car_distance", 0))
        
        if car_distance > 100:
            reduction = round(car_distance * 0.2)  # Suggest 20% reduction
            recommendations.append(f"Consider reducing your weekly driving by approximately {reduction} km through carpooling, combining trips, or using alternative transportation.")
        
        car_type = user_responses.get("Transportation_car_type", "")
        if "Large" in car_type:
            recommendations.append("When possible, consider switching to a more fuel-efficient vehicle or an electric/hybrid model for significant carbon reduction.")
    
    # Public transportation recommendations
    public_transport_trips = float(user_responses.get("Transportation_public_transport", 0))
    if public_transport_trips < 3:
        recommendations.append("Increase your use of public transportation to reduce carbon emissions from private vehicle use.")
    
    # Flight recommendations
    flights_yearly = float(user_responses.get("Transportation_flights_yearly", 0))
    if flights_yearly > 2:
        recommendations.append("Consider reducing air travel or offsetting your flight emissions. Choose direct flights when possible as takeoffs and landings use more fuel.")
    
    # Cycling recommendations
    cycle_usage = user_responses.get("Transportation_cycle_usage", "no")
    if cycle_usage == "no":
        recommendations.append("Consider cycling for short trips under 5 km to reduce emissions and improve health.")
    else:
        cycle_distance = float(user_responses.get("Transportation_cycle_distance", 0))
        if cycle_distance < 5:
            recommendations.append(f"Consider extending your cycling range beyond {cycle_distance} km for suitable trips to further reduce your carbon footprint.")
    
    return recommendations

def get_energy_recommendations(user_responses, energy_footprint):
    """Generate home energy-specific recommendations."""
    recommendations = []
    threshold = THRESHOLD_VALUES["home_energy"]
    
    # Only provide recommendations if this category is above threshold
    if energy_footprint <= threshold:
        return []
    
    # Energy source recommendations
    energy_source = user_responses.get("Home Energy_energy_source", "")
    if "Natural gas" in energy_source or "Oil" in energy_source or "Propane" in energy_source:
        recommendations.append("Consider transitioning to cleaner energy sources for your home heating needs.")
    
    # Renewable energy recommendations
    renewable_energy = user_responses.get("Home Energy_renewable_energy", "no")
    if renewable_energy == "no":
        recommendations.append("Look into renewable energy options such as installing solar panels or switching to a green energy provider.")
    
    # Electricity usage recommendations
    electricity_bill = float(user_responses.get("Home Energy_electricity_bill", 100))
    if electricity_bill > 100:
        recommendations.append("Reduce electricity consumption by using energy-efficient appliances, LED lighting, and being mindful of phantom power usage from devices on standby.")
    
    # General energy efficiency recommendations
    recommendations.append("Improve home insulation and seal any drafts to reduce heating and cooling needs.")
    recommendations.append("Install a programmable thermostat to optimize temperature settings when you're away or sleeping.")
    
    return recommendations

def get_diet_recommendations(user_responses, diet_footprint):
    """Generate diet-specific recommendations."""
    recommendations = []
    threshold = THRESHOLD_VALUES["diet"]
    
    # Only provide recommendations if this category is above threshold
    if diet_footprint <= threshold:
        return []
    
    # Meat consumption recommendations
    meat_consumption = user_responses.get("Diet_meat_consumption", "")
    if "daily" in meat_consumption.lower():
        recommendations.append("Consider implementing meat-free days or reducing portion sizes to lower your dietary carbon footprint.")
    elif "few times" in meat_consumption.lower():
        recommendations.append("Try reducing meat consumption further by exploring plant-based protein alternatives.")
    elif "occasionally" not in meat_consumption.lower() and "vegetarian" not in meat_consumption.lower() and "vegan" not in meat_consumption.lower():
        recommendations.append("Consider reducing meat consumption, particularly red meat, which has the highest carbon footprint.")
    
    # Dairy consumption recommendations
    dairy_consumption = user_responses.get("Diet_dairy_consumption", "")
    if "Daily" in dairy_consumption:
        recommendations.append("Try reducing dairy consumption by exploring plant-based milk, cheese, and yogurt alternatives.")
    
    # Local food recommendations
    local_food = user_responses.get("Diet_local_food", "no")
    if local_food == "no":
        recommendations.append("Buy locally produced, seasonal food to reduce transportation emissions and support local agriculture.")
    
    # Food waste recommendations
    food_waste = user_responses.get("Diet_food_waste", "")
    if "Large" in food_waste or "Moderate" in food_waste:
        recommendations.append("Reduce food waste by planning meals, properly storing food, using leftovers creatively, and composting unavoidable waste.")
    
    return recommendations

def get_shopping_recommendations(user_responses, shopping_footprint):
    """Generate shopping-specific recommendations."""
    recommendations = []
    threshold = THRESHOLD_VALUES["shopping"]
    
    # Only provide recommendations if this category is above threshold
    if shopping_footprint <= threshold:
        return []
    
    # Clothing recommendations
    clothing_purchases = float(user_responses.get("Shopping_clothing_purchases", 2))
    if clothing_purchases > 2:
        recommendations.append("Reduce new clothing purchases by embracing a more minimalist wardrobe and focusing on quality, durable items.")
    
    # Secondhand shopping recommendations
    secondhand_shopping = user_responses.get("Shopping_secondhand_shopping", "no")
    if secondhand_shopping == "no":
        recommendations.append("Explore secondhand shopping options for clothing, furniture, and electronics to reduce manufacturing emissions.")
    
    # Electronics recommendations
    electronics_purchases = float(user_responses.get("Shopping_electronics_purchases", 1))
    if electronics_purchases > 1:
        recommendations.append("Extend the life of your electronic devices through proper maintenance and repairs rather than frequent replacements.")
    
    # Product lifespan recommendations
    product_lifespan = user_responses.get("Shopping_product_lifespan", "no")
    if product_lifespan == "no":
        recommendations.append("Maximize product lifespans by repairing items, choosing durable products, and repurposing before recycling or disposing.")
    
    # General shopping recommendations
    recommendations.append("When shopping, consider the entire lifecycle and environmental impact of products, including production, shipping, usage, and disposal.")
    
    return recommendations

def get_waste_recommendations(user_responses, waste_footprint):
    """Generate waste-specific recommendations."""
    recommendations = []
    threshold = THRESHOLD_VALUES["waste"]
    
    # Only provide recommendations if this category is above threshold
    if waste_footprint <= threshold:
        return []
    
    # Recycling recommendations
    recycling = user_responses.get("Waste_recycling", "no")
    if recycling == "no":
        recommendations.append("Start recycling paper, plastic, glass, and metal to divert waste from landfills and reduce emissions from new production.")
    
    # Composting recommendations
    compost = user_responses.get("Waste_compost", "no")
    if compost == "no":
        recommendations.append("Begin composting food scraps and yard waste to reduce methane emissions from landfills and create nutrient-rich soil.")
    
    # Plastic usage recommendations
    plastic_usage = user_responses.get("Waste_plastic_usage", "")
    if "Very high" in plastic_usage or "High" in plastic_usage or "Moderate" in plastic_usage:
        recommendations.append("Reduce single-use plastic by using reusable bags, bottles, containers, and avoiding unnecessarily packaged products.")
    
    # Waste production recommendations
    waste_bags = float(user_responses.get("Waste_waste_production", 2))
    if waste_bags > 2:
        reduction = round(waste_bags * 0.3)  # Suggest 30% reduction
        recommendations.append(f"Aim to reduce your weekly waste by approximately {reduction} bags through mindful purchasing, reusing, recycling, and composting.")
    
    return recommendations
