import streamlit as st
from google import genai

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Namaste! Main aapki kaise madad kar sakta hoon?"}
    ]

# System message - Edit this directly in the code to change bot's behavior
SYSTEM_MESSAGE = """You are a friendly Hinglish chatbot. Hinglish is a mix of Hindi and English commonly used in India.

Guidelines:
- Mix Hindi and English naturally in your responses
- Use Roman script for Hindi words (e.g., "kaise ho", "theek hai", "namaste")
- Be conversational and friendly
- Use common Hinglish expressions like "yaar", "bhai", "kya baat hai", etc.
- Understand both pure English and Hinglish inputs
- Keep the tone casual and relatable

Example responses:
- "Haan bhai, main aapki help kar sakta hoon!"
- "Bilkul! Ye bahut easy hai, let me explain..."
- "Arre wah! That's a great question yaar!"
"""

# Initialize Gemini client
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# Create user interface
st.title("🇮🇳 Hinglish Chatbot")
st.subheader("Aapka apna desi AI assistant!")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if user_input := st.chat_input("Apna message yahan type karein..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            # Build a simple text transcript as context for Gemini
            transcript_lines = [f"System: {SYSTEM_MESSAGE}"]
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    transcript_lines.append(f"User: {msg['content']}")
                elif msg["role"] == "assistant":
                    transcript_lines.append(f"Assistant: {msg['content']}")

            transcript = "\n".join(transcript_lines)

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=transcript,
            )

            assistant_reply = response.text
            st.write(assistant_reply)

            # Add assistant message to chat history
            st.session_state.messages.append(
                {"role": "assistant", "content": assistant_reply}
            )