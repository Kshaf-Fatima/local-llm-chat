import streamlit as st
import requests
import json

# --- Page config ---
st.set_page_config(page_title="Local Ollama LLM Chat", layout="wide")

st.title("Local Ollama LLM Chat")
st.write("Chat with your locally running LLM via Ollama!")

# --- Session state ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Reset button ---
if st.button("Reset Conversation"):
    st.session_state.history = []

# --- User input ---
user_input = st.text_area("Type your question here:", height=80)

# --- Ollama config ---

OLLAMA_API_URL = "http://localhost:11434/api/generate"  # Correct local API endpoint

MODEL_NAME = "llama3:latest"

# --- Function to get LLM response ---
def get_ollama_response(prompt):
    try:
        data = {"model": MODEL_NAME, "prompt": prompt}
        headers = {"Content-Type": "application/json"}

        response = requests.post(OLLAMA_API_URL, headers=headers, json=data)
        text = response.text

        # Split response by newlines (each line is a separate JSON object)
        lines = text.strip().splitlines()
        full_response = ""

        for line in lines:
            try:
                obj = json.loads(line)
                if "response" in obj and obj["response"]:
                    full_response += obj["response"]
            except json.JSONDecodeError:
                continue

        if full_response.strip() == "":
            return "No response from LLM"
        return full_response

    except Exception as e:
        return f"Error connecting to LLM: {e}"
# --- Send button ---
if st.button("Send"):
    if user_input.strip() != "":
        with st.spinner("LLM is thinking..."):
            response = get_ollama_response(user_input)
        st.session_state.history.append({"user": user_input, "llm": response})
    else:
        st.warning("Please type something!")

# --- Display conversation as chat bubbles ---
if st.session_state.history:
    st.markdown("---")
    st.subheader("Conversation")
    for chat in st.session_state.history:
        # User message
        st.markdown(f"""
        <div style="background-color:#DCF8C6; padding:10px; border-radius:10px; text-align:right; margin:5px 0px;">
            <strong>You:</strong><br>{chat['user']}
        </div>
        """, unsafe_allow_html=True)

        # LLM message
        st.markdown(f"""
        <div style="background-color:#F1F0F0; padding:10px; border-radius:10px; text-align:left; margin:5px 0px;">
            <strong>LLM:</strong><br>{chat['llm']}
        </div>fila a/Extraction of digits/new file/app.py
        """, unsafe_allow_html=True)
        # end
