import streamlit as st

st.title("🤖 AI Chat Bot")

user = st.text_input("You:")

if user:
    user = user.lower()

    if user in ["hii", "hey", "hello", "oii", "he"]:
        st.write("Bot: Hii Human! How may I help you?")

    elif "python" in user:
        st.write("Bot: Python is a popular, high-level, general-purpose programming language known for its simple, readable syntax, making it easy for beginners, yet powerful enough for complex tasks like web development.")
        st.write("Bot: It is used in AI, web development, and data science.")

    elif "data science" in user:
        st.write("Bot:Data science is a multidisciplinary field that uses scientific methods, algorithms, and programming to extract knowledge and insights from vast amounts of structured .")

    elif "joke" in user:
        st.write("Bot: Why do programmers prefer dark mode?")
        st.write("Bot: Because light attracts bugs!")

    elif "your name" in user:
        st.write("Bot: My name is AI Chat Bot.")

    elif "how are you" in user:
        st.write("Bot: I am fine and ready to help you!")

    elif user in ["bye", "exit", "close"]:
        st.write("Bot: Bye bye. Have a nice day!")

    else:
        st.write("Bot: sorry!!! This is not in our domain.")