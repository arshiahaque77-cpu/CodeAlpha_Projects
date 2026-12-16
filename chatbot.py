# Basic Chatbot


def get_response(user_input):
    # Normalize user input
    user_input = user_input.lower().strip()

    # Remove common punctuation
    for character in "!?.,;:":
        user_input = user_input.replace(character, "")

    if user_input in ["hello", "hi", "hey"]:
        return "Hello! Nice to meet you!"

    elif user_input == "how are you":
        return "I'm doing great! Thanks for asking."

    elif user_input == "what is your name":
        return "I'm PyBot, your friendly chatbot!"

    elif user_input == "what can you do":
        return "I can chat with you and respond to simple messages!"

    elif user_input == "bye":
        return "Goodbye! Have a great day!"
    
    elif user_input == "thank you":
        return "You're welcome! Happy to help!"

    elif user_input == "what is python":
        return "Python is a popular programming language known for its simplicity!"

    elif user_input == "who created you":
        return "I was created by a Python developer. That's you!"

    elif user_input == "good morning":
        return "Good morning! Hope you have a wonderful day!"

    elif user_input == "good night":
        return "Good night! Sweet dreams!"
    else:
        return "I'm sorry, I don't understand that yet."


# Start the chatbot
print("================================")
print("       WELCOME TO PYBOT")
print("================================")
print("PyBot: Hello! I'm PyBot. Let's chat!")
print("Type 'bye' whenever you want to exit.")

while True:
    user_input = input("\nYou: ")

    response = get_response(user_input)

    print("PyBot:", response)

    if user_input.lower().strip() == "bye":
        break

print("\nChat session ended. Thanks for chatting!")

