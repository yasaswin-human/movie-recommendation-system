import streamlit as st
import pickle

movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

st.title("🎬 Movie Recommender")

selected_movie = st.selectbox("Choose a movie", movies['title'])

def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = similarity[idx]

    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    rec = []
    for i in movie_list:
        rec.append(movies.iloc[i[0]].title)
    return rec

if st.button("Recommend"):
    for m in recommend(selected_movie):
        st.write(m)