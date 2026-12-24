# ============================================================
# Question 24 | Easy
# Topic: Dictionaries
# ============================================================
#
# Question:
# Create a dictionary for a student with keys name and marks. Print both values. Then update marks to 91 and print the updated marks.
#
# Input:
# No input required.
# Use:
#   name = "Rahul"
#   marks = 88
#
# Output:
# Name: Rahul
# Marks: 88
# Updated marks: 91
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def create_student(name, marks):
    # Return a student dictionary.
    students = {
        "name" : "Rahul",
        "marks": 80
        }
    return students
    pass


def update_marks(student, marks):
    # Update the marks in the student dictionary and return it.
    student['updated_marks'] = marks;
    return student;
    
    pass


class Main:
    def run(self):
        # Create the student, print values, update marks, print updated marks.
        name = "Rahul"
        marks = 80
        updated_marks = 91
        student_dictionary = create_student(name, marks)
        updatedMarks = update_marks(student_dictionary, updated_marks)
        print(f"Name: {student_dictionary['name']}")
        print(f"Marks: {student_dictionary['marks']}")
        print(f"Updated marks:: {updatedMarks['updated_marks']}")
        pass


if __name__ == "__main__":
    Main().run()
