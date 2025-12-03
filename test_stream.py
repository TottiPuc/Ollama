import ollama

for chunk in ollama.chat(
    model="llama3.2",
    messages=[{"role": "user",
               "content": "Listame los planetas del sistema solar"}],
    stream=True,):

    print(chunk["message"]["content"],end="",flush=True)