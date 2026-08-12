d  # ----------------------------------------- Modules -----------------------------------------------------#
from random import choice, randint, shuffle
from tkinter import messagebox
from tkinter import *
import os
import json

# ----------------------------------------- constance -----------------------------------------------------#

YELLOW = "#f7f5dd"
PINK = "#e2979c"
WHITE = "#FFFFFF"
FONT_NAME = "Courier"


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_genereator():
    cap_char = [
        "A",
        "B",
        "C",
        "D",
        "E",
        "G",
        "H",
        "I",
        "J",
        "K",
        "L",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "R",
        "S",
        "T",
        "U",
        "V",
        "W",
        "X",
        "Y",
        "Z",
    ]

    small_char = [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "j",
        "k",
        "l",
        "m",
        "n",
        "o",
        "p",
        "q",
        "r",
        "s",
        "t",
        "u",
        "v",
        "w",
        "x",
        "y",
        "z",
    ]

    numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    symb = ["!", "@", "#", "$", "%", "&", "*"]
    final = []
    for _ in range(1):
        final += choice(numbers)
    for _ in range(1):
        final += choice(cap_char)
    for _ in range(4):
        final += choice(small_char)

    for _ in range(1):
        final.append(choice(symb))
    shuffle(final)
    password = "".join(final)
    password_output.delete(0, END)
    password_output.insert(0, password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def data_storage():
    website = website_input.get()
    email = email_input.get()
    password = password_output.get()
    new_data = {website: {"Email": email, "Password": password}}
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(
            title="Oops", message="please make sure you havent left any field empty."
        )
    else:
        try:
            with open("data.json", "r") as data_file:
                # reading the old data
                data = json.load(data_file)

        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            # updating the old data with new data
            data.update(new_data)
            with open("data.json", "w") as data_file:
                # saving the new data to data file
                json.dump(data, data_file, indent=4)
        finally:
            website_input.delete(0, END)
            password_output.delete(0, END)


# --------------------------------fetch_password---------------------------------------- #


def fetch_password():
    website = website_input.get()
    email = email_input.get()
    if len(website) == 0:
        messagebox.showinfo(
            title="Oops",
            message="please make sure you havent left Website field empty.",
        )
    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
        # print(data)
    except FileNotFoundError:
        messagebox.showinfo(title="Notfound", message=f"Data file not found")
    else:
        if website in data:
            email = data[website]["Email"]
            password = data[website]["Password"]
            messagebox.showinfo(
                title=website, message=f"Email: {email}\npassword: {password}"
            )
        else:
            messagebox.showinfo(title="Notfound", message=f"{website} Not Found")

    # print(email_out)
    # password_output.insert(0, pass_out)


# ---------------------------- UI SETUP ------------------------------- #


base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "logo.png")

windows = Tk()
windows.title("Password Manager")
windows.minsize(width=600, height=500)
windows.config(bg=WHITE)
windows.config(padx=50, pady=50)
canvas = Canvas(width=200, height=200, bg=WHITE, highlightthickness=0, bd=0)
image_file = PhotoImage(file=file_path)
canvas.create_image(100, 100, image=image_file)
canvas.grid(column=1, row=0)


website = Label(text=" website", fg="black", bg=WHITE, font=(FONT_NAME, 20, "bold"))
website.grid(column=0, row=1)

website_input = Entry(width=30)
website_input.grid(row=1, column=1, columnspan=2)
website_input.focus()

email = Label(text="Email/Username", fg="black", bg=WHITE, font=(FONT_NAME, 20, "bold"))
email.grid(column=0, row=2)

email_input = Entry(width=30)
email_input.grid(row=2, column=1, columnspan=2)
email_input.insert(0, "nandhithaarun@gmail.com")

password = Label(text="Password", fg="black", bg=WHITE, font=(FONT_NAME, 20, "bold"))
password.grid(column=0, row=3)

password_output = Entry(width=30)
password_output.grid(row=3, column=1)

password_button = Button(text="Generate password", command=password_genereator)
password_button.grid(column=3, row=3)

add = Button(text="Save password", command=data_storage)
add.grid(column=1, row=4)


fetch = Button(text="Search", command=fetch_password)
fetch.grid(column=3, row=1)

windows.mainloop()
