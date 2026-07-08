from datetime import datetime


def greet(name):
    current_time = datetime.now().strftime("%H:%M:%S")
    return f"Hello there, {name}! Current time: {current_time}"