import ollama

question = "What is the monthly fee for a Gold account at Priya Bank?"

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": question}],
)

print("QUESTION:", question)
print("ANSWER:", response["message"]["content"])