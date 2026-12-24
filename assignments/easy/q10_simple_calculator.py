# ============================================================
# Question 10 | Easy
# Topic: Operators and conditions
# ============================================================
#
# Question:
# Accept two numbers and an operator (+, -, *, /). Print the result of the operation.
#
# Input:
# 10
# 4
# *
#
# Output:
# 40
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def calculate(a, b, operator):
    a = int(a)
    b = int(b)
    # Return the result of a operator b.
    if (operator == "+"):
        return a + b;
    elif (operator == "-"):
        return a - b
    elif (operator == "*"):
        return a * b
    elif (operator == "/"):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError("Invalid Operator Passed")
    pass


class Main:
    def run(self):
        try:
            # Accept two numbers and an operator, call calculate, print the result.
            user_input = input("Enter number with operators (e.g. 10 20 *): ")
            if not user_input:
                print("Enter valid numbers")
                return
            one, two, operator = user_input.split(" ")
            response = calculate(one , two , operator)
            print(f"{response}")
            pass
        except ValueError as e:
            print(f"Error: {e}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        


if __name__ == "__main__":
    Main().run()
