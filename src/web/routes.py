"""
Flask Routes
==============
HTTP route handlers for the chatbot web application.
Serves the HTML interface and handles chat API requests.
"""

from flask import Flask, render_template, request, jsonify

from engine.chatbot import ChatBot
from knowledge.intents import INTENTS
from knowledge.faq_data import FAQ_DATABASE


# Module-level chatbot instance (initialized in create_app)
_chatbot: ChatBot = None


def create_app(
    intent_threshold: float = 0.3,
    faq_threshold: float = 0.25,
    log_conversations: bool = True,
    secret_key: str = "dev",
) -> Flask:
    """
    Create and configure the Flask application.

    Args:
        intent_threshold: Threshold for intent matching.
        faq_threshold: Threshold for FAQ cosine similarity.
        log_conversations: Whether to enable conversation logging.
        secret_key: Flask secret key.

    Returns:
        Configured Flask app instance.
    """
    global _chatbot

    app = Flask(
        __name__,
        template_folder="../../templates",
        static_folder="../../static",
    )
    app.secret_key = secret_key

    # Initialize chatbot
    _chatbot = ChatBot(
        intents=INTENTS,
        faq_entries=FAQ_DATABASE,
        intent_threshold=intent_threshold,
        faq_threshold=faq_threshold,
        log_conversations=log_conversations,
    )

    # Register routes
    _register_routes(app)

    return app


def _register_routes(app: Flask):
    """Register all URL route handlers."""

    @app.route("/")
    def index():
        """Serve the main chat interface."""
        return render_template("index.html")

    @app.route("/chat", methods=["POST"])
    def chat():
        """
        Handle a chat message via JSON API.

        Request body:
            {"message": "user's text"}

        Response:
            {"response": "...", "source": "intent|faq|fallback",
             "confidence": 0.85, "intent_name": "...", "matched_question": "..."}
        """
        data = request.get_json(silent=True)
        if not data or "message" not in data:
            return jsonify({"error": "Missing 'message' field."}), 400

        user_message = data["message"]
        result = _chatbot.get_response(user_message)

        return jsonify({
            "response": result.response,
            "source": result.source,
            "confidence": result.confidence,
            "intent_name": result.intent_name,
            "matched_question": result.matched_question,
        })

    @app.route("/stats", methods=["GET"])
    def stats():
        """Return chatbot stats (intent count, FAQ count, etc.)."""
        return jsonify(_chatbot.get_stats())
