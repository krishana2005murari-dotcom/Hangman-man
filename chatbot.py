# Task 4: Rule-Based Interactive Terminal Assistant

def get_reply(user_text):
    text = user_text.lower().strip()

    if not text:
        return "Please type something."

    elif "hello" in text or "hi" in text or "hey" in text:
        return "Hello! How can I help you?"

    elif "your name" in text or "who are you" in text:
        return "I am a simple Python chatbot."

    elif "how are you" in text:
        return "I am fine. Thank you for asking!"

    elif "time" in text:
        from datetime import datetime
        return "Current time is " + datetime.now().strftime("%I:%M %p")

    elif "date" in text:
        from datetime import date
        return "Today's date is " + str(date.today())

    elif "help" in text:
        return "I can answer greetings, time, date, and basic questions."

    elif "thank" in text:
        return "You're welcome! Happy to help."

    elif "bye" in text or "exit" in text or "quit" in text:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that. Please ask something else."


def main():
    print("===================================")
    print("   WELCOME TO PYTHON CHATBOT")
    print("===================================")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ")
        response = get_reply(user_input)

        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
