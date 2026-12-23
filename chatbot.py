from pathlib import Path
import re
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
FAQ_FILE = Path(__file__).with_name("faqs.csv")
NO_MATCH_RESPONSE = "Sorry, I couldn't find a suitable answer."
NEGATION_WORDS = {"not", "no", "nor", "never", "neither", "without"}
STOP_WORDS = sorted(ENGLISH_STOP_WORDS - NEGATION_WORDS)

faqs = pd.read_csv(FAQ_FILE)
vectorizer = TfidfVectorizer(stop_words=STOP_WORDS)
faq_question_vectors = vectorizer.fit_transform(faqs["question"].fillna("").astype(str))


def _contains_negation(text: str) -> bool:
    """Check for explicit negation even when it is followed by punctuation."""
    words = re.findall(r"\b[a-z]+\b", text.lower())
    return any(word in NEGATION_WORDS for word in words)

def get_response(user_question: str, threshold: float = 0.2) -> str:
    """Return the answer for the closest FAQ, or a fallback if it is too dissimilar."""
   
    user_question_vector = vectorizer.transform([user_question])

    similarity_scores = cosine_similarity(
        user_question_vector, faq_question_vectors
    ).flatten()

    
    best_match_index = similarity_scores.argmax()
    best_similarity = similarity_scores[best_match_index] 

   
    if best_similarity < threshold:
        return NO_MATCH_RESPONSE

   
    matched_question = str(faqs.iloc[best_match_index]["question"])
    if _contains_negation(user_question) != _contains_negation(matched_question):
        return NO_MATCH_RESPONSE
    return str(faqs.iloc[best_match_index]["answer"]) 