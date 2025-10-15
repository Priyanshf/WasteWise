"""
Carbon Footprint Calculator
---------------------------
A GUI application to calculate personal carbon footprint and provide recommendations.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import sys
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Local imports
from questions import get_question_categories, get_questions
from calculations import calculate_carbon_footprint
from recommendations import generate_recommendations
from visualizations import create_footprint_chart
from utils import center_window, validate_numeric_input
from constants import THRESHOLD_VALUES, APP_TITLE, APP_ICON

class CarbonFootprintCalculator:
    def __init__(self, root):
        """Initialize the Carbon Footprint Calculator application."""
        self.root = root
        self.root.title(APP_TITLE)
        self.root.resizable(True, True)
        self.root.minsize(800, 600)
        
        # Try to set the app icon if it exists
        try:
            if os.path.exists(APP_ICON):
                icon = ImageTk.PhotoImage(Image.open(APP_ICON))
                self.root.iconphoto(True, icon)
        except Exception:
            pass  # If icon loading fails, continue without an icon
        
        # Center the window on the screen
        center_window(self.root, 800, 600)
        
        # Style configuration
        self.style = ttk.Style()
        self.style.configure('TLabel', font=('Arial', 12))
        self.style.configure('TButton', font=('Arial', 12))
        self.style.configure('TEntry', font=('Arial', 12))
        self.style.configure('Header.TLabel', font=('Arial', 16, 'bold'))
        self.style.configure('Category.TLabel', font=('Arial', 14, 'bold'))
        self.style.configure('Result.TLabel', font=('Arial', 14))
        
        # Initialize variables
        self.current_category_index = 0
        self.current_question_index = 0
        self.user_responses = {}
        self.categories = get_question_categories()
        
        # Create the main container frame
        self.main_frame = ttk.Frame(self.root, padding=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create the welcome screen
        self.create_welcome_screen()
    
    def create_welcome_screen(self):
        """Create the welcome screen of the application."""
        # Clear the main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        # Create welcome header
        welcome_label = ttk.Label(
            self.main_frame, 
            text="Welcome to the Carbon Footprint Calculator", 
            style='Header.TLabel'
        )
        welcome_label.pack(pady=(0, 20))
        
        # Create description text
        description_text = (
            "This application will help you calculate your personal carbon footprint "
            "and provide customized recommendations to reduce your environmental impact.\n\n"
            "You will be asked a series of questions about your lifestyle habits, "
            "including transportation, energy usage, diet, and more. "
            "Based on your answers, we'll calculate your carbon footprint "
            "and suggest ways to make more environmentally-friendly choices.\n\n"
            "Let's get started!"
        )
        description_label = ttk.Label(
            self.main_frame, 
            text=description_text, 
            wraplength=700, 
            justify='center'
        )
        description_label.pack(pady=(0, 30))
        
        # Create start button
        start_button = ttk.Button(
            self.main_frame, 
            text="Start Calculation", 
            command=self.start_questionnaire
        )
        start_button.pack(pady=(0, 20))
    
    def start_questionnaire(self):
        """Start the questionnaire process."""
        self.display_category_questions(0)
    
    def display_category_questions(self, category_index):
        """Display questions for a specific category."""
        # Update current indices
        self.current_category_index = category_index
        self.current_question_index = 0
        
        # Get current category and its questions
        category = self.categories[category_index]
        questions = get_questions(category)
        
        # Clear the main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        # Create category header
        category_label = ttk.Label(
            self.main_frame, 
            text=f"Category: {category}", 
            style='Category.TLabel'
        )
        category_label.pack(pady=(0, 20))
        
        # Create question frame
        self.question_frame = ttk.Frame(self.main_frame)
        self.question_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Create navigation frame
        self.nav_frame = ttk.Frame(self.main_frame)
        self.nav_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Progress indicator
        progress_text = f"Category {category_index + 1}/{len(self.categories)}"
        progress_label = ttk.Label(self.nav_frame, text=progress_text)
        progress_label.pack(side=tk.LEFT, padx=5)
        
        # Navigation buttons
        next_button = ttk.Button(
            self.nav_frame, 
            text="Next", 
            command=self.next_question
        )
        next_button.pack(side=tk.RIGHT, padx=5)
        
        if category_index > 0:
            prev_button = ttk.Button(
                self.nav_frame, 
                text="Previous Category", 
                command=lambda: self.display_category_questions(category_index - 1)
            )
            prev_button.pack(side=tk.RIGHT, padx=5)
        
        # Display the first question
        self.display_question(questions[0])
    
    def display_question(self, question):
        """Display a specific question."""
        # Clear the question frame
        for widget in self.question_frame.winfo_children():
            widget.destroy()
            
        # Create question label
        question_label = ttk.Label(
            self.question_frame, 
            text=question["text"], 
            wraplength=700
        )
        question_label.pack(pady=(0, 15))
        
        # Create response widgets based on question type
        if question["type"] == "boolean":
            self.create_boolean_response(question)
        elif question["type"] == "numeric":
            self.create_numeric_response(question)
        elif question["type"] == "choice":
            self.create_choice_response(question)
    
    def create_boolean_response(self, question):
        """Create boolean (Yes/No) response widgets."""
        response_var = tk.StringVar()
        
        # Set default value if previously answered
        category = self.categories[self.current_category_index]
        question_id = question["id"]
        full_id = f"{category}_{question_id}"
        
        if full_id in self.user_responses:
            response_var.set(self.user_responses[full_id])
        
        # Create response frame
        response_frame = ttk.Frame(self.question_frame)
        response_frame.pack(pady=(0, 15))
        
        # Create Yes/No radio buttons
        yes_radio = ttk.Radiobutton(
            response_frame, 
            text="Yes", 
            variable=response_var, 
            value="yes"
        )
        yes_radio.pack(side=tk.LEFT, padx=20)
        
        no_radio = ttk.Radiobutton(
            response_frame, 
            text="No", 
            variable=response_var, 
            value="no"
        )
        no_radio.pack(side=tk.LEFT, padx=20)
        
        # Store the variable for later retrieval
        self.current_response_var = response_var
    
    def create_numeric_response(self, question):
        """Create numeric response widgets."""
        response_var = tk.StringVar()
        
        # Set default value if previously answered
        category = self.categories[self.current_category_index]
        question_id = question["id"]
        full_id = f"{category}_{question_id}"
        
        if full_id in self.user_responses:
            response_var.set(self.user_responses[full_id])
        
        # Create response frame
        response_frame = ttk.Frame(self.question_frame)
        response_frame.pack(pady=(0, 15))
        
        # Create entry widget with validation
        entry = ttk.Entry(
            response_frame, 
            textvariable=response_var, 
            width=10
        )
        entry.pack(side=tk.LEFT, padx=5)
        
        # Add validation
        vcmd = (entry.register(validate_numeric_input), '%P')
        entry.configure(validate='key', validatecommand=vcmd)
        
        # Add units label if provided
        if "units" in question:
            units_label = ttk.Label(response_frame, text=question["units"])
            units_label.pack(side=tk.LEFT, padx=5)
        
        # Store the variable for later retrieval
        self.current_response_var = response_var
    
    def create_choice_response(self, question):
        """Create multiple-choice response widgets."""
        response_var = tk.StringVar()
        
        # Set default value if previously answered
        category = self.categories[self.current_category_index]
        question_id = question["id"]
        full_id = f"{category}_{question_id}"
        
        if full_id in self.user_responses:
            response_var.set(self.user_responses[full_id])
        
        # Create response frame
        response_frame = ttk.Frame(self.question_frame)
        response_frame.pack(pady=(0, 15))
        
        # Create radio buttons for each choice
        for choice in question["choices"]:
            radio = ttk.Radiobutton(
                response_frame, 
                text=choice, 
                variable=response_var, 
                value=choice
            )
            radio.pack(anchor=tk.W, pady=2)
        
        # Store the variable for later retrieval
        self.current_response_var = response_var
    
    def next_question(self):
        """Process the current question and move to the next one."""
        # Save the current response
        category = self.categories[self.current_category_index]
        questions = get_questions(category)
        question = questions[self.current_question_index]
        question_id = question["id"]
        full_id = f"{category}_{question_id}"
        
        # Get the response value
        response = self.current_response_var.get()
        
        # Validate the response
        if not response:
            messagebox.showwarning("Missing Input", "Please provide an answer before continuing.")
            return
        
        # Save the response
        self.user_responses[full_id] = response
        
        # Move to the next question or category
        self.current_question_index += 1
        
        # If there are more questions in this category
        if self.current_question_index < len(questions):
            self.display_question(questions[self.current_question_index])
        # If this is the last category
        elif self.current_category_index == len(self.categories) - 1:
            self.show_results()
        # Move to the next category
        else:
            self.display_category_questions(self.current_category_index + 1)
    
    def show_results(self):
        """Calculate and display the results."""
        # Calculate the carbon footprint
        footprint_result = calculate_carbon_footprint(self.user_responses)
        total_footprint = footprint_result["total"]
        category_footprints = footprint_result["categories"]
        
        # Generate recommendations
        recommendations = generate_recommendations(self.user_responses, footprint_result)
        
        # Clear the main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        # Create results frame
        results_frame = ttk.Frame(self.main_frame)
        results_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Create results header
        results_label = ttk.Label(
            results_frame, 
            text="Your Carbon Footprint Results", 
            style='Header.TLabel'
        )
        results_label.pack(pady=(0, 20))
        
        # Create total footprint display
        total_label = ttk.Label(
            results_frame, 
            text=f"Your annual carbon footprint: {total_footprint:.2f} tonnes CO₂e", 
            style='Result.TLabel'
        )
        total_label.pack(pady=(0, 10))
        
        # Determine if the footprint is above the threshold
        threshold = THRESHOLD_VALUES["total"]
        if total_footprint > threshold:
            status_text = f"Your footprint is above the recommended level ({threshold} tonnes CO₂e)"
            status_color = "red"
        else:
            status_text = f"Your footprint is within the recommended level ({threshold} tonnes CO₂e)"
            status_color = "green"
        
        status_label = ttk.Label(
            results_frame, 
            text=status_text, 
            foreground=status_color
        )
        status_label.pack(pady=(0, 20))
        
        # Create visualization
        fig = create_footprint_chart(category_footprints, total_footprint)
        
        chart_frame = ttk.Frame(results_frame)
        chart_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Create recommendations section
        rec_label = ttk.Label(
            results_frame, 
            text="Recommendations to Reduce Your Carbon Footprint:", 
            style='Category.TLabel'
        )
        rec_label.pack(pady=(20, 10))
        
        # Create scrollable recommendations frame
        rec_frame = ttk.Frame(results_frame)
        rec_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Create canvas for scrolling
        rec_canvas = tk.Canvas(rec_frame)
        scrollbar = ttk.Scrollbar(rec_frame, orient=tk.VERTICAL, command=rec_canvas.yview)
        rec_scrollable_frame = ttk.Frame(rec_canvas)
        
        rec_scrollable_frame.bind(
            "<Configure>",
            lambda e: rec_canvas.configure(scrollregion=rec_canvas.bbox("all"))
        )
        
        rec_canvas.create_window((0, 0), window=rec_scrollable_frame, anchor=tk.NW)
        rec_canvas.configure(yscrollcommand=scrollbar.set)
        
        rec_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add recommendations to the scrollable frame
        for i, rec in enumerate(recommendations):
            rec_text = ttk.Label(
                rec_scrollable_frame, 
                text=f"{i+1}. {rec}", 
                wraplength=700, 
                justify=tk.LEFT
            )
            rec_text.pack(anchor=tk.W, pady=5)
        
        # Create action buttons
        button_frame = ttk.Frame(self.main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        restart_button = ttk.Button(
            button_frame, 
            text="Start Over", 
            command=self.restart_calculator
        )
        restart_button.pack(side=tk.LEFT, padx=5)
        
        exit_button = ttk.Button(
            button_frame, 
            text="Exit", 
            command=self.root.destroy
        )
        exit_button.pack(side=tk.RIGHT, padx=5)
    
    def restart_calculator(self):
        """Restart the calculator from the beginning."""
        self.user_responses = {}
        self.create_welcome_screen()

def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = CarbonFootprintCalculator(root)
    root.mainloop()

if __name__ == "__main__" and not getattr(sys, 'gui_disabled', False):
    main()
