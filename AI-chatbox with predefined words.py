def chat():
    # Questions and answers
    c = ("hello", "how are you?", "bye")
    out = ("Hii", "I'm fine, thanks!", "Goodbye!")

    while True:
        d = input("You: ").lower()

        found = False

        # Using for loop
        for i in range(len(c)):
            if d == c[i]:
                print("Bot:", out[i])
                found = True

                if d == "bye":
                    return
                break

        if not found:
            print("Bot: Invalid input")

chat()


