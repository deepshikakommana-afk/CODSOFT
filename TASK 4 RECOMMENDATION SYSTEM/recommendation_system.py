import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =========================
# LOAD DATASET
# =========================

movies = pd.read_csv("movies.csv")

# =========================
# CONVERT TEXT TO VECTORS
# =========================

cv = CountVectorizer()

matrix = cv.fit_transform(movies["genre"])

# =========================
# CALCULATE SIMILARITY
# =========================

similarity = cosine_similarity(matrix)

# =========================
# RECOMMEND FUNCTION
# =========================

def recommend(movie_name):

    movie_name = movie_name.lower()

    all_titles = movies["title"].str.lower().tolist()

    if movie_name not in all_titles:
        return ["Movie not found."]

    movie_index = all_titles.index(movie_name)

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in movie_list[1:6]:

        recommendations.append(
            movies.iloc[i[0]].title
        )

    return recommendations

# =========================
# BUTTON FUNCTION
# =========================

def show_recommendations():

    movie = movie_entry.get()

    if movie.strip() == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a movie name."
        )
        return

    result = recommend(movie)

    result_text.delete(1.0, tk.END)

    result_text.insert(
        tk.END,
        "Recommended Movies:\n\n"
    )

    for item in result:
        result_text.insert(tk.END, "• " + item + "\n")

# =========================
# MAIN WINDOW
# =========================

window = tk.Tk()

window.title("AI Recommendation System")

window.geometry("800x650")

window.configure(bg="#1e1e1e")

# =========================
# TITLE
# =========================

title = tk.Label(
    window,
    text="Movie Recommendation System",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# =========================
# INSTRUCTION
# =========================

instruction = tk.Label(
    window,
    text="Enter a movie name:",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)

instruction.pack()

# =========================
# INPUT BOX
# =========================

movie_entry = tk.Entry(
    window,
    width=40,
    font=("Arial", 16)
)

movie_entry.pack(pady=10)

# =========================
# BUTTON
# =========================

recommend_button = tk.Button(
    window,
    text="Get Recommendations",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=show_recommendations
)

recommend_button.pack(pady=10)

# =========================
# RESULT AREA
# =========================

result_text = tk.Text(
    window,
    width=50,
    height=15,
    font=("Arial", 14),
    bg="#2d2d2d",
    fg="#00ffcc"
)

result_text.pack(pady=20)

# =========================
# EXIT BUTTON
# =========================

exit_button = tk.Button(
    window,
    text="Exit",
    font=("Arial", 14, "bold"),
    bg="red",
    fg="white",
    padx=10,
    pady=5,
    command=window.destroy
)

exit_button.pack(pady=10)

# =========================
# RUN APPLICATION
# =========================

window.mainloop()