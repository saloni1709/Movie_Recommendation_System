import streamlit as st
import pickle
import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load data
movies = pickle.load(open(os.path.join(BASE_DIR, "movies_list.pkl"), "rb"))
similarity = pickle.load(open(os.path.join(BASE_DIR, "similarity.pkl"), "rb"))


# Recommendation function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    recommended_movies = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    movie_names = []

    for i in recommended_movies:
        movie_names.append(movies.iloc[i[0]]['title'])

    return movie_names


# Streamlit UI
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies:")

    for idx, movie in enumerate(recommendations, 1):
        st.write(f"{idx}. {movie}")