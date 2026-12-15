from pathlib import Path
notes_file = Path(__file__).with_name("notes.txt")

#exclusive creation, will fail if file already exists
with notes_file.open("x", encoding="utf-8") as file: 
    file.write("This is exclusive creation\n")