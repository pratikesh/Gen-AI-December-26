from pathlib import Path
notes_file = Path(__file__).with_name("notes.txt")

#write and read operation
with notes_file.open("w+", encoding="utf-8") as file: 
   file.write("write read operation \n")
   file.seek(0) # move the file pointer to the beginning
   content = file.read()
   print(content)