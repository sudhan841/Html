message = input("Enter a message: ").lower()

if"free"in message or "winner" in message or "won" in message:

    print("Spam")

else:
    print("not spam")
