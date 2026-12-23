notes = {
    "exam": "The maths exam is on Monday",
    "library": "The library closes at 4pm",
    "sports": "Football practice is on Friday"
}
question = input("Ask a question: ").lower()
context = None
for topic, info in notes.items():
    if topic in question:
        context = info
        break
if context:
    print("Found this note:", context)
    print("\n prompt for the LLM:")
    print(f"Answer using only this information")
    
