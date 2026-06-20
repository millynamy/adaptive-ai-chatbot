import streamlit as st

st.set_page_config(page_title="Adaptive AI Chatbot", layout="centered")

st.title("🤖 AI-Based Adaptive Chatbot")
st.write("This chatbot adapts based on your interaction style.")

if "messages" not in st.session_state:
    st.session_state.messages = []

def detect_user_type(user_input):
    beginner_keywords = ["what is", "explain", "learn", "beginner"]
    advanced_keywords = ["algorithm", "architecture", "optimization", "transformer"]
    confused_keywords = ["confused", "don't understand", "difficult", "hard"]

    text = user_input.lower()

    if any(word in text for word in confused_keywords):
        return "Support Mode"
    elif any(word in text for word in advanced_keywords):
        return "Advanced Mode"
    elif any(word in text for word in beginner_keywords):
        return "Beginner Mode"
    else:
        return "General Mode"

def generate_response(user_input):
    mode = detect_user_type(user_input)

    if mode == "Beginner Mode":
        response = """
Machine learning is a branch of artificial intelligence that helps computers learn from data.

Example:
If you show a computer many pictures of cats, it learns how to identify cats on its own.
"""
    elif mode == "Advanced Mode":
        response = """
Machine learning involves computational models trained on data using optimization techniques to improve predictive performance and generalization.
"""
    elif mode == "Support Mode":
        response = """
No problem. Let me simplify it.

Think of machine learning like teaching a child using examples repeatedly until they recognize patterns.
"""
    else:
        response = "I can help explain AI, machine learning, adaptive interfaces, and HCI concepts."

    return mode, response

user_input = st.text_input("Type your message")

if st.button("Send"):
    if user_input:
        mode, response = generate_response(user_input)

        st.session_state.messages.append(("You", user_input))
        st.session_state.messages.append(("Bot", response))

        st.subheader(f"Detected Mode: {mode}")

        if mode == "Beginner Mode":
            st.success("Adaptive UI: Beginner Mode Activated")
        elif mode == "Advanced Mode":
            st.info("Adaptive UI: Advanced Mode Activated")
        elif mode == "Support Mode":
            st.warning("Adaptive UI: Support Mode Activated")

for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")