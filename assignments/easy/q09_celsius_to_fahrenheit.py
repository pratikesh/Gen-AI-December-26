# ============================================================
# Question 09 | Easy
# Topic: Arithmetic operators
# ============================================================
#
# Question:
# Accept a temperature in Celsius and convert it to Fahrenheit using F = (C * 9 / 5) + 32.
#
# Input:
# 25
#
# Output:
# 77.0 F
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def celsius_to_fahrenheit(celsius):
    # Return the Fahrenheit value.
    return (int(celsius) * 9 / 5) + 32.
    pass


class Main:
    def run(self):
        # Accept Celsius, call celsius_to_fahrenheit, print the result.
        user_input = input("Enter temperature in Celsius (e.g. 10): ")
        if not user_input:
            print("Enter valid numbers")
            return
            
        response = celsius_to_fahrenheit(user_input)
        print(f"{response} F")
        pass


if __name__ == "__main__":
    Main().run()
