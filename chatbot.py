# DecodeLabs Project 1
# Rule-Based AI Chatbot
# Beginner-friendly but polished version

def normalize_text(text):
    """
    Clean the user's input so matching becomes easier.
    Example: "  HELLO  " -> "hello"
    """
    return text.lower().strip()


def get_response(user_input):
    """
    Return a fixed response based on simple rules.
    This is rule-based AI, not machine learning.
    """

    # Exit commands
    if user_input in {"bye", "exit", "quit", "stop"}:
        return "exit", "Bot: Goodbye! Have a great day."

    # Greetings
    elif user_input in {"hello", "hi", "hey", "good morning", "good evening"}:
        return "continue", "Bot: Hello! How can I help you?"

    # Thanks
    elif user_input in {"thanks", "thank you", "thx"}:
        return "continue", "Bot: You're welcome!"

    # Help
    elif user_input in {"help", "commands", "options"}:
        return (
            "continue",
            "Bot: I can respond to greetings, thanks, my name, about me, and exit commands."
        )

    # Name / identity
    elif user_input in {"your name", "who are you", "what is your name"}:
        return "continue", "Bot: I am DecodeBot, a simple rule-based chatbot."

    # About / creator
    elif user_input in {"who made you", "about", "developer", "creator"}:
        return "continue", "Bot: I was built as a DecodeLabs Project 1 rule-based chatbot."

    # How are you
    elif user_input in {"how are you", "how r you", "how are u"}:
        return "continue", "Bot: I'm doing well. Thanks for asking!"

    # Fallback response for unknown input
    else:
        return "continue", "Bot: Sorry, I don't understand that. Type 'help' to see options."


def main():
    print("Bot: Hello! I am DecodeBot.")
    print("Bot: This is a rule-based chatbot.")
    print("Bot: Type 'help' to see what I can do.")
    print("Bot: Type 'bye' or 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        cleaned_input = normalize_text(user_input)

        status, reply = get_response(cleaned_input)
        print(reply)

        if status == "exit":
            break


# Start the chatbot
if __name__ == "__main__":
    main()