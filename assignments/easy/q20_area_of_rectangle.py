# ============================================================
# Question 20 | Easy
# Topic: Arithmetic
# ============================================================
#
# Question:
# Accept the length and width of a rectangle and print its area.
#
# Input:
# 5
# 4
#
# Output:
# Area: 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def rectangle_area(length, width):
    # Return the area of the rectangle.
    return int(length) * int(width)
    pass


class Main:
    def run(self):
        # Accept length and width, call rectangle_area, print the result.
        try:
            user_input = input("Enter numbers (e.g. 10 20): ").strip()
            if not user_input:
                print("Enter valid numbers")
                return
            one , two = user_input.split(" ")          
            area = rectangle_area(one, two)
            
            print(f"Area = {area}")
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
