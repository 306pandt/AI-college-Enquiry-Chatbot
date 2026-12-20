import streamlit as st
from chatbot_backend import chatbot_backend

st.set_page_config(
    page_title="AI College Enquiry Chatbot",
    page_icon="🎓"
)

st.title("🎓 AI College Enquiry Chatbot")
st.write("Ask your college-related questions here!")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question.strip():
        try:
            answer = chatbot_backend(question)
            st.success("Chatbot Answer")
            st.write(answer)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a question.")
