from langchain_ollama import ChatOllama

llm = ChatOllama(   #The ChatOllama integration sends a request to your local Ollama server
    model="qwen2.5:1.5b",
    temperature=0
)

response = llm.invoke("What is LangChain?")
print(response.content)
