# ============================================================
# Question 01 | Easy
# Topic: Print and variables
# ============================================================
#
# Question:
# Create three variables: name, age, and goal. Print them on separate lines in the format shown below.
#
# Input:
# No input required.
# Use:
#   name = "Rahul"
#   age = 21
#   goal = "Learn Python for GenAI"
#
# Output:
# Name: Rahul
# Age: 21
# Goal: Learn Python for GenAI
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def print_intro(name, age, goal):
    # Print name, age, and goal in the required format.

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Goal: {goal}")
    pass


class Main:
    def run(self):
        # Create the values and call print_intro.
        name = 'Rahul'
        age = 21
        goal = 'Learn Python for GenAI'
        
        print_intro(name, age, goal)
        pass


if __name__ == "__main__":
    Main().run()
