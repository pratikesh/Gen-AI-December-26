import json

student = {
    "name": "Aarav",
    "course": "GenAI",
    "active": True 
}

json_text = json.dumps(student, indent=3)
print(json_text)
print(student)


settings = {
    "model": "example-model",
    "temperature": 0.2
}

with open("config.json", "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)
    
    

with open("config.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

print(settings["model"])