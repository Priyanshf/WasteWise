# Carbon Footprint Calculator

A comprehensive application for calculating personal carbon footprint with customized recommendations.

## Description

This application helps users understand their personal impact on the environment by calculating their carbon footprint across different categories of daily life. After answering a series of questions about lifestyle habits, the user receives:

1. A calculation of their total carbon footprint in tonnes of CO2 equivalent
2. A breakdown of emissions by category (transportation, home energy, diet, shopping, waste)
3. Personalized recommendations based on their specific inputs
4. Visual representations of their footprint compared to recommended thresholds

## Features

- Available in two versions:
  - Desktop GUI (built with Tkinter)
  - Web application (built with Flask)
- Comprehensive questionnaire covering multiple aspects of carbon consumption
- Dynamic recommendations that respond to user inputs
- Visual charts showing footprint breakdown and comparison to thresholds
- Educational information about carbon reduction

## Installation Requirements

1. Python 3.x
2. Required Python packages:
   - matplotlib
   - numpy
   - pillow (PIL)
   - flask (for web version)
   - tkinter (for desktop version, included with most Python installations)

## How to Run

### Web Version

1. Install the required dependencies:
```bash
pip install flask matplotlib numpy pillow
```

2. Run the Flask web application:
```bash
python main.py
```

3. Open your web browser and navigate to:
```
http://localhost:5000
```

### Desktop Version

1. Install the required dependencies:
```bash
pip install matplotlib numpy pillow
```

2. Run the Tkinter desktop application:
```bash
python carbon_footprint_calculator.py
```

## Project Structure

- `main.py` - Flask web application entry point
- `carbon_footprint_calculator.py` - Tkinter desktop application entry point
- `calculations.py` - Functions for carbon footprint calculations
- `questions.py` - Question definitions for the questionnaire
- `recommendations.py` - Functions for generating personalized recommendations
- `visualizations.py` - Functions for creating footprint visualizations
- `utils.py` - Utility functions
- `constants.py` - Constants used throughout the application
- `templates/` - HTML templates for the web application
  - `base.html` - Base template with common elements
  - `index.html` - Welcome page
  - `questionnaire.html` - Questionnaire page
  - `results.html` - Results page

## Usage Notes

1. Answer all questions honestly for the most accurate carbon footprint calculation
2. The calculator considers multiple aspects of your lifestyle including:
   - Transportation habits (car usage, public transport, flights, cycling)
   - Home energy consumption
   - Dietary choices
   - Shopping and consumption patterns
   - Waste management practices
3. The results include personalized recommendations based on your specific inputs
4. The threshold values are based on commonly used sustainability targets

## Customization

You can customize the calculator by modifying:
- `questions.py` to change or add questions
- `constants.py` to update emission factors and thresholds
- `calculations.py` to modify calculation methods
- `recommendations.py` to adjust recommendation logic

## Credits

This Carbon Footprint Calculator was developed as an educational tool to help individuals understand and reduce their environmental impact.