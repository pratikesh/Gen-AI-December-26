# ============================================================
# Question 07 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept an integer n and print the sum of all numbers from 1 to n.
#
# Input:
# 5
#
# Output:
# Sum: 15
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def sum_1_to_n(n):
    number = int(n)
    # Return the sum of numbers from 1 to n.
    total = 0
    for counter in range(1, number + 1):
        total += counter
    return total


class Main:
    def run(self):
        # Accept n, call sum_1_to_n, print the result.
        user_input = input("Enter number (e.g. 10): ")
        if not user_input:
            print("Enter valid numbers")
            return
            
        response = sum_1_to_n(user_input)
        print(f"Sum: {response}")
        pass


if __name__ == "__main__":
    Main().run()
