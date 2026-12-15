# file handling in python
with open("notes.txt" , "r") as file:
   # file.write("learning python")

   content = file.read()
   print(content)

# Error explanation:
# The initial open("notes.txt", "r") call used a path relative to the terminal's
# current working directory, not relative to this Python file.
# Running the script from the project directory with:
# python3 file_handling/file_intro.py
# produced a FileNotFoundError because notes.txt was not found in that location:
#
# Traceback (most recent call last):
#   File ".../file_handling/file_intro.py", line 2, in <module>
#     with open("notes.txt", "r") as file:
# FileNotFoundError: [Errno 2] No such file or directory: 'notes.txt'

#write operation
