def chatbot_response(user_input):
    user_input = user_input.lower()

    # hello / hi  -> "Hello! How can I help you?"
    # python      -> "Python is a programming language."
    # genai       -> "GenAI is used to generate new content."
    # bye         -> "Goodbye! Have a great day."
    # anything else -> "Sorry, I don't understand that."
    
    if ("hello" in user_input) or ("hi" in user_input):
        return "Hello! How can I help you?"
    elif "python" in user_input:
        return "Python is a programming language."
    elif "genai" in user_input:
        return "GenAI is used to generate new content."
    elif "bye" in user_input:
        return "Goodbye! Have a great day."
    else:           
        return "Sorry, I don't understand that."


print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")
name = input("What is your name? ")
print(f"Hello, {name}! How can I help you?")

while True:
    question = input("You: ")
    answer = chatbot_response(question)
    print("Bot:", answer)
    if "bye" in question.lower():
        break
