import turtle
import tkinter as tk
import random

root = tk.Tk()
root.title("Wordle")

root.geometry("600x800")
root.config(bg="#6aaa64")

title_label = tk.Label(root, text="Wordle", font=("Wingdings", 24, "bold"), fg="white")
title_label.pack(pady=20)

rows, columns = 6,5
labels = []
attempts = 0
words = ["Nerds", "geeky", "pasta", "super", "spout", "drink", "drank", "drunk" ]
target_word = random.choice(words)

grid_frame = tk.Frame(root, bg = "")
grid_frame.pack(pady=10)

for row in range (rows):
    row_labels = []
    for col in range (columns):
        label = tk.Label(grid_frame, width=4, height = 2, bg = "gray", font =("Comic Sans", 18))
        label.grid(row=row, column=col, padx=5, pady=5)
        row_labels.append(label)

guess_entry = tk.Entry(root, font=("Sans-serif", 18), justify="center")
guess_entry.pack(pady=20)

submit_button = tk.Button(root, text="submit guess", font=("Comic Sans", 14), command=lambda: submit_guess())
submit_button.pack(pady=10)

result_label = tk.Label(root, text="BLAH", font=("Comic Sans", 14), fg="white", bg="#000000")
result_label.pack(pady=20)

def submit_guess():
    global attempts
    guess = guess_entry.get().lower()

    if len(guess) != 5:
        result_label.config(text="Please enter a 5 letter word")
        return
    if attempts >= rows:
        result_label.config(text=f"Game Over! out of attempts, the word was: \n{target_word}.")
        return







root.mainloop()