from assistant import get_response
from storage import save_message, read_history

def main():
    print("Namaskar, How can i help you")
    print("Type: 'exit' to quit")
    print("Type 'history' to view history")
    
    while True:
        question = input("\nYou:")
        if question.lower() == "exit":
            print("Assistant: Goodbye")
            break
            
        if question.lower() == 'history':
            print(read_history())
            continue
        
        answer = get_response(question)
        save_message('you', question)
        save_message("assistant", answer)

        print("Assistant:", answer)
    
main();