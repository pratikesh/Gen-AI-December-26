# ============================================================
# Question 13 | Easy
# Topic: for loop and range
# ============================================================
#
# Question:
# Print the numbers from 1 to 10, one number per line.
#
# Input:
# No input required.
#
# Output:
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def print_1_to_10():
    # Print numbers from 1 to 10, one per line.
    counter = 1
    for number in range(1, 10 + 1):
       # counter +=1;
        print(f"{number}")
    pass


class Main:
    def run(self):
        # Call print_1_to_10.
        print_1_to_10()
        pass


if __name__ == "__main__":
    Main().run()
