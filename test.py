import ollama

response = ollama.chat(
    model='gemma2:latest',
    messages=[
        {'role': 'user', 'content': 'Hello! What can you do?'}
    ]
)

print(response['message']['content'])
