from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity 
import pandas as pd 
import numpy as np

data = pd.read_csv('data/places.csv') # load data into data variable 

tidf = TfidfVectorizer() # it creates tfidfvectorizer 

tidf_matrix = tidf.fit_transform(data["tags"]) 

def recommender(user_mood, top_n=5):
    # Normalize input
    user_mood = user_mood.lower().replace("_", " ")

    # Filter by category
    if "work" in user_mood:
        filtered = data[data["category"] == "Cafe"]
    elif "quick bite" in user_mood:
        filtered = data[data["category"] == "FastFood"]
    elif "date" in user_mood or "family" in user_mood:
        # Map to existing categories
        filtered = data[data["category"].isin(["Cafe", "Park"])]
    else:
        filtered = data

    # Fallback if nothing found
    if filtered.empty:
        filtered = data

    # TF-IDF ranking
    tfidf = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    tfidf_matrix = tfidf.fit_transform(filtered["tags"])
    user_vector = tfidf.transform([user_mood])

    similarity = cosine_similarity(user_vector, tfidf_matrix).flatten()
    top_indexes = similarity.argsort()[::-1][:top_n]

    return filtered.iloc[top_indexes][
        ["name", "category", "rating", "address", "latitude", "longitude"]
    ].to_dict(orient="records")



