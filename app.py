import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Create an object of OpenAi
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Title of the chatbot
st.title("Chatbot")

# initialize the messages array
if "messages" not in st.session_state:
    st.session_state.messages = []

#display prev messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#Chat input box
prompt = st.chat_input("Ask me a queston..")


if prompt:

    # Append the message to the messages array
    st.session_state.messages.append({
            "role": "user",
            "content": prompt
    }
        )
    
    with st.chat_message("user"):
        st.markdown(prompt)


    with st.chat_message("assistant"):
        with st.spinner("Waiting..."):
            # Send the message to LLM and ger result
            result = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=st.session_state.messages
            )
            response = result.choices[0].message.content
        st.markdown(response)

    #Append the response the the messages list
    st.session_state.messages.append({   
                "role": "assistant",
                "content": response
            }
        )
    
    

# Creat side bar and New chat button
with st.sidebar:
    st.title("Chat Settings")

    st.write("Welcome to my chatbot!")

    if st.button("New Chat"):
        st.session_state.messages = []
        st.rerun()
