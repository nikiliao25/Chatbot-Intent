"""
Unit Tests — FAQ Matcher (TF-IDF + Cosine Similarity)
=======================================================
Tests the TF-IDF based FAQ matching engine.

Run:  python -m pytest tests/test_faq_matcher.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from engine.faq_matcher import FAQMatcher

TEST_FAQS = [
    {"question": "What is Python?", "answer": "Python is a programming language."},
    {"question": "What is JavaScript?", "answer": "JavaScript is a web language."},
    {"question": "What is machine learning?", "answer": "ML is a subset of AI."},
    {"question": "What is HTML?", "answer": "HTML is a markup language."},
    {"question": "How do I learn programming?", "answer": "Start with Python."},
]


@pytest.fixture
def faq_matcher():
    return FAQMatcher(TEST_FAQS, threshold=0.2)


class TestExactQuestionMatch:

    def test_exact_python_question(self, faq_matcher):
        result = faq_matcher.match("What is Python?")
        assert result.matched
        assert result.answer == "Python is a programming language."
        assert result.score > 0.5

    def test_exact_ml_question(self, faq_matcher):
        result = faq_matcher.match("What is machine learning?")
        assert result.matched
        assert "AI" in result.answer


class TestSimilarQuestions:

    def test_rephrased_python(self, faq_matcher):
        result = faq_matcher.match("Tell me about Python")
        assert result.matched
        assert "Python" in result.answer

    def test_rephrased_learning(self, faq_matcher):
        result = faq_matcher.match("How can I learn to program?")
        assert result.matched

    def test_partial_match(self, faq_matcher):
        result = faq_matcher.match("Python programming")
        assert result.matched


class TestNoMatch:

    def test_completely_unrelated(self, faq_matcher):
        result = faq_matcher.match("What is the weather today?")
        # Might or might not match — check that score is low
        if result.matched:
            assert result.score < 0.5

    def test_empty_input(self, faq_matcher):
        result = faq_matcher.match("")
        assert not result.matched

    def test_whitespace_only(self, faq_matcher):
        result = faq_matcher.match("   ")
        assert not result.matched


class TestTopN:

    def test_top_3_returns_list(self, faq_matcher):
        results = faq_matcher.match_top_n("What is programming?", n=3)
        assert isinstance(results, list)
        assert len(results) == 3

    def test_top_n_sorted_by_score(self, faq_matcher):
        results = faq_matcher.match_top_n("Python language", n=3)
        scores = [r.score for r in results]
        assert scores == sorted(scores, reverse=True)

    def test_top_n_empty_input(self, faq_matcher):
        results = faq_matcher.match_top_n("", n=3)
        assert results == []


class TestConfiguration:

    def test_faq_count(self, faq_matcher):
        assert faq_matcher.faq_count == 5

    def test_vocabulary_size_positive(self, faq_matcher):
        assert faq_matcher.get_vocabulary_size() > 0

    def test_high_threshold_fewer_matches(self):
        strict = FAQMatcher(TEST_FAQS, threshold=0.9)
        result = strict.match("Tell me something about coding")
        # Very high threshold should reject most fuzzy matches
        assert not result.matched or result.score >= 0.9

    def test_low_threshold_more_matches(self):
        lenient = FAQMatcher(TEST_FAQS, threshold=0.05)
        result = lenient.match("language")
        assert result.matched
