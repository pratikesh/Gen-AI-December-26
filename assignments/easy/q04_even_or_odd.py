# ============================================================
# Question 04 | Easy
# Topic: if-else
# ============================================================
#
# Question:
# Accept an integer and print whether it is even or odd.
#
# Input:
# 7
#
# Output:
# 7 is odd
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_or_odd(number):
    # Return "even" or "odd".
    return int(number) % 2
    pass


class Main:
    def run(self):
        # Accept a number, check even_or_odd, and print the result.
        user_input = input("Enter number (e.g. 10): ")
        if not user_input:
            print("Enter valid numbers")
            return

        response = even_or_odd(user_input)
        print(type(response));
        if not int(response):
            print(f"{user_input} is Even")
        else:
            print(f"{user_input} is Odd")

if __name__ == "__main__":
    Main().run()
