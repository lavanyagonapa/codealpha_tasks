
def chatbot():

    print("\nWelcome to Python Chatbot!")
    print("Type 'bye' to exit the chatbot.\n")

    while True:

        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Bot: I'm Python Chatbot.")

        elif user == "what can you do":
            print("Bot: I can chat with you!")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye!")
            print("Chatbot stopped.")
            break

        else:
            print("Bot: Sorry, I don't understand.")


chatbot()
