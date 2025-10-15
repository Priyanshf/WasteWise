"""
Calculations Module
------------------
Functions for calculating carbon footprint based on user responses.
"""

from constants import EMISSION_FACTORS, THRESHOLD_VALUES

def calculate_carbon_footprint(user_responses):
    """
    Calculate the user's carbon footprint based on their responses.
    
    Args:
        user_responses (dict): User's responses to all questions
        
    Returns:
        dict: Total carbon footprint and breakdown by category
    """
    category_footprints = {
        "Transportation": calculate_transportation_footprint(user_responses),
        "Home Energy": calculate_home_energy_footprint(user_responses),
        "Diet": calculate_diet_footprint(user_responses),
        "Shopping": calculate_shopping_footprint(user_responses),
        "Waste": calculate_waste_footprint(user_responses)
    }
    
    # Calculate total footprint
    total_footprint = sum(category_footprints.values())
    
    return {
        "total": total_footprint,
        "categories": category_footprints
    }

def calculate_transportation_footprint(user_responses):
    """Calculate the transportation component of carbon footprint."""
    footprint = 0
    
    # Car usage
    if "Transportation_car_ownership" in user_responses and user_responses["Transportation_car_ownership"] == "yes":
        car_type = user_responses.get("Transportation_car_type", "Medium (sedan/hatchback)")
        car_distance = float(user_responses.get("Transportation_car_distance", 0))
        
        # Weekly distance to annual
        annual_distance = car_distance * 52
        
        # Apply emission factor based on car type
        if "Electric/Hybrid" in car_type:
            factor = EMISSION_FACTORS["car"]["electric"]
        elif "Small" in car_type:
            factor = EMISSION_FACTORS["car"]["small"]
        elif "Medium" in car_type:
            factor = EMISSION_FACTORS["car"]["medium"]
        elif "Large" in car_type:
            factor = EMISSION_FACTORS["car"]["large"]
        else:
            factor = EMISSION_FACTORS["car"]["medium"]  # Default
        
        car_footprint = annual_distance * factor / 1000  # Convert to tonnes
        footprint += car_footprint
    
    # Public transport
    public_transport_trips = float(user_responses.get("Transportation_public_transport", 0))
    annual_trips = public_transport_trips * 52
    public_transport_footprint = annual_trips * EMISSION_FACTORS["public_transport"] / 1000
    footprint += public_transport_footprint
    
    # Flights
    flights_yearly = float(user_responses.get("Transportation_flights_yearly", 0))
    flight_footprint = flights_yearly * EMISSION_FACTORS["flight"] / 1000
    footprint += flight_footprint
    
    # Bicycle usage (reduces footprint)
    if "Transportation_cycle_usage" in user_responses and user_responses["Transportation_cycle_usage"] == "yes":
        cycle_distance = float(user_responses.get("Transportation_cycle_distance", 0))
        
        # Assume cycling replaces some car trips
        # Reduction based on maximum cycle distance - this is simplified
        reduction_factor = min(cycle_distance / 10, 0.15)  # Cap reduction at 15%
        footprint = footprint * (1 - reduction_factor)
    
    return footprint

def calculate_home_energy_footprint(user_responses):
    """Calculate the home energy component of carbon footprint."""
    footprint = 0
    
    household_size = float(user_responses.get("Home Energy_household_size", 1))
    home_size = float(user_responses.get("Home Energy_home_size", 100))
    
    # Basic footprint based on home size
    base_footprint = home_size * EMISSION_FACTORS["home_size"] / 1000
    
    # Adjust for household size
    # More people in the same space is more efficient per person
    if household_size > 1:
        base_footprint = base_footprint * (1 + 0.5 * (household_size - 1)) / household_size
    
    footprint += base_footprint
    
    # Adjust for energy source
    energy_source = user_responses.get("Home Energy_energy_source", "Electricity")
    
    if "Natural gas" in energy_source:
        footprint *= 1.2
    elif "Oil" in energy_source:
        footprint *= 1.4
    elif "Propane" in energy_source:
        footprint *= 1.1
    elif "Wood" in energy_source:
        footprint *= 0.8
    elif "Renewable" in energy_source:
        footprint *= 0.6
    
    # Adjust for renewable energy
    if "Home Energy_renewable_energy" in user_responses and user_responses["Home Energy_renewable_energy"] == "yes":
        footprint *= 0.7
    
    # Adjust based on electricity bill as a proxy for consumption
    electricity_bill = float(user_responses.get("Home Energy_electricity_bill", 100))
    
    # Normalize around an average bill of 100 units
    if electricity_bill > 100:
        footprint *= (1 + (electricity_bill - 100) / 200)  # Gradual increase
    elif electricity_bill < 100:
        footprint *= (1 - (100 - electricity_bill) / 200)  # Gradual decrease
    
    return max(footprint, 0.1)  # Ensure minimum footprint

def calculate_diet_footprint(user_responses):
    """Calculate the diet component of carbon footprint."""
    footprint = 0
    
    # Base footprint for an average diet
    base_footprint = EMISSION_FACTORS["diet"]["average"]
    
    # Adjust for meat consumption
    meat_consumption = user_responses.get("Diet_meat_consumption", "I eat meat a few times a week")
    
    if "daily" in meat_consumption.lower():
        meat_factor = 1.3
    elif "few times" in meat_consumption.lower():
        meat_factor = 1.0
    elif "occasionally" in meat_consumption.lower():
        meat_factor = 0.8
    elif "vegetarian" in meat_consumption.lower():
        meat_factor = 0.5
    elif "vegan" in meat_consumption.lower():
        meat_factor = 0.4
    else:
        meat_factor = 1.0  # Default
    
    footprint += base_footprint * meat_factor
    
    # Adjust for dairy consumption
    dairy_consumption = user_responses.get("Diet_dairy_consumption", "A few times a week")
    
    if "Daily" in dairy_consumption:
        footprint *= 1.1
    elif "Never" in dairy_consumption:
        footprint *= 0.9
    
    # Adjust for local food
    if "Diet_local_food" in user_responses and user_responses["Diet_local_food"] == "yes":
        footprint *= 0.9
    
    # Adjust for organic food
    if "Diet_organic_food" in user_responses and user_responses["Diet_organic_food"] == "yes":
        footprint *= 0.95
    
    # Adjust for food waste
    food_waste = user_responses.get("Diet_food_waste", "Small amount")
    
    if "Very little" in food_waste:
        footprint *= 0.9
    elif "Large" in food_waste:
        footprint *= 1.2
    elif "Moderate" in food_waste:
        footprint *= 1.1
    
    return footprint

def calculate_shopping_footprint(user_responses):
    """Calculate the shopping component of carbon footprint."""
    footprint = 0
    
    # Clothing purchases
    clothing_purchases = float(user_responses.get("Shopping_clothing_purchases", 2))
    annual_clothing = clothing_purchases * 12
    clothing_footprint = annual_clothing * EMISSION_FACTORS["clothing"] / 1000
    footprint += clothing_footprint
    
    # Electronics purchases
    electronics_purchases = float(user_responses.get("Shopping_electronics_purchases", 1))
    electronics_footprint = electronics_purchases * EMISSION_FACTORS["electronics"] / 1000
    footprint += electronics_footprint
    
    # Adjust for secondhand shopping
    if "Shopping_secondhand_shopping" in user_responses and user_responses["Shopping_secondhand_shopping"] == "yes":
        footprint *= 0.8
    
    # Adjust for product lifespan
    if "Shopping_product_lifespan" in user_responses and user_responses["Shopping_product_lifespan"] == "yes":
        footprint *= 0.85
    
    return footprint

def calculate_waste_footprint(user_responses):
    """Calculate the waste component of carbon footprint."""
    footprint = 1.0  # Base footprint for waste
    
    # Adjust for recycling
    if "Waste_recycling" in user_responses and user_responses["Waste_recycling"] == "yes":
        footprint *= 0.8
    
    # Adjust for composting
    if "Waste_compost" in user_responses and user_responses["Waste_compost"] == "yes":
        footprint *= 0.9
    
    # Adjust for plastic usage
    plastic_usage = user_responses.get("Waste_plastic_usage", "Moderate (a few items daily)")
    
    if "Very high" in plastic_usage:
        footprint *= 1.3
    elif "High" in plastic_usage:
        footprint *= 1.2
    elif "Low" in plastic_usage:
        footprint *= 0.8
    elif "Very low" in plastic_usage:
        footprint *= 0.7
    
    # Adjust for waste production
    waste_bags = float(user_responses.get("Waste_waste_production", 2))
    
    # Normalize around 2 bags per week
    if waste_bags > 2:
        footprint *= (1 + (waste_bags - 2) / 4)  # Gradual increase
    elif waste_bags < 2:
        footprint *= (1 - (2 - waste_bags) / 4)  # Gradual decrease
    
    return footprint
