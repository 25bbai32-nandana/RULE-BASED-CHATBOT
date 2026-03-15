import streamlit as st

st.title("Rule Based Chatbot")

def chatbot_response(user_input):

    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"

    elif "course" in user_input:
        return "We offer courses in AI, Data Analytics and Machine Learning."

    elif "exam" in user_input:
        return "Exams are conducted at the end of every semester."

    elif "project" in user_input:
        return "Students must complete a mini project and final project."

    elif "bye" in user_input:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I didn't understand that."

user_input = st.text_input("You:")

if user_input:
    response = chatbot_response(user_input)
    st.write("Bot:", response)