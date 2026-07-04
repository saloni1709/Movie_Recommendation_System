# 🎬 Movie Recommender System Using Machine Learning

A **Content-Based Movie Recommender System** built using **Python, Machine Learning, and Streamlit**. This project recommends movies similar to the user's selected movie by analyzing movie metadata such as **genres, keywords, cast, crew, and overview**.

---

## 🚀 Features

* Recommend top 5 similar movies
* Content-based filtering approach
* Interactive user interface using Streamlit
* Uses cosine similarity for recommendation
* Fast and lightweight recommendation engine

---

## 📌 Project Overview

This project uses the **TMDB 5000 Movies Dataset** and implements a **Content-Based Recommendation System**. The recommendation engine analyzes movie features and suggests movies with similar content.

### The following movie attributes were used:

* Movie Overview
* Genres
* Keywords
* Cast
* Crew (Director)

These features are combined into a single **"tags"** column, transformed into vectors using **CountVectorizer**, and compared using **Cosine Similarity**.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* NLTK
* Streamlit
* Pickle

---

## 🧠 Machine Learning Workflow

1. Load TMDB movie datasets
2. Merge movies and credits datasets
3. Data cleaning and preprocessing
4. Feature engineering
5. Text vectorization using CountVectorizer
6. Text normalization using Porter Stemmer
7. Calculate cosine similarity matrix
8. Build recommendation engine
9. Deploy with Streamlit

---

## 📊 Recommendation Algorithm

The project uses:

* Content-Based Filtering
* Count Vectorization
* Cosine Similarity

The system identifies movies with similar content and recommends the **Top 5 most relevant movies**.

---

## 📸 Application Preview

1. Select a movie from the dropdown.
2. Click on **"Recommend"**.
3. Get top 5 recommended movies instantly.
