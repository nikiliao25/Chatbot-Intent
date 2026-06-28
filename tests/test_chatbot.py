"""
Integration Tests — ChatBot
==============================
Tests the full chatbot pipeline (intent -> FAQ -> fallback).

Run:  python -m pytest tests/test_chatbot.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from engine.chatbot import ChatBot

TEST_INTENTS = {
    "greeting": {
        "patterns": ["hello", "hi", "hey"],
        "responses": ["Hello!"],
    },
    "farewell": {
        "patterns": ["bye", "goodbye"],
        "responses": ["Goodbye!"],
    },
}

TEST_FAQS = [
    {"question": "What is Python?", "answer": "Python is a programming language."},
    {"question": "What is machine learning?", "answer": "ML is a subset of AI."},
]


@pytest.fixture
def chatbot():
    return ChatBot(
        intents=TEST_INTENTS,
        faq_entries=TEST_FAQS,
        intent_threshold=0.3,
        faq_threshold=0.2,
        log_conversations=False,
    )


class TestPipelinePriority:
    """Test that the three-stage pipeline fires in the correct order."""

    def test_intent_takes_priority(self, chatbot):
        """Intent should match before FAQ."""
        result = chatbot.get_response("hello")
        assert result.source == "intent"
        assert result.response == "Hello!"

    def test_faq_fires_when_no_intent(self, chatbot):
        """FAQ should match when no intent pattern applies."""
        result = chatbot.get_response("What is Python?")
        assert result.source == "faq"
        assert "programming language" in result.response

    def test_fallback_when_nothing_matches(self, chatbot):
        """Fallback should trigger when neither intent nor FAQ matches."""
        result = chatbot.get_response("asdflkjasdflkj random gibberish 12345")
        assert result.source == "fallback"


class TestIntentRouting:

    def test_greeting_intent(self, chatbot):
        result = chatbot.get_response("hi")
        assert result.source == "intent"
        assert result.intent_name == "greeting"

    def test_farewell_intent(self, chatbot):
        result = chatbot.get_response("goodbye")
        assert result.source == "intent"
        assert result.intent_name == "farewell"


class TestFAQRouting:

    def test_exact_faq(self, chatbot):
        result = chatbot.get_response("What is machine learning?")
        assert result.source == "faq"
        assert "AI" in result.response

    def test_rephrased_faq(self, chatbot):
        result = chatbot.get_response("Tell me about Python")
        assert result.source == "faq"

    def test_faq_has_confidence(self, chatbot):
        result = chatbot.get_response("What is Python?")
        assert result.confidence > 0


class TestEdgeCases:

    def test_empty_input(self, chatbot):
        result = chatbot.get_response("")
        assert result.source == "fallback"
        assert "didn't type" in result.response.lower() or "anything" in result.response.lower()

    def test_whitespace_input(self, chatbot):
        result = chatbot.get_response("   ")
        assert result.source == "fallback"

    def test_none_input(self, chatbot):
        result = chatbot.get_response(None)
        assert result.source == "fallback"


class TestResponseStructure:

    def test_response_has_all_fields(self, chatbot):
        result = chatbot.get_response("hello")
        assert hasattr(result, "response")
        assert hasattr(result, "source")
        assert hasattr(result, "confidence")
        assert hasattr(result, "intent_name")
        assert hasattr(result, "matched_question")

    def test_source_is_valid(self, chatbot):
        for msg in ["hello", "What is Python?", "xyzzy nonsense"]:
            result = chatbot.get_response(msg)
            assert result.source in ("intent", "faq", "fallback")


class TestStats:

    def test_stats_returns_dict(self, chatbot):
        stats = chatbot.get_stats()
        assert isinstance(stats, dict)
        assert "intent_categories" in stats
        assert "faq_entries" in stats

    def test_stats_correct_counts(self, chatbot):
        stats = chatbot.get_stats()
        assert stats["intent_categories"] == 2
        assert stats["faq_entries"] == 2
