"""
Questions Module
---------------
Defines the questions for the carbon footprint calculator.
"""

def get_question_categories():
    """Return a list of all question categories."""
    return [
        "Transportation", 
        "Home Energy", 
        "Diet", 
        "Shopping", 
        "Waste"
    ]

def get_questions(category):
    """
    Get the questions for a specific category.
    
    Args:
        category (str): The category name
        
    Returns:
        list: A list of question dictionaries
    """
    questions = {
        "Transportation": [
            {
                "id": "car_ownership",
                "text": "Do you own or regularly use a car?",
                "type": "boolean"
            },
            {
                "id": "car_type",
                "text": "What type of car do you primarily use?",
                "type": "choice",
                "choices": [
                    "I don't use a car",
                    "Small (compact/economy)",
                    "Medium (sedan/hatchback)",
                    "Large (SUV/truck)",
                    "Electric/Hybrid"
                ]
            },
            {
                "id": "car_distance",
                "text": "How many kilometers do you drive weekly?",
                "type": "numeric",
                "units": "km"
            },
            {
                "id": "public_transport",
                "text": "How many times do you use public transportation weekly?",
                "type": "numeric",
                "units": "trips"
            },
            {
                "id": "flights_yearly",
                "text": "How many flights do you take per year?",
                "type": "numeric",
                "units": "flights"
            },
            {
                "id": "cycle_usage",
                "text": "Do you use a bicycle for transportation?",
                "type": "boolean"
            },
            {
                "id": "cycle_distance",
                "text": "What is the maximum distance for which you use your bicycle?",
                "type": "numeric",
                "units": "km"
            }
        ],
        "Home Energy": [
            {
                "id": "household_size",
                "text": "How many people live in your household?",
                "type": "numeric",
                "units": "people"
            },
            {
                "id": "home_size",
                "text": "What is the approximate size of your home?",
                "type": "numeric",
                "units": "square meters"
            },
            {
                "id": "energy_source",
                "text": "What is your primary heating source?",
                "type": "choice",
                "choices": [
                    "Natural gas",
                    "Electricity",
                    "Propane",
                    "Oil",
                    "Renewable energy",
                    "Wood"
                ]
            },
            {
                "id": "renewable_energy",
                "text": "Do you use renewable energy sources at home?",
                "type": "boolean"
            },
            {
                "id": "electricity_bill",
                "text": "What is your average monthly electricity bill?",
                "type": "numeric",
                "units": "currency units"
            }
        ],
        "Diet": [
            {
                "id": "meat_consumption",
                "text": "How would you describe your meat consumption?",
                "type": "choice",
                "choices": [
                    "I eat meat daily",
                    "I eat meat a few times a week",
                    "I eat meat occasionally",
                    "I don't eat meat (vegetarian)",
                    "I avoid all animal products (vegan)"
                ]
            },
            {
                "id": "dairy_consumption",
                "text": "How often do you consume dairy products?",
                "type": "choice",
                "choices": [
                    "Daily",
                    "A few times a week",
                    "Occasionally",
                    "Never"
                ]
            },
            {
                "id": "local_food",
                "text": "Do you primarily buy locally produced food?",
                "type": "boolean"
            },
            {
                "id": "organic_food",
                "text": "Do you primarily buy organic food?",
                "type": "boolean"
            },
            {
                "id": "food_waste",
                "text": "How much food do you typically throw away weekly?",
                "type": "choice",
                "choices": [
                    "Very little to none",
                    "Small amount",
                    "Moderate amount",
                    "Large amount"
                ]
            }
        ],
        "Shopping": [
            {
                "id": "clothing_purchases",
                "text": "How many new clothing items do you buy per month on average?",
                "type": "numeric",
                "units": "items"
            },
            {
                "id": "secondhand_shopping",
                "text": "Do you shop for secondhand/used items?",
                "type": "boolean"
            },
            {
                "id": "electronics_purchases",
                "text": "How many new electronic devices do you buy yearly?",
                "type": "numeric",
                "units": "devices"
            },
            {
                "id": "product_lifespan",
                "text": "Do you typically use products until they break or become unusable?",
                "type": "boolean"
            }
        ],
        "Waste": [
            {
                "id": "recycling",
                "text": "Do you regularly recycle?",
                "type": "boolean"
            },
            {
                "id": "compost",
                "text": "Do you compost organic waste?",
                "type": "boolean"
            },
            {
                "id": "plastic_usage",
                "text": "How would you describe your single-use plastic consumption?",
                "type": "choice",
                "choices": [
                    "Very high (many items daily)",
                    "High (several items daily)",
                    "Moderate (a few items daily)",
                    "Low (actively avoiding plastic)",
                    "Very low (almost zero plastic waste)"
                ]
            },
            {
                "id": "waste_production",
                "text": "How many bags of trash does your household produce weekly?",
                "type": "numeric",
                "units": "bags"
            }
        ]
    }
    
    return questions.get(category, [])
