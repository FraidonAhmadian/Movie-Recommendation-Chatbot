import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

conversation = []

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.title("MY First Chatbot- Movie Suggestion")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Ask me something.....")

if user_input:
    st.session_state.messages.append({
        "role" : "user",
        "content" : user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking...."):
            groq_response = client.chat.completions.create(
                model= "openai/gpt-oss-20b",
                messages= st.session_state.messages
            )
            answer = groq_response.choices[0].message.content
            st.markdown(answer)

    st.session_state.messages.append({
        "role" : "assistant",
        "content": answer
    })

   
