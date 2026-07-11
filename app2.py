from datetime import datetime


def greet(name):
    current_time = datetime.now().strftime("%H:%M:%S")
    return f"Welcome, {name}! The current time is {current_time}. Have a great day!"


if __name__ == "__main__":
    user = "World"
    print("Main branch update")