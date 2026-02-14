from groq import Groq
import os
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key="")

messages = [{"role":"user","content":"You are a very helpful AI assistant."}]

print("Groq Chatbot (Type exit to quit chatting)")
while True:
    query = input("You:")
    if (query.lower() == "exit"):
        print("ChatBot : Goodbye!!")
        break
    messages.append({"role":"user","content":query})
    response = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages = messages,
        temperature = 0.7,
        max_tokens = 1000,
    )
    answer = response.choices[0].message.content
    print(f"ChatBot : ",answer,"\n")
    messages.append({"role":"assistant","content":answer})


