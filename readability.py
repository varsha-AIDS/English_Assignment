# SMART READABILITY CHECKER

import textstat
import nltk
import matplotlib.pyplot as plt
import pandas as pd

# Download tokenizer (only first time)
nltk.download('punkt')

print("===== SMART READABILITY CHECKER =====")

# Choice
print("\n1. Enter Text")
print("2. Load Text File")

choice = input("Choose option (1 or 2): ")

# Input text
if choice == "1":
    text = input("\nEnter English text:\n")

elif choice == "2":
    filename = input("Enter file name (example sample.txt): ")
    file = open(filename,"r")
    text = file.read()
    file.close()

else:
    print("Invalid choice")
    exit()


# Basic Counts
sentences = nltk.sent_tokenize(text)
words = text.split()

sentence_count = len(sentences)
word_count = len(words)
char_count = len(text)


# Readability Scores
flesch_score = textstat.flesch_reading_ease(text)
grade_level = textstat.flesch_kincaid_grade(text)
fog_index = textstat.gunning_fog(text)
smog = textstat.smog_index(text)


# Display Results

print("\n===== RESULTS =====")

print("Sentences:", sentence_count)
print("Words:", word_count)
print("Characters:", char_count)

print("\nReadability Scores:")

print("Flesch Score =", flesch_score)
print("Grade Level =", grade_level)
print("Fog Index =", fog_index)
print("SMOG Index =", smog)


# Difficulty Level

if flesch_score >= 90:
    level = "Very Easy"
elif flesch_score >= 70:
    level = "Easy"
elif flesch_score >= 50:
    level = "Medium"
elif flesch_score >= 30:
    level = "Hard"
else:
    level = "Very Hard"

print("\nReading Level:", level)


# Data Table

data = {
    "Measure":[
        "Sentences",
        "Words",
        "Characters",
        "Flesch Score",
        "Grade Level",
        "Fog Index",
        "SMOG Index"
    ],

    "Values":[
        sentence_count,
        word_count,
        char_count,
        flesch_score,
        grade_level,
        fog_index,
        smog
    ]
}

table = pd.DataFrame(data)

print("\n===== DATA TABLE =====")
print(table)


# Graph

scores = [flesch_score, grade_level, fog_index, smog]
labels = ["Flesch","Grade","Fog","SMOG"]

plt.bar(labels,scores)

plt.title("Readability Analysis")

plt.show()