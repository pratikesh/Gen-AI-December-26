# ============================================================
# Question 03 | Easy
# Topic: Type conversion
# ============================================================
#
# Question:
# Accept a number as a string, convert it to an integer, then print the integer and its type.
#
# Input:
# 42
#
# Output:
# The number is 42
# Type: <class 'int'>
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def convert_to_int(user_input):
    # Convert the string value to int and return it.
    return int(user_input)


class Main:
    def run(self):
        # Accept a number, convert it to an integer, and print the result.
        user_input = input("Enter number (e.g. 10): ")
        if not user_input:
            print("Enter valid numbers")
            return

        response = convert_to_int(user_input)
        print(f"The number is: {response}")
        print(type(response))


if __name__ == "__main__":
    Main().run()
