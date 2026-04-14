# 🎬 FlickFusion - Movie Recommendation System

## 🌐 Live Demo

👉 [Click here to view the app 🚀](https://flickfusion-evstpgkjyfzmgnzqvozlc9.streamlit.app)

---

FlickFusion is a content-based movie recommendation system that suggests similar movies based on user selection. It uses Natural Language Processing (NLP) and cosine similarity to provide accurate recommendations.

---

## 🚀 Features

* 🎥 Recommend movies based on similarity
* 🔍 Smart search with partial matching
* 🎨 Clean and interactive UI using Streamlit
* ⚡ Fast recommendations using precomputed similarity matrix
* 🖼️ Movie posters using OMDb API

---

## 🧠 Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn (TF-IDF Vectorizer)
* NLP (stemming, text processing)
* Streamlit (for UI)
* OMDb API (for movie posters)

---

## ⚙️ How It Works

1. Movie data is preprocessed and cleaned
2. Important features like genres, cast, crew, and overview are combined into "tags"
3. Text is vectorized using TF-IDF
4. Cosine similarity is calculated between all movies
5. Top 5 similar movies are recommended

---

## 🖥️ Run Locally

```bash
pip install streamlit
streamlit run app.py
```

---

## 📁 Project Structure

```
FlickFusion/
│
├── app.py
├── movies.pkl
├── similarity.pkl
```

---

## 📌 Future Improvements

* 🎬 Improve UI animations
* ⭐ Add ratings and filters
* 🔍 Advanced search & recommendations

---

## 👩‍💻 Author

Developed by **Ashlesha Mishra**

---

## 💡 Note

This project is built for learning and demonstration purposes and can be extended further for real-world applications.
