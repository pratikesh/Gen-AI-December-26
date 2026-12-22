from pathlib import Path
HISTORY_FILE = Path("chat_history.txt");

def save_message(role, message):
    with HISTORY_FILE.open('a', encoding="utf-8") as file:
        file.write(f"{role}: {message}\n")
        
def read_history():
    print("called")
    if not HISTORY_FILE.exists():
        print("No chat history exists")
        return "this i hisotyr"
    return HISTORY_FILE.read_text(encoding="utf-8")

        
    
