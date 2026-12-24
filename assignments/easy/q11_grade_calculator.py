# ============================================================
# Question 11 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept marks as an integer. Print Grade A if marks >= 90, Grade B if marks >= 75, otherwise Fail.
#
# Input:
# 82
#
# Output:
# Grade B
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def grade(marks):
    marks = int(marks)
    # Return Grade A, Grade B, or Fail.
    if marks >= 90:
        return "Grade A"
    elif marks >=75:
        return "Grade B"
    else:
        return "Fail"
    pass


class Main:
    def run(self):
        # Accept number as percentage and return grade, print the result.
        try:
            user_input = input("Enter percentage (e.g. 80): ")
            if not user_input:
                print("Enter valid numbers")
                return
            response = grade(user_input)
            print(f"{response}")
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass


if __name__ == "__main__":
    Main().run()
