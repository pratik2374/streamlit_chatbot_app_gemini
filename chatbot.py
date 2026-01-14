import streamlit as st
from google import genai

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "How can I help you today?"}
    ]

# Initialize Gemini client
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

SYSTEM_MESSAGE = "You are a helpful AI assistant. Have a natural conversation with the user."

# Create user interface
st.title("🗣️ Conversational Chatbot")
st.subheader("Simple Chat Interface using Gemini")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if user_input := st.chat_input("Your question"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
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