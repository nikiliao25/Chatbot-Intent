"""
ChatBot Orchestrator
=====================
The main chatbot class that coordinates intent matching, FAQ search,
and fallback responses into a unified conversation pipeline.
"""

import random
from dataclasses import dataclass

from .intent_matcher import IntentMatcher
from .faq_matcher import FAQMatcher
from utils.logger import ConversationLogger


@dataclass
class ChatResponse:
    """Structured response from the chatbot."""

    response: str
    source: str             # 'intent', 'faq', 'fallback'
    confidence: float = 0.0
    intent_name: str = ""
    matched_question: str = ""


# Fallback responses when neither intent nor FAQ matches
FALLBACK_RESPONSES = [
    "I'm not sure I understand. Could you rephrase that?",
    "Hmm, I don't have an answer for that. Try asking about Python, "
    "machine learning, or other tech topics!",
    "That's a great question, but it's outside my knowledge base. "
    "Could you ask something else?",
    "I'm still learning! Try asking me about programming, AI, or web development.",
    "I couldn't find a match for that. Try rephrasing, or ask me "
    "'What can you do?' to see my capabilities.",
]

# Response for empty input
EMPTY_RESPONSE = "It looks like you didn't type anything. Go ahead, ask me something!"


class ChatBot:
    """
    Main chatbot that processes messages through a three-stage pipeline:

        1. Intent matching (pattern-based)
        2. FAQ matching (TF-IDF + cosine similarity)
        3. Fallback responses

    Each stage is tried in order. The first confident match wins.
    """

    def __init__(
        self,
        intents: dict,
        faq_entries: list[dict],
        intent_threshold: float = 0.3,
        faq_threshold: float = 0.25,
        log_conversations: bool = True,
        log_filepath: str = "logs/conversations.jsonl",
    ):
        """
        Args:
            intents: Intent definitions dict.
            faq_entries: FAQ knowledge base entries.
            intent_threshold: Min score for intent matching.
            faq_threshold: Min cosine similarity for FAQ matching.
            log_conversations: Whether to log exchanges.
            log_filepath: Path to conversation log file.
        """
        self.intent_matcher = IntentMatcher(intents, threshold=intent_threshold)
        self.faq_matcher = FAQMatcher(faq_entries, threshold=faq_threshold)
        self.logger = ConversationLogger(filepath=log_filepath, enabled=log_conversations)

        self._intent_count = len(intents)
        self._faq_count = self.faq_matcher.faq_count

    def get_response(self, user_input: str) -> ChatResponse:
        """
        Process a user message and return a chatbot response.

        Pipeline:
            1. Check for empty input
            2. Try intent matching
            3. Try FAQ matching (TF-IDF + cosine similarity)
            4. Return fallback

        Args:
            user_input: Raw user message string.

        Returns:
            ChatResponse with the bot's response and metadata.
        """
        # Handle empty input
        if not user_input or not user_input.strip():
            return ChatResponse(
                response=EMPTY_RESPONSE,
                source="fallback",
            )

        # --- Stage 1: Intent Matching ---
        intent_result = self.intent_matcher.match(user_input)
        if intent_result.matched:
            chat_response = ChatResponse(
                response=intent_result.response,
                source="intent",
                confidence=intent_result.score,
                intent_name=intent_result.intent_name,
            )
            self._log(user_input, chat_response)
            return chat_response

        # --- Stage 2: FAQ Matching (TF-IDF + Cosine Similarity) ---
        faq_result = self.faq_matcher.match(user_input)
        if faq_result.matched:
            chat_response = ChatResponse(
                response=faq_result.answer,
                source="faq",
                confidence=faq_result.score,
                matched_question=faq_result.question,
            )
            self._log(user_input, chat_response)
            return chat_response

        # --- Stage 3: Fallback ---
        chat_response = ChatResponse(
            response=random.choice(FALLBACK_RESPONSES),
            source="fallback",
        )
        self._log(user_input, chat_response)
        return chat_response

    def _log(self, user_input: str, response: ChatResponse) -> None:
        """Log an exchange to the conversation logger."""
        self.logger.log(
            user_input=user_input,
            response=response.response,
            source=response.source,
            confidence=response.confidence if response.confidence else None,
            intent_name=response.intent_name if response.intent_name else None,
        )

    def get_stats(self) -> dict:
        """Return chatbot configuration stats."""
        return {
            "intent_categories": self._intent_count,
            "faq_entries": self._faq_count,
            "vocab_size": self.faq_matcher.get_vocabulary_size(),
            "session_exchanges": self.logger.session_count,
        }
