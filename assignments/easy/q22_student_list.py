# ============================================================
# Question 22 | Easy
# Topic: Lists
# ============================================================
#
# Question:
# Accept five student names, store them in a list, and print the list.
#
# Input:
# Rahul
# Samay
# Amit
# Karan
# Tanmay
#
# Output:
# ['Rahul', 'Samay', 'Amit', 'Karan', 'Tanmay']
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def build_student_list(names):
    # Return a list of student names.
    return names.split(" ");
    pass


class Main:
    def run(self):
        # Accept five names, call build_student_list, print the list.
        try:
            user_input = input("Enter students name (e.g. pratikesh raghav): ").strip()
            if not user_input:
                print("Enter valid string")
                return
            
            response = build_student_list(user_input)
            print(response)
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
