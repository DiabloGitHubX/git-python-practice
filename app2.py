from datetime import datetime


def greet(name):
    current_time = datetime.now().strftime("%H:%M:%S")
    return f"Welcome, {name}! Have a great day!"