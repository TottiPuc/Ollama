import ollama

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user",
               "content": "Listame los planetas del sistema solar"}]
)

print(response["message"]["content"])