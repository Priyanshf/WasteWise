from flask import Flask, render_template, request, redirect, url_for, session
import os
import json
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import io
import base64
from matplotlib.figure import Figure
import numpy as np

# Local imports
from questions import get_question_categories, get_questions
from calculations import calculate_carbon_footprint
from recommendations import generate_recommendations
from visualizations import create_footprint_chart
from constants import THRESHOLD_VALUES

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "development_secret_key")

@app.route('/')
def home():
    # Reset session data when starting fresh
    session.clear()
    return render_template('index.html')

@app.route('/questionnaire', methods=['GET', 'POST'])
def questionnaire():
    if request.method == 'POST':
        # Save responses from the current page
        for key, value in request.form.items():
            if key != 'submit':  # Skip the submit button
                session[key] = value
        
        # Get current category and question indices
        current_category_index = int(request.form.get('category_index', 0))
        current_question_index = int(request.form.get('question_index', 0))
        categories = get_question_categories()
        
        # Determine next page
        current_question_index += 1
        category = categories[current_category_index]
        questions = get_questions(category)
        
        # If there are more questions in this category
        if current_question_index < len(questions):
            return redirect(url_for('questionnaire', 
                                     category_index=current_category_index, 
                                     question_index=current_question_index))
        
        # If this is the last category
        elif current_category_index == len(categories) - 1:
            return redirect(url_for('results'))
        
        # Move to next category
        else:
            return redirect(url_for('questionnaire', 
                                     category_index=current_category_index + 1, 
                                     question_index=0))
    
    # GET request - display the current question
    category_index = int(request.args.get('category_index', 0))
    question_index = int(request.args.get('question_index', 0))
    
    categories = get_question_categories()
    category = categories[category_index]
    questions = get_questions(category)
    question = questions[question_index]
    
    # Calculate progress
    total_questions = sum(len(get_questions(cat)) for cat in categories)
    completed_questions = sum(len(get_questions(cat)) for cat in categories[:category_index])
    completed_questions += question_index
    progress_percentage = (completed_questions / total_questions) * 100
    
    # Get previous answer if exists
    question_id = f"{category}_{question['id']}"
    previous_answer = session.get(question_id, None)
    
    return render_template('questionnaire.html', 
                          category=category,
                          question=question,
                          category_index=category_index,
                          question_index=question_index,
                          progress_percentage=progress_percentage,
                          previous_answer=previous_answer,
                          categories=categories)

@app.route('/results')
def results():
    # Convert session data to format needed by calculation functions
    user_responses = {key: value for key, value in session.items() 
                     if not key.startswith('_') and key not in ['category_index', 'question_index']}
    
    # Calculate the carbon footprint
    footprint_result = calculate_carbon_footprint(user_responses)
    total_footprint = footprint_result["total"]
    category_footprints = footprint_result["categories"]
    
    # Generate recommendations
    recommendations = generate_recommendations(user_responses, footprint_result)
    
    # Create and save the visualization
    fig = create_footprint_chart(category_footprints, total_footprint)
    
    # Save plot to a temporary buffer
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    
    # Encode the image buffer to base64
    chart_data = base64.b64encode(buf.getbuffer()).decode('utf-8')
    
    # Determine footprint status
    threshold = THRESHOLD_VALUES["total"]
    if total_footprint > threshold:
        status_text = f"Your footprint is above the recommended level ({threshold} tonnes CO₂e)"
        status_class = "text-danger"
    else:
        status_text = f"Your footprint is within the recommended level ({threshold} tonnes CO₂e)"
        status_class = "text-success"
    
    # Group recommendations by category
    grouped_recommendations = {}
    current_category = None
    
    for rec in recommendations:
        if rec.endswith(':'):
            current_category = rec.rstrip(':')
            grouped_recommendations[current_category] = []
        elif current_category:
            grouped_recommendations[current_category].append(rec)
    
    return render_template('results.html',
                          total_footprint=total_footprint,
                          category_footprints=category_footprints,
                          chart_data=chart_data,
                          status_text=status_text,
                          status_class=status_class,
                          grouped_recommendations=grouped_recommendations)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)