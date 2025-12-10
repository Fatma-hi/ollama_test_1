import ollama

# Start with an empty conversation history
messages = []

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    # Add user's message to the history
    messages.append({"role": "user", "content": user_input})

    # Get model response with full conversation history
    response = ollama.chat(
        model="gemma3:4b",
        messages=messages
    )

    # Add assistant's response to the history
    assistant_reply = response.message.content
    messages.append({"role": "assistant", "content": assistant_reply})

    print("AI:", assistant_reply)
