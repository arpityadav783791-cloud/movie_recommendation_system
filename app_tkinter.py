import tkinter as tk
from tkinter import ttk
import pickle
import pandas as pd
import os
import sys

# -------- PATH FIX (works for .py + .exe) --------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

# -------- LOAD DATA SAFELY --------
try:
    movies_dict = pickle.load(open(resource_path('movie_dict.pkl'), 'rb'))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open(resource_path('similarity.pkl'), 'rb'))
except Exception as e:
    print("Error loading files:", e)
    exit()

# -------- VALIDATE DATA --------
if 'title' not in movies.columns:
    print("Error: 'title' column missing in dataset")
    exit()

movies['title'] = movies['title'].astype(str).str.strip()

# -------- RECOMMEND FUNCTION --------
def recommend(movie):
    try:
        if movie not in movies['title'].values:
            return ["Movie not found"]

        movie_index = movies[movies['title'] == movie].index

        if len(movie_index) == 0:
            return ["Movie not found"]

        movie_index = movie_index[0]

        if movie_index >= len(similarity):
            return ["Data mismatch error"]

        distances = similarity[movie_index]

        movies_list = sorted(
            list(enumerate(distances)),
            reverse=True,
            key=lambda x: x[1]
        )[1:6]

        recommended_movies = []

        for i in movies_list:
            idx = i[0]

            if idx < len(movies):
                recommended_movies.append(movies.iloc[idx].title)

        if not recommended_movies:
            return ["No recommendations found"]

        return recommended_movies

    except Exception as e:
        print("Recommendation error:", e)
        return ["Error generating recommendations"]

# -------- UI --------
root = tk.Tk()
root.title("Movie Recommender System")
root.geometry("520x520")

tk.Label(root, text="Movie Recommender System", font=("Arial", 16, "bold")).pack(pady=10)

# -------- DROPDOWN --------
movie_list = sorted(movies['title'].values)

movie_var = tk.StringVar()
movie_dropdown = ttk.Combobox(root, textvariable=movie_var, values=movie_list, width=55)
movie_dropdown.pack(pady=10)

# -------- SEARCH FILTER --------
def on_keyrelease(event):
    try:
        value = movie_var.get().lower().strip()

        if value == '':
            data = movie_list
        else:
            data = [item for item in movie_list if value in item.lower()]

        movie_dropdown['values'] = data

        if data:
            movie_dropdown.event_generate('<Down>')
    except:
        pass

movie_dropdown.bind('<KeyRelease>', on_keyrelease)

# -------- RESULT AREA --------
result_box = tk.Text(root, height=12, width=60)
result_box.pack(pady=10)

# -------- BUTTON --------
def show_recommendations():
    try:
        selected_movie = movie_var.get().strip()

        result_box.delete(1.0, tk.END)

        if not selected_movie:
            result_box.insert(tk.END, "⚠️ Please select a movie")
            return

        recommendations = recommend(selected_movie)

        for i, movie in enumerate(recommendations, 1):
            result_box.insert(tk.END, f"{i}. {movie}\n")

    except Exception as e:
        print("UI error:", e)
        result_box.insert(tk.END, "❌ Unexpected error occurred")

tk.Button(root, text="Recommend", command=show_recommendations).pack(pady=10)

root.mainloop()