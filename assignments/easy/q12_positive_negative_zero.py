# ============================================================
# Question 12 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept an integer and print whether it is Positive, Negative, or Zero.
#
# Input:
# -3
#
# Output:
# Negative
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def classify_number(n):
    # Return Positive, Negative, or Zero.
    number = int(n)
    if number > 0:
        return 'Positive'
    elif number < 0:
        return 'Negative'
    elif number == 0:
        return "Zero"
    else:
        raise ValueError("Invalid input")
    pass


class Main:
    def run(self):
        # Accept an integer, call classify_number, print the result.
        try:
            user_input = input("Enter any positive negative or zero number  (e.g. -8): ")
            if not user_input:
                print("Enter valid numbers")
                return
            response = classify_number(user_input)
            print(f"{response}")
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
