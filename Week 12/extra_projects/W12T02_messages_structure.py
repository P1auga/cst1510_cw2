messages = [
    {"role": "system", "content": "You are a cybersecurity expert. Answer in clear, non-technical language."},
    {"role": "user", "content": "What is phishing?"},
    {"role": "assistant", "content": "Phishing is a social-engineering attack that tricks people into handing over credentials or data."},
    {"role": "user", "content": "Give me one way to spot it."},
]

print("Message count:", len(messages))
for message in messages:
    print(f"{message['role']:<9} | {message['content'][:60]}")

# full list is sent on every call because the API is stateless.
# the whole transcript has to be resent each time for
# the model to have context.
