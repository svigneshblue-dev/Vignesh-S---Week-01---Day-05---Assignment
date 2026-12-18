
import ollama

MODEL = "qwen2:0.5b"
messages = []

print("Qwen AI Chatbot")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.strip().lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model=MODEL,
        messages=messages
    )

    answer = response.message.content

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print(f"\nAI: {answer}\n")
