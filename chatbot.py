from pathlib import Path
import re

import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Find faqs.csv beside this file, regardless of the folder used to start Python.
FAQ_FILE = Path(__file__).with_name("faqs.csv")
NO_MATCH_RESPONSE = "Sorry, I couldn't find a suitable answer."
NEGATION_WORDS = {"not", "no", "nor", "never", "neither", "without"}
# Remove common filler words, but retain words that can reverse a question's meaning.
STOP_WORDS = sorted(ENGLISH_STOP_WORDS - NEGATION_WORDS)

# Load the FAQ questions and answers from the existing dataset.
faqs = pd.read_csv(FAQ_FILE)

# Convert the stored questions into TF-IDF vectors once, when this module loads.
# Do not use preprocess_text here: it removes stopwords such as "not".
vectorizer = TfidfVectorizer(stop_words=STOP_WORDS)
faq_question_vectors = vectorizer.fit_transform(faqs["question"].fillna("").astype(str))


def _contains_negation(text: str) -> bool:
    """Check for explicit negation even when it is followed by punctuation."""
    words = re.findall(r"\b[a-z]+\b", text.lower())
    return any(word in NEGATION_WORDS for word in words)


def get_response(user_question: str, threshold: float = 0.2) -> str:
    """Return the answer for the closest FAQ, or a fallback if it is too dissimilar."""
    # Convert the customer's question with the same vocabulary as the FAQ questions.
    user_question_vector = vectorizer.transform([user_question])

    # Compare the user's vector with every FAQ vector; higher scores mean closer matches.
    similarity_scores = cosine_similarity(
        user_question_vector, faq_question_vectors
    ).flatten()

    # Find the FAQ question with the highest similarity score.
    best_match_index = similarity_scores.argmax()
    best_similarity = similarity_scores[best_match_index]

    # Do not return an unrelated FAQ answer when the best match is too weak.
    if best_similarity < threshold:
        return NO_MATCH_RESPONSE

    # The question and answer are on the same row in the CSV file.
    matched_question = str(faqs.iloc[best_match_index]["question"])
    if _contains_negation(user_question) != _contains_negation(matched_question):
        return NO_MATCH_RESPONSE
    return str(faqs.iloc[best_match_index]["answer"])