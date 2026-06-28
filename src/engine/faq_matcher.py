"""
FAQ Matcher (TF-IDF + Cosine Similarity)
==========================================
Matches user queries against the FAQ knowledge base using
TF-IDF vectorization and cosine similarity scoring.
"""

from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class FAQMatch:
    """Result of a FAQ matching attempt."""

    matched: bool
    question: str = ""
    answer: str = ""
    score: float = 0.0


class FAQMatcher:
    """
    Matches user input to FAQ entries using TF-IDF + cosine similarity.

    On initialization, builds a TF-IDF matrix from all FAQ questions.
    Each user query is vectorized and compared against this matrix to
    find the closest match.

    Attributes:
        threshold: Minimum cosine similarity to return a match.
        faq_count: Number of FAQ entries in the index.
    """

    def __init__(
        self,
        faq_entries: list[dict],
        threshold: float = 0.25,
        max_features: int = 5000,
        ngram_range: tuple = (1, 2),
        stop_words: str = "english",
    ):
        """
        Args:
            faq_entries: List of dicts, each with 'question' and 'answer' keys.
            threshold: Minimum cosine similarity (0.0–1.0) for a valid match.
            max_features: Maximum features for TF-IDF vectorizer.
            ngram_range: N-gram range (e.g. (1,2) for unigrams + bigrams).
            stop_words: Stop word strategy ('english' or None).
        """
        self.threshold = threshold
        self.faq_entries = faq_entries

        self._questions = [entry["question"] for entry in faq_entries]
        self._answers = [entry["answer"] for entry in faq_entries]

        # Build TF-IDF index
        self._vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            stop_words=stop_words,
        )
        self._tfidf_matrix = self._vectorizer.fit_transform(self._questions)

    @property
    def faq_count(self) -> int:
        return len(self.faq_entries)

    def match(self, user_input: str) -> FAQMatch:
        """
        Find the most similar FAQ entry to the user's input.

        Args:
            user_input: Raw user query string.

        Returns:
            FAQMatch with matched=True if similarity ≥ threshold,
            or matched=False otherwise.
        """
        if not user_input or not user_input.strip():
            return FAQMatch(matched=False)

        # Vectorize the query
        query_vector = self._vectorizer.transform([user_input])

        # Compute cosine similarity against all FAQ questions
        similarities = cosine_similarity(query_vector, self._tfidf_matrix).flatten()

        # Find best match
        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score >= self.threshold:
            return FAQMatch(
                matched=True,
                question=self._questions[best_idx],
                answer=self._answers[best_idx],
                score=round(best_score, 3),
            )

        return FAQMatch(matched=False, score=round(best_score, 3))

    def match_top_n(self, user_input: str, n: int = 3) -> list[FAQMatch]:
        """
        Return the top N most similar FAQ entries.

        Useful for suggesting related questions when the best match
        is below the threshold.

        Args:
            user_input: Raw user query string.
            n: Number of top results to return.

        Returns:
            List of FAQMatch objects, sorted by score descending.
        """
        if not user_input or not user_input.strip():
            return []

        query_vector = self._vectorizer.transform([user_input])
        similarities = cosine_similarity(query_vector, self._tfidf_matrix).flatten()

        # Get top N indices
        top_indices = similarities.argsort()[::-1][:n]

        results = []
        for idx in top_indices:
            score = float(similarities[idx])
            results.append(FAQMatch(
                matched=score >= self.threshold,
                question=self._questions[idx],
                answer=self._answers[idx],
                score=round(score, 3),
            ))

        return results

    def get_vocabulary_size(self) -> int:
        """Return the number of terms in the TF-IDF vocabulary."""
        return len(self._vectorizer.vocabulary_)
