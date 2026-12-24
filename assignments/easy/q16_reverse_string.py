# ============================================================
# Question 16 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print it reversed.
#
# Input:
# Python
#
# Output:
# nohtyP
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def reverse_string(text):
    # Return the reversed string.
    return  text[::-1]
    pass


class Main:
    def run(self):
        # Accept a string, call reverse_string, print the result.
        try:
            user_input = input("Enter string (e.g. python): ").strip()
            if not user_input:
                print("Enter valid string")
                return
            elif user_input.isdigit():
                print("Enter valid string")
            
            response = reverse_string(user_input)
            print(response)
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
