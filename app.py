import streamlit as st
from Chatbot import get_response

st.set_page_config(page_title="Smart Chatbot", page_icon="🤖")

st.title("🤖 Smart Chatbot with Memory")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Input box
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get response from your chatbot
    reply = get_response(user_input)

    # Show bot reply
    st.chat_message("assistant").write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})