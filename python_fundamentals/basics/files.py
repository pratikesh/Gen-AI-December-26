# import json
# from pathlib import Path #this is used to create a path object for the file we want to read

# # Python → JSON text
# request = {"model": "claude-opus-5-5", "max_tokens": 100, "stream": False, "stop": None}
# text = json.dumps(request) #this converts the Python dictionary into a JSON-formatted string
# print(text)
# # → {"model": "claude-opus-5-5", "max_tokens": 100, "stream": false, "stop": null}

# # JSON text → Python  (notice false → False, null → None)
# back = json.loads(text) #this converts the JSON-formatted string back into a Python dictionary
# print(back["stream"], back["stop"])       # → False None
# print(json.dumps(request, indent=2))      # pretty-printed, nice for demos

# folder = Path("demo_output")
# folder.mkdir(exist_ok=True)               # make the folder if it isn't there
# file = folder / "tickets.json"            # "/" joins paths, on any operating system

# history = [{"role": "user", "content": "Hi"}]
# with open(file, "w", encoding="utf-8") as f:       # "w" = write
#     json.dump(history, f, indent=2)

# print(file.exists())                       # → True
# print(file.read_text(encoding="utf-8")[:30])

# with open(file, encoding="utf-8") as f:            # reading (default mode is "r")
#     loaded = json.load(f)
# print(loaded == history)                   # → True


# prompt_file = folder / "system_prompt.txt"
# prompt_file.write_text("You sort support tickets.", encoding="utf-8")
# print(prompt_file.read_text(encoding="utf-8"))     # → You sort support tickets.
# print(prompt_file.suffix, prompt_file.stem)        # → .txt system_prompt



with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.tell())
    print(file.read(5))
    print(file.tell())
    #file.seek(0)
    print(file.read())
    
    
from pathlib import Path

print("Current working directory:", Path.cwd())