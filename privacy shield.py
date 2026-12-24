message = input("What do you want to send to the AI? ")

safe_message = ""
for charecter in message:
    if charecter in message:
        if charecter.isdigit():
            safe_message += charecter
        else:
            safe_message += charecter
print("Safe to check before sending:", safe_message)
