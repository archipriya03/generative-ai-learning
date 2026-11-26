
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

load_dotenv()

# Initialize model
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

st.title("My AI Chatbot")
st.caption("A conversational AI powered by LangChain")

# Sidebar: Select agent personality
st.sidebar.title("Choose Your Agent")

personality = st.sidebar.radio(
    "Select Personality:",
    ["Sad", "Funny", "Happy"]
)

# Set system prompt according to selection
if personality == "Sad":
    system = SystemMessage(
        content="You are a caring and supportive AI agent. "
                "Respond with empathy, kindness and understanding."
    )

elif personality == "Funny":
    system = SystemMessage(
        content="You are a funny AI agent. "
                "Make conversations entertaining and tell jokes."
    )

else:
    system = SystemMessage(
        content="You are a cheerful and happy AI agent. "
                "Always respond positively and enthusiastically."
    )

st.sidebar.write(f"Current Agent: {personality}")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    role = "user" if isinstance(message, HumanMessage) else "assistant"

    with st.chat_message(role):
        st.write(message.content)

# User input
prompt = st.chat_input("Type your message here...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Save human message
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    # Send conversation history with selected personality
    messages = [
        system,
        *st.session_state.messages
    ]

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = model.invoke(messages)

                st.write(response.content)

                # Save AI response
                st.session_state.messages.append(
                    AIMessage(content=response.content)
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
