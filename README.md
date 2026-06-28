# 🤖 Chatbot with Intent Recognition

A rule-based chatbot built in Python that uses **TF-IDF** and **cosine similarity** to match user questions with predefined answers. Features an intent-matching system for greetings, FAQs, and small talk — deployed as a **Flask** web application with a polished HTML/CSS chat interface.

---

## 📸 Overview

| Feature | Description |
|---|---|
| **Intent Engine** | Pattern-based matching for greetings, farewells, thanks, jokes, small talk |
| **FAQ Matching** | TF-IDF vectorization + cosine similarity for knowledge base lookups |
| **Web Interface** | Flask app with real-time chat UI, typing indicators, suggestion chips |
| **Extensible** | Easy to add new intents, FAQ entries, and custom response handlers |
| **Logging** | Full conversation logging with timestamps and match confidence |

---

## 📁 Project Structure

```
chatbot-intent/
├── README.md
├── requirements.txt
├── setup.py
├── main.py                       # Entry point — launches Flask server
├── configs/
│   └── config.py                 # Server settings, thresholds, paths
├── src/
│   ├── __init__.py
│   ├── engine/
│   │   ├── __init__.py
│   │   ├── intent_matcher.py     # Rule-based intent classification
│   │   ├── faq_matcher.py        # TF-IDF + cosine similarity FAQ search
│   │   └── chatbot.py            # Main chatbot orchestrator
│   ├── knowledge/
│   │   ├── __init__.py
│   │   ├── intents.py            # Intent definitions (patterns + responses)
│   │   └── faq_data.py           # FAQ knowledge base entries
│   ├── web/
│   │   ├── __init__.py
│   │   └── routes.py             # Flask route handlers
│   └── utils/
│       ├── __init__.py
│       ├── text_processing.py    # Text normalization utilities
│       └── logger.py             # Conversation logging
├── templates/
│   └── index.html                # Chat interface HTML template
├── static/
│   ├── css/
│   │   └── style.css             # Chat UI styling
│   └── js/
│       └── chat.js               # Frontend chat logic
├── tests/
│   ├── __init__.py
│   ├── test_intent_matcher.py    # Intent matching unit tests
│   ├── test_faq_matcher.py       # FAQ TF-IDF matching tests
│   └── test_chatbot.py           # Integration tests
└── docs/
    └── how_it_works.md           # Technical explanation
```

---

## 🚀 Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the server

```bash
python main.py
```

### 3. Open in browser

```
http://localhost:5000
```

### 4. Run tests

```bash
python -m pytest tests/ -v
```

---

## 💬 How It Works

The chatbot processes each message through a **three-stage pipeline**:

1. **Intent Matching** — Check if the input matches known patterns (greetings, thanks, jokes, etc.) using normalized string matching
2. **FAQ Search** — Vectorize the input with TF-IDF and find the most similar FAQ question via cosine similarity
3. **Fallback** — If neither stage produces a confident match, return a friendly fallback response

Each response includes a `source` tag (`intent`, `faq`, or `fallback`) so you can see how the chatbot arrived at its answer.

---

## ⚙️ Configuration

Edit `configs/config.py` to adjust:

```python
FAQ_SIMILARITY_THRESHOLD = 0.25    # Min cosine similarity for FAQ match
INTENT_MATCH_THRESHOLD = 0.3       # Min score for intent pattern match
FLASK_PORT = 5000                  # Server port
FLASK_DEBUG = True                 # Debug mode
```

---

## 🔧 Extending the Chatbot

### Add a new intent
Edit `src/knowledge/intents.py`:
```python
"weather": {
    "patterns": ["what's the weather", "is it raining", "weather today"],
    "responses": ["I can't check the weather, but I hope it's sunny!"],
}
```

### Add a new FAQ entry
Edit `src/knowledge/faq_data.py`:
```python
{"question": "What is Docker?", "answer": "Docker is a platform for..."}
```

---

## 🛠 Tech Stack

- **Python 3.8+**
- **Flask** — Lightweight web framework
- **scikit-learn** — TF-IDF vectorization + cosine similarity
- **HTML/CSS/JavaScript** — Chat interface frontend

---

## 📝 License

MIT — free to use, modify, and distribute.
