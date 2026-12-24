# ============================================================
# Question 15 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept a non-negative integer n and print n factorial. Factorial of 0 is 1.
#
# Input:
# 5
#
# Output:
# 120
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def factorial(n):
    digit = int(n)
    # Return n factorial.
    counter = 1;
    result= 1;
    while counter <= digit:
        result *= counter
        counter +=1
    return result
    pass


class Main:
    def run(self):
        # Accept n, call factorial, print the result.
        try:
            user_input = input("Enter any positive (e.g. 5): ")
            if not user_input:
                print("Enter valid numbers")
                return
            elif int(user_input) <= 0:
                print("ENter non negative number only")
                return
            response = factorial(user_input)
            print(response)
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
