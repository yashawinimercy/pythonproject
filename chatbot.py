# AI-Based Simple Chatbot Using Python

def chatbot_response(user_input):
    """Return a predefined response based on the user's message."""
    user_input = user_input.lower().strip()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How are you?"
    elif "how are you" in user_input:
        return "I'm doing great! Thank you for asking."
    elif "your name" in user_input:
        return "I am your Python Chatbot."
    elif "what can you do" in user_input:
        return "I can chat with you and answer some basic questions."
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome!"
    elif "good morning" in user_input:
        return "Good morning! Have a wonderful day."
    elif "good afternoon" in user_input:
        return "Good afternoon! How can I help you?"
    elif "good night" in user_input:
        return "Good night! Sweet dreams."
    elif "bye" in user_input:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that. Please ask something else."


def main():
    print("================================")
    print("     Welcome to AI Chatbot!")
    print("================================")

    name = input("Please enter your name: ").strip()
    if not name:
        name = "there"

    print(f"\nChatbot: Hello {name}! How can I help you?")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input == "":
            print("Chatbot: Please enter something.")
            continue

        if user_input.lower() == "exit":
            print("Chatbot: Goodbye! Have a nice day.")
            break

        response = chatbot_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()
