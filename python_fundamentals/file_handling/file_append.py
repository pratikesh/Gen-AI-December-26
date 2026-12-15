from pathlib import Path
notes_file = Path(__file__).with_name("notes.txt")


#append file
with notes_file.open("a", encoding="utf-8") as file:
     file.write("Now doing genai course\n")