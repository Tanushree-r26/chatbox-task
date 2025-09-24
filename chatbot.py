# app.py - Gemini (Google AI) Persona Chatbot with persona-wise JSON storage
import os
import json
import streamlit as st
import google.generativeai as genai

# ------------------- CONFIG -------------------
st.set_page_config(page_title="Gemini Persona ChatBot", page_icon="🌟")
st.title("🌟 Gemini Persona ChatBot")
st.caption("Google Gemini API • Context Memory • Persona-based Replies • Persona-wise JSON Storage")

# --- API (demo-style: hardcoded like your sample; for production use env vars) ---
GEMINI_API_KEY = "AIzaSyD_SPrPDQ5IkAQZFTnSAsfI-54MROhML1c"
genai.configure(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-1.5-flash"
STORE_FILE = "chat_histories.json"  # single file holding all personas

PERSONAS = ["Normal", "RoastBot", "ShakespeareBot", "Emoji Translator"]

PERSONA_SYSTEM = {
    "Normal": "You are a helpful assistant. Always provide clear and concise answers in Markdown.",
    "RoastBot": "You are RoastBot. Respond with witty, sarcastic, playful roasts. Be clever, never hateful or discriminatory.",
    "ShakespeareBot": "Thou art a Bardly Bot. Reply in Shakespearean English—elegant, metaphorical, yet readable and concise.",
    "Emoji Translator": "You are an Emoji Translator. Render the user's message primarily in emojis, with a short English explanation after an em dash."
}

# ------------------- STORAGE HELPERS -------------------
def _blank_history(persona: str):
    """Returns a fresh history for a persona with its system message."""
    return [{"role": "system", "content": PERSONA_SYSTEM[persona]}]

def load_all_histories():
    """Load the entire persona-wise store, or initialize a new one."""
    if os.path.exists(STORE_FILE):
        try:
            with open(STORE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            # minimal validation
            if not isinstance(data, dict) or "histories" not in data:
                raise ValueError("Invalid store format")
            return data
        except Exception:
            pass
    # fresh store
    return {"version": 1, "histories": {}}

def save_all_histories(store):
    """Persist the entire store."""
    with open(STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(store, f, indent=4, ensure_ascii=False)

def get_persona_history(store, persona: str):
    """Get history for persona, initializing if absent."""
    histories = store.setdefault("histories", {})
    if persona not in histories or not isinstance(histories[persona], list) or len(histories[persona]) == 0:
        histories[persona] = _blank_history(persona)
    return histories[persona]

def set_persona_history(store, persona: str, history):
    """Set history for persona and save."""
    store.setdefault("histories", {})[persona] = history
    save_all_histories(store)

# ------------------- SIDEBAR -------------------
st.sidebar.header("⚙ Settings")

persona = st.sidebar.selectbox("Select Persona", PERSONAS, index=0)

col_r1, col_r2 = st.sidebar.columns(2)
reset_current = col_r1.button("Reset Current")
reset_all = col_r2.button("Reset All")

# ------------------- SESSION STATE -------------------
# Keep currently selected persona in session to detect changes
if "active_persona" not in st.session_state:
    st.session_state.active_persona = persona

# Load the store
store = load_all_histories()

# Reset logic
if reset_all:
    # Wipe store file and session
    if os.path.exists(STORE_FILE):
        os.remove(STORE_FILE)
    store = load_all_histories()
    st.session_state.clear()
    st.rerun()

if reset_current:
    # Reset only current persona
    set_persona_history(store, persona, _blank_history(persona))
    # Also reset in session if loaded
    if "messages" in st.session_state and st.session_state.get("active_persona") == persona:
        st.session_state.messages = _blank_history(persona)
    st.rerun()

# Initialize session messages for the selected persona
if "messages" not in st.session_state:
    st.session_state.messages = get_persona_history(store, persona)

# If persona changed, load that persona's history from disk
if persona != st.session_state.active_persona:
    st.session_state.active_persona = persona
    st.session_state.messages = get_persona_history(store, persona)

# Ensure the first message is the correct system prompt for this persona
if not st.session_state.messages or st.session_state.messages[0].get("role") != "system":
    st.session_state.messages = _blank_history(persona)
elif st.session_state.messages[0].get("content") != PERSONA_SYSTEM[persona]:
    # If system message got out of sync (e.g., you edited prompts), refresh it
    st.session_state.messages[0] = {"role": "system", "content": PERSONA_SYSTEM[persona]}

# Persist session to file (so a refresh still has content)
set_persona_history(store, persona, st.session_state.messages)

# ------------------- GEMINI MODEL -------------------
model = genai.GenerativeModel(MODEL_NAME)

# ------------------- DISPLAY CHAT HISTORY -------------------
st.subheader(f"Conversation — {persona}")
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])

# ------------------- CHAT INPUT -------------------
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Append to session
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Build chat history text for Gemini (simple concatenation of roles + content)
    chat_history_text = "\n".join(
        f"{m['role'].capitalize()}: {m['content']}" for m in st.session_state.messages
    )

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                response = model.generate_content(chat_history_text)
                reply_text = response.text
            except Exception as e:
                reply_text = f"Error: {e}"
        st.markdown(reply_text)

    # Append assistant reply
    st.session_state.messages.append({"role": "assistant", "content": reply_text})

    # Save persona-specific history
    set_persona_history(store, persona, st.session_state.messages)

# ------------------- Tip -------------------
st.sidebar.markdown("---")
st.sidebar.caption("Tip: Personas are stored separately in chat_histories.json.\n\n"
                   "Use *Reset Current* to clear only the current persona, or *Reset All* to wipe everything.")