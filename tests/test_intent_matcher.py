"""
Unit Tests — Intent Matcher
==============================
Tests the rule-based intent matching engine.

Run:  python -m pytest tests/test_intent_matcher.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from engine.intent_matcher import IntentMatcher

TEST_INTENTS = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning"],
        "responses": ["Hello!", "Hi there!"],
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you later"],
        "responses": ["Goodbye!", "See ya!"],
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "appreciate it"],
        "responses": ["You're welcome!"],
    },
}


@pytest.fixture
def matcher():
    return IntentMatcher(TEST_INTENTS, threshold=0.3)


class TestExactMatching:

    def test_exact_greeting(self, matcher):
        result = matcher.match("hello")
        assert result.matched
        assert result.intent_name == "greeting"
        assert result.score == 1.0

    def test_exact_farewell(self, matcher):
        result = matcher.match("goodbye")
        assert result.matched
        assert result.intent_name == "farewell"

    def test_exact_thanks(self, matcher):
        result = matcher.match("thank you")
        assert result.matched
        assert result.intent_name == "thanks"

    def test_case_insensitive(self, matcher):
        result = matcher.match("HELLO")
        assert result.matched
        assert result.intent_name == "greeting"

    def test_with_extra_whitespace(self, matcher):
        result = matcher.match("  hello  ")
        assert result.matched


class TestSubstringMatching:

    def test_pattern_in_longer_input(self, matcher):
        result = matcher.match("hey, I wanted to ask something")
        assert result.matched
        assert result.intent_name == "greeting"

    def test_goodbye_in_sentence(self, matcher):
        result = matcher.match("okay bye for now")
        assert result.matched
        assert result.intent_name == "farewell"


class TestNoMatch:

    def test_unrelated_input(self, matcher):
        result = matcher.match("What is the capital of France?")
        assert not result.matched

    def test_empty_input(self, matcher):
        result = matcher.match("")
        assert not result.matched

    def test_random_gibberish(self, matcher):
        result = matcher.match("asdfghjkl qwerty")
        assert not result.matched


class TestResponseGeneration:

    def test_response_from_pool(self, matcher):
        result = matcher.match("hello")
        assert result.response in ["Hello!", "Hi there!"]


class TestConfiguration:

    def test_get_all_intent_names(self, matcher):
        names = matcher.get_all_intent_names()
        assert set(names) == {"greeting", "farewell", "thanks"}

    def test_get_patterns_for(self, matcher):
        patterns = matcher.get_patterns_for("greeting")
        assert "hello" in patterns

    def test_get_patterns_unknown_intent(self, matcher):
        patterns = matcher.get_patterns_for("nonexistent")
        assert patterns == []

    def test_high_threshold_stricter(self):
        strict = IntentMatcher(TEST_INTENTS, threshold=0.9)
        exact = strict.match("hello")
        assert exact.matched
