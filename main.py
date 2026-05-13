from tkinter import *

# Create window
root = Tk()
root.title("Popup Message")
root.geometry("300x200")

# Function
def show_message():
    name = entry.get()

    if name == "":
        message_label.config(text="Please enter your name", fg="red")
    else:
        message_label.config(text=f"Welcome, {name}!", fg="green")

# Title
title = Label(root, text="Hello Sambulo 👋", font=("Arial", 16))
title.pack(pady=10)

# Input
entry = Entry(root, width=25)
entry.pack(pady=10)

# Button
button = Button(root, text="Submit", command=show_message)
button.pack(pady=10)

# Message Label
message_label = Label(root, text="", font=("Arial", 12))
message_label.pack(pady=10)

# Run app
root.mainloop()