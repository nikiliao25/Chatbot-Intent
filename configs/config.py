"""
Configuration
==============
Centralized settings for the chatbot application.
"""

# ---------------------------------------------------------------------------
# Flask Server
# ---------------------------------------------------------------------------

FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
FLASK_DEBUG = True
SECRET_KEY = "chatbot-dev-key-change-in-production"

# ---------------------------------------------------------------------------
# Intent Matching
# ---------------------------------------------------------------------------

# Minimum similarity score (0.0–1.0) for an intent pattern to be
# considered a match. Lower = more lenient, higher = stricter.
INTENT_MATCH_THRESHOLD = 0.3

# ---------------------------------------------------------------------------
# FAQ Matching (TF-IDF + Cosine Similarity)
# ---------------------------------------------------------------------------

# Minimum cosine similarity (0.0–1.0) for a FAQ to be returned.
# Recommended range: 0.15–0.35
FAQ_SIMILARITY_THRESHOLD = 0.25

# TF-IDF vectorizer settings
TFIDF_MAX_FEATURES = 5000
TFIDF_NGRAM_RANGE = (1, 2)       # Unigrams + bigrams
TFIDF_STOP_WORDS = "english"

# ---------------------------------------------------------------------------
# Conversation Logging
# ---------------------------------------------------------------------------

LOG_CONVERSATIONS = True
LOG_FILE = "logs/conversations.jsonl"

# ---------------------------------------------------------------------------
# Chatbot Identity
# ---------------------------------------------------------------------------

BOT_NAME = "ChatBot"
BOT_GREETING = (
    "Hello! I'm ChatBot, your AI assistant. I can answer questions about "
    "programming, AI, web development, and more. Try typing a question "
    "or click a suggestion below!"
)
