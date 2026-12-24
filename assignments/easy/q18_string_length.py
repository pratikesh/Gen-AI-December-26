# ============================================================
# Question 18 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print its length.
#
# Input:
# GenAI
#
# Output:
# Length: 5
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def string_length(text):
    # Return the length of text.
    return len(text)
    pass


class Main:
    def run(self):
        # Accept a string, call string_length, print the result.
        try:
            user_input = input("Enter string (e.g. python): ").strip()
            if not user_input:
                print("Enter valid string")
                return
            elif user_input.isdigit():
                print("Enter valid string")
            
            response = string_length(user_input)
            print(response)
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
