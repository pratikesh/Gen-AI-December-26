from pathlib import Path
notes_file = Path(__file__).with_name("notes.txt")

#read operation
with notes_file.open("r", encoding="utf-8") as file:
    content = file.read()
    print(content)