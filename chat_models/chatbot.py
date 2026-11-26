
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)
"""
MODEL DONT KNOW THE HISTORY OF THE CONVERSATION, SO IT WILL NOT BE ABLE TO RESPOND ACCURATELY.
ex- name is given in one chat but dont remember it in another chat 

while True:
    prompt = input("You: ")

    if prompt.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = model.invoke(prompt)
    print("AI:", response.content)
"""


#MODEL KNOW THE HISTORY HERE 

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

messages = []

while True:
    prompt = input("You: ")

    if prompt == "exit":
        print("AI: Goodbye!")
        break

    if "sad" in prompt:
        system = SystemMessage(content="You are a caring and supportive AI agent.")
    
    elif "happy" in prompt:
        system = SystemMessage(content="You are a cheerful and happy AI agent.")
    
    elif "funny" in prompt:
        system = SystemMessage(content="You are a funny AI agent. Tell jokes.")
    
    else:
        system = SystemMessage(content="You are a friendly AI assistant.")

    messages.append(system)
    messages.append(HumanMessage(content=prompt))

    response = model.invoke(messages)

    print("AI:", response.content)

    messages.append(AIMessage(content=response.content))
