# ============================================================
# Question 02 | Easy
# Topic: Input and arithmetic
# ============================================================
#
# Question:
# Accept two integers from the user and print their sum.
#
# Input:
# 10
# 20
#
# Output:
# Sum: 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add_numbers(a, b):
    return a + b
    pass


class Main:
    def run(self):
        # Accept two integers, call add_numbers, print the result.
        user_input = input("Enter two numbers (e.g. 10, 20): ")
        if not user_input:
            print("Enter valid numbers")
            return
        nums = user_input.split(",")
        if len(nums) != 2:
            print("Please enter exactly two integers separated by a comma (e.g. 10, 20).")
            return
        
        try:
            num1 = int(nums[0])
            num2 = int(nums[1])
        except ValueError:
            print("Both values must be valid integers (no decimals or letters).")
            return
        
        response = add_numbers(num1, num2)
        print(f"Sum: {response}")
        pass


if __name__ == "__main__":
    Main().run()
