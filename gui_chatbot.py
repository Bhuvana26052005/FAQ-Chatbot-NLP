import pandas as pd
import string
import tkinter as tk
from tkinter import scrolledtext

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ dataset
data = pd.read_csv("faqs.csv")

questions = data["Question"]
answers = data["Answer"]

# Text preprocessing
def preprocess(text):
    text = str(text).lower()

    # Remove punctuation
    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    # Split words
    words = text.split()

    return " ".join(words)

# Process FAQ questions
processed_questions = questions.apply(preprocess)

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(
    processed_questions
)

# Chatbot Function
def chatbot(user_query):

    query = preprocess(user_query)

    query_vector = vectorizer.transform([query])

    similarity = cosine_similarity(
        query_vector,
        faq_vectors
    )

    best_match = similarity.argmax()

    score = similarity[0][best_match]

    print("Similarity Score:", score)

    if score > 0:
        return answers.iloc[best_match]

    return "Sorry, I don't know the answer."

# Send Button Function
def send_message():

    user_text = entry.get().strip()

    if user_text == "":
        return

    # Show user message
    chat_window.insert(
        tk.END,
        "You: " + user_text + "\n"
    )

    # Get chatbot response
    response = chatbot(user_text)

    # Show bot response
    chat_window.insert(
        tk.END,
        "Bot: " + str(response) + "\n\n"
    )

    # Auto-scroll
    chat_window.see(tk.END)

    # Clear input box
    entry.delete(0, tk.END)

# GUI Window
root = tk.Tk()

root.title("FAQ Chatbot")
root.geometry("700x500")

# Chat Area
chat_window = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12)
)

chat_window.pack(
    padx=10,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(fill=tk.X, padx=10, pady=5)

# Entry Box
entry = tk.Entry(
    input_frame,
    font=("Arial", 12)
)

entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0, 5)
)

# Send Button
send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message
)

send_button.pack(side=tk.RIGHT)

# Welcome Message
chat_window.insert(
    tk.END,
    "Bot: Hello! Ask me a question.\n\n"
)

root.mainloop()