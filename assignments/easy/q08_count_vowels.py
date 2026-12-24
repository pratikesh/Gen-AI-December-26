# ============================================================
# Question 08 | Easy
# Topic: Strings and loops
# ============================================================
#
# Question:
# Accept a sentence and count how many vowels it contains. Treat uppercase and lowercase vowels as the same. Vowels are a, e, i, o, u.
#
# Input:
# GenAI with Python
#
# Output:
# Vowels: 5
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def count_vowels(sentence):
    counter = 0
    vovels = ['a', 'e', 'i', 'o', 'u']
    sentenses = list(sentence.lower())
    for chars in sentenses:
        if chars in vovels:
            counter +=1;
    return counter;
    # Return the number of vowels in sentence.
    pass


class Main:
    def run(self):
        # Accept a sentence, call count_vowels, print the result.
        user_input = input("Enter text (e.g. GenAI with Python): ")
        if not user_input:
            print("Enter valid data")
            return
            
        response = count_vowels(user_input)
        print(f"Sum: {response}")
        pass


if __name__ == "__main__":
    Main().run()
