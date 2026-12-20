import streamlit as st
from chatbot_backend import chatbot_backend

st.set_page_config(page_title="AI College Enquiry Chatbot", page_icon="🎓", layout="centered")

@st.cache_resource
def load_chatbot():
    return CollegeChatbot()

bot = load_chatbot()

st.title("🎓 AI College Enquiry Chatbot")
st.write("Your simple virtual assistant for common college-related questions.")
st.caption("Machine Learning: TF-IDF + Cosine Similarity")

with st.sidebar:
    st.header("About Project")
    st.write("This chatbot matches a student's question with the closest question in a college FAQ dataset.")
    st.write("**Topics:** Admissions, courses, fees, eligibility, scholarships, placements and facilities.")
    st.warning("Demo answers are sample content. Replace them with verified information from your college.")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! 👋 Welcome. How can I help you with your college enquiry today?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about admission, fees, courses, placements...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    result = bot.get_response(question)
    with st.chat_message("assistant"):
        st.markdown(result["answer"])
        with st.expander("View matching details"):
            st.write("Category:", result["intent"])
            st.write("Matched FAQ:", result["matched_question"] or "No suitable FAQ found")
            st.write("Similarity score:", f'{result["confidence"]:.3f}')

    st.session_state.messages.append({"role": "assistant", "content": result["answer"]})

st.divider()
st.caption("Capstone project demo • Verify college information before official use.")
