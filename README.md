# 🗣️ Conversational Chatbot

A modern conversational chatbot built with Streamlit and the Gemini (Google GenAI) Python SDK.

This repository includes **two chatbot applications**:
1. `chatbot.py` - Standard conversational chatbot (English)
2. `hinglish_bot.py` - Hinglish chatbot with customizable system messages

## Features

- 💬 Interactive chat interface with message history
- 🧠 Powered by Google's Gemini model `gemini-2.5-flash`
- 🎨 Clean and intuitive UI built with Streamlit
- 🔒 Secure API key management with Streamlit secrets
- 🇮🇳 Hinglish bot with customizable personality

## Tech Stack

- **Frontend**: Streamlit
- **LLM Client**: `google-genai` (Gemini SDK)
- **Model**: `gemini-2.5-flash`
- **Python**: 3.8+

## Prerequisites

- Python 3.8 or higher
- Gemini API key (`https://ai.google.dev/`)

## Installation

1. **Go to the project directory**:
   ```bash
   cd chatbot_Course
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key**:
   - Open `.streamlit/secrets.toml`
   - Add your Gemini API key:
     ```toml
     GEMINI_API_KEY = "your-gemini-api-key"
     ```

## Usage

### Standard Chatbot (`chatbot.py`)

1. **Run the application**:
   ```bash
   streamlit run chatbot.py
   ```

2. **Access the chatbot**:
   - The app will automatically open in your browser
   - Default URL: `http://localhost:8501`

3. **Start chatting**:
   - Type your message in the chat input at the bottom
   - Press Enter to send
   - The AI will respond with context from your conversation history

### Hinglish Chatbot (`hinglish_bot.py`)

1. **Run the Hinglish bot**:
   ```bash
   streamlit run hinglish_bot.py
   ```

2. **Customize the bot** (Optional):
   - Open `hinglish_bot.py` in a text editor
   - Edit the `SYSTEM_MESSAGE` variable near the top of the file
   - Save and restart the bot

3. **Chat in Hinglish**:
   - Type in Hindi, English, or Hinglish
   - The bot will respond in natural Hinglish
   - Example: `Bhai, machine learning kaise seekhun?`

## Project Structure

```text
chatbot_Course/
├── chatbot.py                      # Standard conversational chatbot
├── hinglish_bot.py                 # Hinglish chatbot (customizable)
├── requirements.txt                # Python dependencies
├── README.md                       # Main documentation
├── .streamlit/
│   └── secrets.toml               # API keys (not committed to git)
└── .gitignore                     # Git ignore file
```

## Customizing System Messages (Hinglish Bot)

The Hinglish bot allows you to customize the AI's personality by editing the code:

1. Open `hinglish_bot.py` in any text editor  
2. Find the `SYSTEM_MESSAGE` variable  
3. Replace the text with your custom message  
4. Save and restart the bot  

**Example custom system message**:

```python
SYSTEM_MESSAGE = """You are a coding tutor who teaches in Hinglish.
Explain programming concepts using simple Hindi-English mix.
Use examples that Indian students can relate to.
Be encouraging and patient.
"""
```

## Security

- Never commit your `.streamlit/secrets.toml` file to version control.
- Keep your Gemini API key private and rotate it if you suspect exposure.

## Troubleshooting

### Common issues

- **Authentication errors**:
  - Double-check that `GEMINI_API_KEY` is set correctly in `.streamlit/secrets.toml`
  - Ensure the key has access to the Gemini API

- **Import errors**:
  - Make sure dependencies are installed:
    ```bash
    pip install -r requirements.txt
    ```

## Dependencies

- `google-genai` - Official Gemini Python SDK
- `streamlit` - Web interface

---

**Happy Chatting! 🚀**
