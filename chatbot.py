import tkinter as tk
from tkinter import scrolledtext

def send_message():
    text = entry.get()

    chat_window.insert(tk.END, "You: " + text + "\n")
    chat_window.insert(tk.END, "Bot: Hello, I received your message!\n\n")

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Test Chatbot")
root.geometry("600x400")

chat_window = scrolledtext.ScrolledText(root)
chat_window.pack(fill=tk.BOTH, expand=True)

entry = tk.Entry(root)
entry.pack(fill=tk.X)

button = tk.Button(root, text="Send", command=send_message)
button.pack()

root.mainloop()