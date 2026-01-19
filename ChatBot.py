##imports and chat models
import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

## Streamlit UI
st.set_page_config(page_title="Conversational Q&A Chatbot")
st.header("Hey, Let's Chat")

load_dotenv()

# Initialize the chat model
chat = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.5
)

# Initialize session state for message history
if 'flowmessages' not in st.session_state:
    st.session_state['flowmessages'] = [
        SystemMessage(content="You are a comedian AI Assistant")
    ]

# Function to handle the chat logic
def chatGroq_response(question):
    # Add user question to history
    st.session_state['flowmessages'].append(HumanMessage(content=question))
    
    # Use .invoke() to get the response from the model
    answer = chat.invoke(st.session_state['flowmessages'])
    
    # Add AI response to history
    st.session_state['flowmessages'].append(AIMessage(content=answer.content))
    return answer.content

# User Input
user_input = st.text_input("Input: ", key="input")
submit = st.button("Ask the question")

# Process only when the button is clicked and input is not empty
if submit and user_input:
    response = chatGroq_response(user_input)
    st.subheader("The response is")
    st.write(response)