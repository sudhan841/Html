while True:
    question = input ("You: ").lower()
    if question == "bye":
        print("Bot: Goodbye!")
        break
    elif "hello" in question:
        print("Bot: Hello! How can I help you?")
    elif "name" in question:
        print("Bot: I am a school-bot.")
    elif "time" in question:
        print("Bot: School starts at 8 am.")
    elif "who" in question:
        print("Bot: I am a school-bot.")
    else:
        print("Bot:Sorry i dont have that rule.")