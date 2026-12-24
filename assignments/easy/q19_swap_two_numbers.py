# ============================================================
# Question 19 | Easy
# Topic: Variables
# ============================================================
#
# Question:
# Accept two integers into variables a and b, swap their values, and print the swapped values.
#
# Input:
# 3
# 8
#
# Output:
# a = 8
# b = 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def swap_numbers(a, b):
    # Return the swapped values.
    c = a
    a = b
    b = c;
    return a, b
    pass


class Main:
    def run(self):
        # Accept two integers, call swap_numbers, print the swapped values.
        try:
            user_input = input("Enter numbers (e.g. 10 20): ").strip()
            if not user_input:
                print("Enter valid numbers")
                return
            one , two = user_input.split(" ")          
            a , b = swap_numbers(one, two)
            
            print(f"a = {a}")
            print(f"b = {b}")
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    
        


if __name__ == "__main__":
    Main().run()
