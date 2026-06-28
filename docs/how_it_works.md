# How It Works — Chatbot with Intent Recognition

## Overview

This chatbot uses a **three-stage pipeline** to understand and respond to user messages. No deep learning or LLM is involved — it relies on classic NLP techniques that are transparent and easy to understand.

---

## The Pipeline

```
User Input
    │
    ▼
┌─────────────────┐
│ 1. Intent Match  │──── Pattern matched? ──→ Return intent response
│   (rule-based)   │
└─────────────────┘
    │ no match
    ▼
┌─────────────────┐
│ 2. FAQ Match     │──── Similarity ≥ 0.25? ──→ Return FAQ answer
│   (TF-IDF)       │
└─────────────────┘
    │ no match
    ▼
┌─────────────────┐
│ 3. Fallback      │──→ Return friendly fallback message
└─────────────────┘
```

---

## Stage 1: Intent Matching

**Purpose:** Handle common conversational patterns (greetings, thanks, jokes) that don't need semantic search.

**How it works:**
1. User input is normalized (lowercased, punctuation removed, whitespace collapsed)
2. The normalized input is compared against each intent's pattern list
3. Matching strategies, in order of confidence:
   - **Exact match** — Input equals pattern exactly → score 1.0
   - **Substring** — Pattern found within input → score based on coverage ratio
4. The highest-scoring match above the threshold (default: 0.3) wins
5. A random response is selected from the matched intent's response pool

**Example:**
- Input: `"hey, I wanted to ask something"`
- Matches pattern: `"hey"` (substring)
- Score: `3/30 = 0.10` → below threshold, so falls through to FAQ
- Input: `"hey"` → exact match, score 1.0 → returns greeting

---

## Stage 2: FAQ Matching (TF-IDF + Cosine Similarity)

**Purpose:** Answer knowledge questions by finding the most relevant FAQ entry.

### TF-IDF Vectorization

**TF-IDF** (Term Frequency–Inverse Document Frequency) converts text into numerical vectors:

- **Term Frequency (TF):** How often a word appears in a document
- **Inverse Document Frequency (IDF):** Penalizes common words that appear in many documents
- **TF-IDF = TF × IDF:** Words that are frequent in one document but rare overall get the highest scores

This chatbot builds a TF-IDF matrix from all FAQ questions at startup.

### Cosine Similarity

Once the user's input is vectorized, it's compared to every FAQ question using **cosine similarity**:

```
                    A · B
cos(θ) = ─────────────────────
           ‖A‖ × ‖B‖
```

- **1.0** = identical vectors (perfect match)
- **0.0** = completely different (orthogonal)
- Threshold default: **0.25** — anything above this is considered a match

### Example

User asks: `"Tell me about Python programming"`

1. TF-IDF vectorizes this into a sparse vector
2. Cosine similarity computed against each FAQ question:
   - "What is Python?" → 0.72 (best match)
   - "What is JavaScript?" → 0.15
   - "What is HTML?" → 0.08
3. Best score (0.72) ≥ threshold (0.25) → return Python FAQ answer

---

## Stage 3: Fallback

When neither intent matching nor FAQ search produces a confident result, the chatbot returns a friendly fallback message encouraging the user to rephrase or try a different topic.

---

## Architecture Decisions

### Why separate intent matching from FAQ?

- **Speed**: Intent matching is O(n) string comparison — much faster than TF-IDF for common patterns
- **Accuracy**: Greetings and small talk don't need semantic search, and TF-IDF might misfire on short phrases like "hi" or "thanks"
- **Control**: Intent responses are hand-crafted for naturalness; FAQ answers are informational

### Why TF-IDF instead of word embeddings?

- **No external dependencies**: TF-IDF is built into scikit-learn, no need for large embedding models
- **Interpretable**: You can inspect exactly which terms contributed to the match
- **Fast**: Vectorization and similarity are computed in milliseconds
- **Good enough**: For a curated FAQ of ~25 entries, TF-IDF with bigrams performs well

### Potential Improvements

1. **Word embeddings** (Word2Vec, GloVe) for better semantic matching
2. **Spell correction** to handle typos
3. **Context tracking** to maintain multi-turn conversations
4. **Learning from logs** to identify missing FAQ entries and new intents
5. **Confidence-based suggestions** — when FAQ match is borderline, show top 3 suggestions

---

## References

- scikit-learn TF-IDF: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- Cosine Similarity: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html
- Flask documentation: https://flask.palletsprojects.com/
