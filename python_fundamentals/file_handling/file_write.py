from pathlib import Path
notes_file = Path(__file__).with_name("notes.txt")

#write operation
with notes_file.open("w", encoding="utf-8") as file:
    file.write("THIS IS WRITE FILE\n");