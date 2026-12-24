# ============================================================
# Question 25 | Easy
# Topic: Functions
# ============================================================
#
# Question:
# Write a function add(a, b) that returns the sum of two numbers. Accept two integers, call the function, and print the result.
#
# Input:
# 10
# 20
#
# Output:
# 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add(a, b):
    # Return the sum of a and b.
    return int(a) + int(b)
    pass


class Main:
    def run(self):
        # Accept two integers, call add, print the result.
        try:
            user_input = input("Enter numbers (e.g. 10 20): ").strip()
            if not user_input:
                print("Enter valid numbers")
                return
            one , two = user_input.split(" ")          
            print(add(one, two))
            
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
