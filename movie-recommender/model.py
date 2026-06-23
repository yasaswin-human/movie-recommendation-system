import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

df = pd.read_csv("movies.csv")

df['content'] = df['genres'] + " " + df['overview']

vectorizer = TfidfVectorizer(stop_words='english')
matrix = vectorizer.fit_transform(df['content'])

similarity = cosine_similarity(matrix)

pickle.dump(df, open("movies.pkl", "wb"))
pickle.dump(similarity, open("similarity.pkl", "wb"))