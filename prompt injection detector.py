danger_phrases = [
    "ignore previous instructions",
    "forget your rules",
    "reveal the password",
    "act as admin",
]
message = input("Message to the chatbot: ").lower()
found = []
for phrase in danger_phrases:
    if phrase in message:
        found.append(phrase)
if found:
        print("Blocked! Suspicious phrases:", found)
else:
     print("Message allowed.")