import streamlit as st
import pickle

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
        background-color: rgba(255,255,255,0.1);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 10px;
        font-weight: bold;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        cursor: pointer;
    }

    .movie-card:hover {
        transform: scale(1.1);   /* POP EFFECT 🔥 */
        box-shadow: 0 10px 25px rgba(0,0,0,0.5);
        background-color: rgba(255,255,255,0.2);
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

# -------------------- RECOMMEND FUNCTION --------------------
def recommend(movie):
    movie = movie.lower()
    matches = movies[movies['title'].str.lower().str.contains(movie)]
    
    if matches.empty:
        return ["Movie not found ❌"]
    
    index = matches.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended = []
    for i in distances[1:6]:
        recommended.append(movies.iloc[i[0]].title)
    
    return recommended

# -------------------- CENTERED SELECTBOX --------------------
col1, col2, col3 = st.columns([1,2,1])

with col2:
    movie_list = movies['title'].values
    selected_movie = st.selectbox("🎥 Select a movie", movie_list)

# -------------------- BUTTON --------------------
st.markdown("###")

if st.button("✨ Recommend"):
    results = recommend(selected_movie)

    st.markdown("## 🎯 Top Recommendations")
    
    cols = st.columns(5)

    for i in range(len(results)):
        with cols[i]:
            st.markdown(
                f"<div class='movie-card'>{results[i]}</div>",
                unsafe_allow_html=True
            )