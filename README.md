# FAQ Chatbot Using NLP

## Overview

This project is an NLP-based FAQ Chatbot developed using Python. The chatbot answers user questions by matching them with the most relevant Frequently Asked Questions (FAQs) stored in a dataset. It uses text preprocessing, TF-IDF vectorization, and Cosine Similarity to identify the best matching question and return the corresponding answer.

## Features

* FAQ-based question answering
* Text preprocessing using NLP techniques
* TF-IDF vectorization
* Cosine Similarity matching
* Interactive GUI using Tkinter
* Easy-to-customize FAQ dataset

## Technologies Used

* Python
* Pandas
* NLTK
* Scikit-Learn
* Tkinter

## Project Structure

```text
FAQ_CHATBOT/
│
├── chatbot.py
├── gui_chatbot.py
├── faqs.csv
├── requirements.txt
└── README.md
```

## How It Works

1. Load FAQ questions and answers from a CSV file.
2. Preprocess the text by converting it to lowercase and removing punctuation.
3. Convert questions into TF-IDF vectors.
4. Compare the user's question with stored FAQs using Cosine Similarity.
5. Return the answer of the most similar question.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/FAQ-Chatbot-NLP.git
```

Navigate to the project directory:

```bash
cd FAQ-Chatbot-NLP
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the GUI application:

```bash
python gui_chatbot.py
```

## Example

**User:** What is AI?

**Bot:** AI stands for Artificial Intelligence.

**User:** What is Python?

**Bot:** Python is a programming language.

## Future Improvements

* Voice-based interaction
* Web-based interface using Flask
* Intent classification
* Integration with AI language models

## Author

Bhuvana Sai

## Internship Task

Task 2: Chatbot for FAQs

Developed as part of an AI/ML Internship project.
