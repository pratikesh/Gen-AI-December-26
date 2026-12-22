
one = 10
two = 20

print(one + two)                           # → 30
print(one - two)                           # → -10
print(one * two)                           # → 200  
print(one / two)                           # → 0.5


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print(add(10, 20))                         # → 30
print(subtract(10, 20))                    # → -10
print(multiply(10, 20))                    # → 200
print(divide(10, 20))                      # → 0.5


def calculate(a, b, op):
    user_input = input("Enter operation (+, -, *, /): ")
    if user_input == "+":
        return add(a, b)
    elif user_input == "-":
        return subtract(a, b)
    elif user_input == "*":
        return multiply(a, b)
    elif user_input == "/":
        return divide(a, b)
    else:
        print("Invalid operation")
        return None

print("Welcome to Python calculator!")
print("Type 'bye' to exit.")
name = input("What is your name? ")
print(f"Hello, {name}! How can I help you?")

while True:
    question = input("Enter numbers (space-separated) or 'bye' to exit: ")
    if "bye" in question.lower():
        break
    try:
        a, b = map(int, question.split())
        result = calculate(a, b, question)
        if result is not None:
            print(f"Result: {result}")
    except ValueError:
        print("Please enter two numbers separated by space.")