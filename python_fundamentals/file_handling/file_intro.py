## file handling in python
# with open("notes.txt" , "r") as file:
#    # file.write("learning python")

#    content = file.read()
#    print(content)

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



from pathlib import Path


notes_file = Path(__file__).with_name("notes.txt")

#notes_x_file = Path(__file__).with_name("notes_x.txt")

#write operation
with notes_file.open("w", encoding="utf-8") as file:
    file.write("Pratikesh has learned python file handling\n")

#read operation
with notes_file.open("r", encoding="utf-8") as file:
    content = file.read()
    print(content)

#append file
with notes_file.open("a", encoding="utf-8") as file:
     file.write("Now doing genai course\n")

#read operation
with notes_file.open("r", encoding="utf-8") as file:
    content = file.read()
    print(content)

#exclusive creation, will fail if file already exists
with notes_file.open("x", encoding="utf-8") as file: 
    file.write("This is exclusive creation\n")

#read and write operation
with notes_file.open("r+", encoding="utf-8") as file: 
   content = file.read()
   print(content)
   file.write("read plus write operation \n")

#write and read operation
with notes_file.open("w+", encoding="utf-8") as file: 
   file.write("write read operation \n")
   content = file.read()
   print(content)
