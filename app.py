import pickle
import streamlit as st
import requests

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="FlickFusion", page_icon="🎬", layout="wide")

# -------------------- CUSTOM CSS --------------------
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to right, #141e30, #243b55);
        color: white;
    }

    h1 {
        text-align: center;
        color: #00c6ff;
        font-size: 60px;
    }

    h3 {
        text-align: center;
        color: #ffffff;
    }

    .stButton>button {
        background-color: #00c6ff;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 18px;
        font-weight: bold;
        transition: 0.3s;
    }

    .stButton>button:hover {
        background-color: #0072ff;
    }

    .movie-card {
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    .movie-card:hover {
        transform: scale(1.1);
        box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    }
    </style>
""", unsafe_allow_html=True)

# -------------------- TITLE --------------------
st.markdown("<h1>🎬 FlickFusion</h1>", unsafe_allow_html=True)
st.markdown("<h3>Discover movies you'll love 🍿✨</h3>", unsafe_allow_html=True)
st.markdown("---")

# -------------------- LOAD DATA --------------------
movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

# -------------------- OMDb POSTER FUNCTION --------------------
def fetch_poster(title):
    url = f"http://www.omdbapi.com/?t={title}&apikey=b643c478"
    data = requests.get(url).json()

    if data['Response'] == 'True' and data['Poster'] != "N/A":
        return data['Poster']
    else:
        return "https://via.placeholder.com/300x450?text=No+Image"

# -------------------- RECOMMEND FUNCTION --------------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    names = []
    posters = []

    for i in distances[1:6]:
        movie_title = movies.iloc[i[0]].title
        names.append(movie_title)
        posters.append(fetch_poster(movie_title))

    return names, posters

# -------------------- UI --------------------
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "🎥 Select a movie",
    movie_list
)

# -------------------- BUTTON --------------------
if st.button("✨ Recommend"):
    names, posters = recommend(selected_movie)

    st.markdown("## 🎯 Top Recommendations")

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)
            st.image(posters[i])
            st.markdown(f"**{names[i]}**")
            st.markdown("</div>", unsafe_allow_html=True)