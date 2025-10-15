"""
Constants Module
--------------
Defines constants used throughout the carbon footprint calculator.
"""

# Application constants
APP_TITLE = "Carbon Footprint Calculator"
APP_ICON = "carbon_icon.ico"  # This will be handled by the embedding system

# Emission factors (in kg CO2e)
EMISSION_FACTORS = {
    # Car emissions per km
    "car": {
        "small": 0.15,
        "medium": 0.19,
        "large": 0.28,
        "electric": 0.05
    },
    # Public transport per trip (average 10km)
    "public_transport": 1.5,
    # Flight per one-way trip (average medium-haul)
    "flight": 500,
    # Home size per square meter (annual)
    "home_size": 30,
    # Diet emissions (annual)
    "diet": {
        "average": 1.5,  # tonnes
        "meat_heavy": 2.0,
        "vegetarian": 0.8,
        "vegan": 0.6
    },
    # Clothing per item
    "clothing": 20,
    # Electronics per device
    "electronics": 200
}

# Threshold values (in tonnes CO2e)
THRESHOLD_VALUES = {
    "total": 5.0,  # Annual per person for 2°C warming target
    "transportation": 1.5,
    "home_energy": 1.5,
    "diet": 1.0,
    "shopping": 0.8,
    "waste": 0.2
}
