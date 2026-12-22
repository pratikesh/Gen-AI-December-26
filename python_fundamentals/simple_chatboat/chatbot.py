def get_response(message):
    message = message.lower().strip()

    if "hello" in message:
        return "Hello! How can I help?"

    if "python" in message:
        return "Python is a programming language."

    if "genai" in message or "generative ai" in message:
        return "Generative AI creates content such as text and images."

    return "I do not know that yet."

while True:
    user_input = input("You: ")

    if user_input.lower().strip() in {"exit", "quit"}:
        print("Bot: Goodbye!")
        break

    print("Bot:", get_response(user_input))
    
    
    