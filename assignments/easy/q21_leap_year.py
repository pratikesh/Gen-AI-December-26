# ============================================================
# Question 21 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept a year and print Leap year if it is a leap year, otherwise print Not a leap year. A year is a leap year if it is divisible by 400, or divisible by 4 and not by 100.
#
# Input:
# 2024
#
# Output:
# Leap year
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_leap_year(year):
    # Return True if year is a leap year, otherwise False.
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    pass


class Main:
    def run(self):
        # Accept a year, call is_leap_year, print the result.
        try:
            user_input = int(input("Enter year (e.g. 2026): "))
            if not user_input:
                print("Enter valid string")
                return
            
            response = is_leap_year(user_input)
            output  = "Leap year" if response else "Not Leap Year"
            print(output)
            pass
        except ValueError as e:
            print(f"Error: {e}")
            print("Invalid input! Please enter numbers only.")
        pass    


if __name__ == "__main__":
    Main().run()
