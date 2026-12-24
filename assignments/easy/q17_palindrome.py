# ============================================================
# Question 17 | Easy
# Topic: Strings and conditions
# ============================================================
#
# Question:
# Accept a word and print Palindrome if it reads the same forwards and backwards. Otherwise print Not a palindrome. Comparison is case-sensitive.
#
# Input:
# madam
#
# Output:
# Palindrome
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_palindrome(word):
    # Return True if word is a palindrome, otherwise False.
    if word == word[::-1]:
        return 'Palindrome'
    else:
        return 'No Palindrome'
    pass


class Main:
    def run(self):
        # Accept a word, call is_palindrome, print the result.
        try:
            user_input = input("Enter string (e.g. python): ").strip()
            if not user_input:
                print("Enter valid string")
                return
            elif user_input.isdigit():
                print("Enter valid string")
            
            response = is_palindrome(user_input)
            print(response)
            pass
        except ValueError as e:
            print(f"Error: {e}")
        pass    


if __name__ == "__main__":
    Main().run()
