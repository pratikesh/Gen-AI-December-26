# ============================================================
# Question 05 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept three integers and print the largest value.
#
# Input:
# 12
# 45
# 9
#
# Output:
# Largest: 45
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def largest_of_three(a, b, c):
    # Return the largest of the three numbers.
    return max([a,b,c])
    pass


class Main:
     def run(self):
            # Accept 3 integers, call largest_of_three, print the result.
            user_input = input("Enter two numbers (e.g. 10, 20, 30): ")
            if not user_input:
                print("Enter valid numbers")
                return
            nums = user_input.split(",")
            if len(nums) != 3:
                print("Please enter exactly 3 integers separated by a comma (e.g. 10, 20, 30).")
                return
            
            try:
                num1 = int(nums[0])
                num2 = int(nums[1])
                num3 = int(nums[2])
            except ValueError:
                print("all values must be valid integers (no decimals or letters).")
                return
            
            response = largest_of_three(num1, num2, num3)
            print(f" Largest: {response}")
            pass


if __name__ == "__main__":
    Main().run()
