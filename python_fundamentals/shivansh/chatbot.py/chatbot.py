def chatbot_response(user_input):
    words = set(user_input.lower().split())

    responses = (
        ({"hello", "hi"}, "Hello! How can I help you?"),
        ({"python"}, "Python is a programming language."),
        ({"genai"}, "GenAI is used to generate new content."),
        ({"bye"}, "Goodbye! Have a great day."),
    )

    for keywords, response in responses:
        if words.intersection(keywords):
            return response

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
