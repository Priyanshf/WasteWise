"""
Utilities Module
---------------
Utility functions for the carbon footprint calculator.
"""

def center_window(window, width, height):
    """
    Center a tkinter window on the screen.
    
    Args:
        window: The tkinter window to center
        width (int): The width of the window
        height (int): The height of the window
    """
    # Get screen dimensions
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    # Calculate position coordinates
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    
    # Set the window position
    window.geometry(f"{width}x{height}+{x}+{y}")

def validate_numeric_input(value):
    """
    Validate that an input is numeric.
    
    Args:
        value (str): The input value to validate
        
    Returns:
        bool: True if the input is valid, False otherwise
    """
    # Allow empty input or numeric input
    if value == "":
        return True
    
    try:
        float(value)
        return True
    except ValueError:
        return False
