import ollama

response = ollama.chat(
    model="qwen2.5-coder:0.5b",
    messages=[
        {
            "role": "user",
            "content": "Give info about Grand theft auto 6"
        }
    ]
)

print(response.message.content)
