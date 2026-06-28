#!/usr/bin/env python3
"""
Chatbot with Intent Recognition
=================================
Entry point — launches the Flask web server.

Usage:
    python main.py

Then open http://localhost:5000 in your browser.
"""

import sys
import os

# Add project directories to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "configs"))

from config import (
    FLASK_HOST, FLASK_PORT, FLASK_DEBUG, SECRET_KEY,
    INTENT_MATCH_THRESHOLD, FAQ_SIMILARITY_THRESHOLD,
    LOG_CONVERSATIONS,
)
from web.routes import create_app


def main():
    """Initialize and start the chatbot server."""
    print("=" * 55)
    print("  Chatbot with Intent Recognition")
    print("  TF-IDF • Cosine Similarity • Flask")
    print("=" * 55)

    # Create the Flask app
    app = create_app(
        intent_threshold=INTENT_MATCH_THRESHOLD,
        faq_threshold=FAQ_SIMILARITY_THRESHOLD,
        log_conversations=LOG_CONVERSATIONS,
        secret_key=SECRET_KEY,
    )

    # Print startup info
    print(f"\n  Intent threshold:   {INTENT_MATCH_THRESHOLD}")
    print(f"  FAQ threshold:      {FAQ_SIMILARITY_THRESHOLD}")
    print(f"  Logging:            {'enabled' if LOG_CONVERSATIONS else 'disabled'}")
    print(f"\n  Starting server at http://localhost:{FLASK_PORT}")
    print("  Press Ctrl+C to stop.\n")

    # Run the server
    app.run(
        host=FLASK_HOST,
        port=FLASK_PORT,
        debug=FLASK_DEBUG,
    )


if __name__ == "__main__":
    main()
