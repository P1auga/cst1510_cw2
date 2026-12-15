def run_console_chat(system_prompt, client):
    messages = [{"role": "system", "content": system_prompt}]
    print("Type 'quit' to exit.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print("Bye.")
            break
        if not user_input:
            continue
        messages.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print("Bot:", reply)
    return messages


if __name__ == "__main__":
    import os

    from openai import OpenAI

    api_key = os.environ.get("AI_API_KEY")
    if not api_key:
        raise SystemExit("AI_API_KEY not set - set it in your shell to run this task.")
    run_console_chat(
        "You are a helpful assistant. Keep replies short.",
        OpenAI(api_key=api_key),
    )
