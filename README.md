# Gemini Persona ChatBot (Streamlit)

A lightweight, single-file *Streamlit* app that chats with *Google Gemini* models, supports multiple *personas, and **persists conversation history* per persona using a local *JSON* file.

> File you already have: app.py (persona-wise JSON storage)
> Model: gemini-1.5-flash (changeable)
> Storage: chat_histories.json in the project root

---

## ✨ Features

* *Personas*: Normal, RoastBot, ShakespeareBot, Emoji Translator
* *Context memory*: Conversations are preserved per persona across app restarts
* *Reset controls*:

  * *Reset Current* → clears only the active persona’s history
  * *Reset All* → wipes all stored histories
* *Simple stack*: Streamlit UI + Google Generative AI SDK (Gemini)

---

## 📦 Requirements

* *Python* 3.9+
* *pip* (or uv/poetry, if you prefer)
* A *Google Gemini API key*

---

## 🚀 Quickstart

1. *Clone / copy* the project folder containing app.py.

2. *Create & activate* a virtual environment (recommended):

   bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   

3. *Install dependencies*:

   bash
   pip install streamlit google-generativeai
   

4. *Configure your API key* (recommended via env var):

   bash
   # macOS/Linux
   export GEMINI_API_KEY="YOUR_KEY_HERE"

   # Windows (PowerShell)
   setx GEMINI_API_KEY "YOUR_KEY_HERE"
   

   Then update the top of app.py to load from env instead of hardcoding:

   python
   import os
   genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
   

5. *Run the app*:

   bash
   streamlit run app.py
   

---

## 🧑‍💻 Usage

* Open the app (Streamlit will show a local URL).
* *Choose a Persona* from the sidebar.
* Type your message in the chat box.
* Switch personas anytime; the app will load that persona’s *own* history.
* Use *Reset Current* to clear only the current persona’s conversation.
* Use *Reset All* to wipe every persona’s stored chats.

---

## 🗂 Persistence & Storage

The app stores histories in a single JSON file: **chat_histories.json**.

*Structure example:*

json
{
  "version": 1,
  "histories": {
    "Normal": [
      {"role": "system", "content": "You are a helpful assistant..."},
      {"role": "user", "content": "Hi!"},
      {"role": "assistant", "content": "Hello there! How can I help today?"}
    ],
    "RoastBot": [
      {"role": "system", "content": "You are RoastBot..."},
      {"role": "user", "content": "Roast my code."},
      {"role": "assistant", "content": "With pleasure... 🔥"}
    ]
  }
}


* Each persona gets its *own array* of messages under histories[persona].
* The first message is always a *system* message for that persona.
* You can safely back up or move this file to keep chat history.

> *File location*: The default path is the app’s working directory.
> Change it by editing STORE_FILE = "chat_histories.json" in app.py.

---

## ⚙ Configuration

* *Model*: Set via MODEL_NAME (default: gemini-1.5-flash).

  * Alternatives: gemini-1.5-pro (smarter, slower), or any other available Gemini model id.
* *Personas*: Extend the PERSONAS list and PERSONA_SYSTEM dict.
* *Storage file*: Change STORE_FILE if you want a custom path (e.g., a writable config directory).

---

## 🔐 Security Notes

* *Do not commit API keys* to source control.
* Prefer environment variables (see Quickstart step 4).
* If you must share the project, ensure chat_histories.json doesn’t contain sensitive data.

---

## 🧩 Extending

### Add a new persona

1. Add to the selector list:

   python
   PERSONAS = ["Normal", "RoastBot", "ShakespeareBot", "Emoji Translator", "Haiku Bot"]
   
2. Provide a system prompt:

   python
   PERSONA_SYSTEM["Haiku Bot"] = "You write concise answers as haiku. Keep it elegant and accurate."
   

### Change the UI

* You can add input controls (temperature, max tokens) in the sidebar and pass them to the Gemini call.

---

## 🛠 Troubleshooting

* **ModuleNotFoundError**
  Ensure you installed packages in the *active* environment:

  bash
  pip install streamlit google-generativeai
  

* **Error: API key invalid or quota errors**
  Double-check the GEMINI_API_KEY value and that your Google account has access and remaining quota.

* *History not saving/loading*

  * Verify the app can *write* to chat_histories.json (permissions, working directory).
  * Confirm the file’s JSON is valid (no manual edits that broke the structure).

* *Persona system message changed but old one shows*
  The app refreshes the first system message if it detects a mismatch. If you’re editing prompts live, click *Reset Current* for a clean slate.

---

## 📁 Project Structure


.
├── app.py                 # Streamlit app (persona-wise JSON storage)
└── chat_histories.json    # Auto-created storage (ignored until first run)


> Consider adding a .gitignore:


.venv/
__pycache__/
chat_histories.json
.env


---

## 📜 License

No license specified. If you plan to share the project publicly, add a LICENSE file (MIT is a common choice).

---

## 🙌 Credits

* *Google Generative AI (Gemini)* — google-generativeai
* *Streamlit* — rapid UI for Python apps

---

*Happy building!* If you want, I can also add:

* A temperature/max-tokens slider,
* Model switcher (flash ↔ pro),
* Export chat as Markdown/JSON buttons,
* Minimal Dockerfile or Streamlit Community Cloud instructions.
