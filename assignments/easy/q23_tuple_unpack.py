# ============================================================
# Question 23 | Easy
# Topic: Tuples and unpacking
# ============================================================
#
# Question:
# Create a tuple point = (10, 20). Unpack it into x and y, then print both values.
#
# Input:
# No input required.
#
# Output:
# x = 10
# y = 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def unpack_point(point):
    # Unpack the tuple and return x and y.
    x, y = point

    print(f"x = {x}")
    print(f"y = {y}")
    pass


class Main:
    def run(self):
        # Create point = (10, 20), call unpack_point, print x and y.
        tuple_data = (10, 20)
        unpack_point(tuple_data)
        pass


if __name__ == "__main__":
    Main().run()
