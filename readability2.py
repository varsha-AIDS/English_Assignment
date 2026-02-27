# SMART READABILITY CHECKER - GUI VERSION

import tkinter as tk
from tkinter import filedialog
import textstat
import nltk
import matplotlib.pyplot as plt
import pandas as pd

# Download tokenizer (first time only)
nltk.download('punkt')

# Create Window
window = tk.Tk()
window.title("SMART READABILITY CHECKER")
window.geometry("800x600")
window.config(bg="white")


# -------- TITLE --------

title = tk.Label(window,
                 text="SMART READABILITY CHECKER",
                 font=("Arial",20,"bold"),
                 bg="white")

title.pack(pady=10)


# -------- TEXT INPUT --------

label = tk.Label(window,
                 text="Enter English Text:",
                 font=("Arial",12),
                 bg="white")

label.pack()

text_box = tk.Text(window,
                   height=10,
                   width=70)

text_box.pack(pady=10)


# -------- LOAD FILE FUNCTION --------

def load_file():

    file = filedialog.askopenfile(mode='r')

    if file:
        content = file.read()
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, content)



# -------- ANALYZE FUNCTION --------

def analyze():

    text = text_box.get(1.0, tk.END)

    sentences = nltk.sent_tokenize(text)
    words = text.split()

    sentence_count = len(sentences)
    word_count = len(words)
    char_count = len(text)


    flesch = textstat.flesch_reading_ease(text)
    grade = textstat.flesch_kincaid_grade(text)
    fog = textstat.gunning_fog(text)
    smog = textstat.smog_index(text)


    # Difficulty Level

    if flesch >= 90:
        level = "Very Easy"
    elif flesch >= 70:
        level = "Easy"
    elif flesch >= 50:
        level = "Medium"
    elif flesch >= 30:
        level = "Hard"
    else:
        level = "Very Hard"


    result_text = f"""

RESULTS

Sentences : {sentence_count}
Words : {word_count}
Characters : {char_count}

Flesch Score : {round(flesch,2)}
Grade Level : {round(grade,2)}
Fog Index : {round(fog,2)}
SMOG Index : {round(smog,2)}

Reading Level : {level}

"""


    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, result_text)


    global scores

    scores = [flesch, grade, fog, smog]


# -------- GRAPH FUNCTION --------

def show_graph():

    labels = ["Flesch","Grade","Fog","SMOG"]

    plt.bar(labels, scores)

    plt.title("Readability Analysis")

    plt.show()



# -------- BUTTONS --------

frame = tk.Frame(window,bg="white")
frame.pack()

load_btn = tk.Button(frame,
                     text="Load File",
                     font=("Arial",12),
                     command=load_file)

load_btn.grid(row=0,column=0,padx=10)


analyze_btn = tk.Button(frame,
                        text="Analyze Text",
                        font=("Arial",12),
                        command=analyze)

analyze_btn.grid(row=0,column=1,padx=10)


graph_btn = tk.Button(frame,
                      text="Show Graph",
                      font=("Arial",12),
                      command=show_graph)

graph_btn.grid(row=0,column=2,padx=10)



# -------- RESULT BOX --------

result_label = tk.Label(window,
                        text="Results:",
                        font=("Arial",12),
                        bg="white")

result_label.pack(pady=5)

result_box = tk.Text(window,
                     height=12,
                     width=70)

result_box.pack()


# Run Window
window.mainloop()