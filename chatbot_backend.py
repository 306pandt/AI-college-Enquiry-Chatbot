
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = pd.read_csv("college_faq.csv")

vectorizer = TfidfVectorizer(stop_words="english")
faq_vectors = vectorizer.fit_transform(faq["question"])

def chatbot_backend(user_question):
    question_vector = vectorizer.transform([user_question])
    similarity = cosine_similarity(question_vector, faq_vectors)
    best_match = np.argmax(similarity)
    score = similarity[0][best_match]

    if score < 0.18:
        return "Sorry, I could not find a suitable answer."

    return faq.iloc[best_match]["answer"]
