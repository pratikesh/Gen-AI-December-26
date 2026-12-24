# ============================================================
# Question 06 | Easy
# Topic: for loop
# ============================================================
#
# Question:
# Accept an integer n and print its multiplication table from 1 to 10.
#
# Input:
# 5
#
# Output:
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# 5 x 4 = 20
# 5 x 5 = 25
# 5 x 6 = 30
# 5 x 7 = 35
# 5 x 8 = 40
# 5 x 9 = 45
# 5 x 10 = 50
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def multiplication_table(number):
    number = int(number)
    counter = 1
    # Print the multiplication table of n from 1 to 10.
    while counter <= 10:
        multiplication = counter * number
        print(f"5 * {counter} = {multiplication}")
        counter +=1
        
    pass


class Main:
    def run(self):
            # Accept a number, multiply and print the result.
            user_input = input("Enter number (e.g. 10): ")
            if not user_input:
                print("Enter valid numbers")
                return
    
            multiplication_table(user_input)


if __name__ == "__main__":
    Main().run()
