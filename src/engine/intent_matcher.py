"""
Intent Matcher
===============
Rule-based intent classification using normalized pattern matching.
Checks user input against predefined pattern lists for each intent
category (greetings, farewells, jokes, etc.).
"""

import random
from dataclasses import dataclass

from utils.text_processing import normalize_text


@dataclass
class IntentMatch:
    """Result of an intent matching attempt."""

    matched: bool
    intent_name: str = ""
    response: str = ""
    score: float = 0.0


class IntentMatcher:
    """
    Matches user input against predefined intent patterns.

    Uses two strategies:
        1. Exact match — normalized input exactly equals a pattern
        2. Substring match — pattern is contained within input (scored by coverage)

    The best match above the threshold is returned.
    """

    def __init__(self, intents: dict, threshold: float = 0.3):
        """
        Args:
            intents: Dict of intent definitions.
                     Keys are intent names, values have 'patterns' and 'responses'.
            threshold: Minimum match score (0.0–1.0) to consider a valid match.
        """
        self.intents = intents
        self.threshold = threshold

        # Pre-normalize all patterns for faster matching
        self._normalized_patterns = {}
        for intent_name, intent_data in intents.items():
            self._normalized_patterns[intent_name] = [
                normalize_text(p) for p in intent_data["patterns"]
            ]

    def match(self, user_input: str) -> IntentMatch:
        """
        Attempt to match user input to a known intent.

        Args:
            user_input: Raw user input string.

        Returns:
            IntentMatch with matched=True if a match was found,
            or matched=False otherwise.
        """
        normalized = normalize_text(user_input)

        if not normalized:
            return IntentMatch(matched=False)

        best_match = None
        best_score = 0.0
        best_intent_name = ""

        for intent_name, patterns in self._normalized_patterns.items():
            for pattern in patterns:
                score = self._compute_match_score(normalized, pattern)

                if score > best_score:
                    best_score = score
                    best_match = self.intents[intent_name]
                    best_intent_name = intent_name

        if best_match and best_score >= self.threshold:
            response = random.choice(best_match["responses"])
            return IntentMatch(
                matched=True,
                intent_name=best_intent_name,
                response=response,
                score=round(best_score, 3),
            )

        return IntentMatch(matched=False)

    def _compute_match_score(self, normalized_input: str, pattern: str) -> float:
        """
        Compute a similarity score between user input and a pattern.

        Scoring:
            - Exact match → 1.0
            - Pattern is substring of input → len(pattern) / len(input)
            - Input is substring of pattern → len(input) / len(pattern)
            - No match → 0.0

        Args:
            normalized_input: Normalized user input.
            pattern: Normalized pattern string.

        Returns:
            Score between 0.0 and 1.0.
        """
        # Exact match
        if normalized_input == pattern:
            return 1.0

        # Pattern contained in input
        if pattern in normalized_input:
            return len(pattern) / max(len(normalized_input), 1)

        # Input contained in pattern (user typed abbreviation)
        if normalized_input in pattern:
            return len(normalized_input) / max(len(pattern), 1)

        return 0.0

    def get_all_intent_names(self) -> list[str]:
        """Return a list of all registered intent names."""
        return list(self.intents.keys())

    def get_patterns_for(self, intent_name: str) -> list[str]:
        """Return the patterns for a specific intent."""
        if intent_name in self.intents:
            return self.intents[intent_name]["patterns"]
        return []
