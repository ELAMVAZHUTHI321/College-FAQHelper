print("Hello! I am the college helper. Type bye to stop.")

while True:
    question = input("You: ").lower()
    if question == "bye":
        print("Bot: Goodbye!")
        break
    elif "library" in question:
        print("Bot: The library is open 8:30 am to 6:00 pm, Monday to Saturday.")
    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")
    else:
        print("Bot: I do not know. Please contact the office.")
