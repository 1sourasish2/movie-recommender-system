import streamlit as st
import pickle
import pandas as pd
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="CineMatch AI", page_icon="🎬", layout="wide")

# ---------------- CSS ----------------
st.markdown("""
<style>
html, body {
    background-color: #0e1117;
    font-family: 'Poppins', sans-serif;
}

/* NAVBAR */
.navbar {
    display: flex;
    justify-content: space-between;
    padding: 15px 30px;
    background-color: #111;
    border-radius: 12px;
    margin-bottom: 20px;
}
.nav-title {
    color: #E50914;
    font-size: 26px;
    font-weight: bold;
}

/* TITLE */
.title {
    text-align: center;
    font-size: 3rem;
    color: #E50914;
    font-weight: bold;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(135deg, #E50914, #ff3c00);
    color: white;
    border-radius: 10px;
    padding: 12px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}
.stButton>button:hover {
    transform: scale(1.05);
}

/* CARD */
.card {
    background-color: #1c1f26;
    border-radius: 15px;
    padding: 10px;
    text-align: center;
    transition: 0.3s;
}
.card:hover {
    transform: translateY(-8px);
}

/* FOOTER */
.footer {
    text-align: center;
    padding: 20px;
    color: gray;
    margin-top: 40px;
    border-top: 1px solid #333;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
movies_dict = pickle.load(open('models/movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('models/similarity.pkl', 'rb'))

# ---------------- RECOMMEND FUNCTION (UNCHANGED) ----------------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = []

    for i in movies_list:
        names.append(movies.iloc[i[0]].title)

        # 🔥 BEAUTIFUL STATIC POSTER (NO API NEEDED)
        posters.append("https://via.placeholder.com/300x450/1c1f26/E50914?text=Movie")

    return names, posters

# ---------------- SPLASH SCREEN ----------------
if "loaded" not in st.session_state:
    st.session_state.loaded = False

if not st.session_state.loaded:
    splash = st.empty()
    with splash.container():
        st.markdown('<div class="title">🎬 CineMatch AI</div>', unsafe_allow_html=True)
        st.write("")
        st.write("### Loading cinematic experience...")
        time.sleep(2)
    splash.empty()
    st.session_state.loaded = True

# ---------------- NAVBAR ----------------
st.markdown("""
<div class="navbar">
    <div class="nav-title">CineMatch AI</div>
</div>
""", unsafe_allow_html=True)

# ---------------- MAIN ----------------
st.markdown('<div class="title">Discover Your Next Movie 🍿</div>', unsafe_allow_html=True)

selected_movie = st.selectbox(
    "Search a movie:",
    movies['title'].values,
    index=None,
    placeholder="Start typing..."
)

# ---------------- BUTTON ----------------
if st.button("🚀 Get Recommendations"):
    if selected_movie:
        names, posters = recommend(selected_movie)

        cols = st.columns(5)

        for i in range(5):
            with cols[i]:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.image(posters[i], use_container_width=True)
                st.markdown(f"**{names[i]}**")
                st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please select a movie first!")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    🎬 CineMatch AI • Movie Recommendation System
</div>
""", unsafe_allow_html=True)