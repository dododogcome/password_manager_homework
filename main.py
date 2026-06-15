import json
from tkinter import *
from tkinter import messagebox
import string
import random
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# 密碼隨機生成器
def password_generator():
    password_input.delete(0,END)
    letters = string.ascii_letters
    numbers = string.digits
    punctuation = string.punctuation

    # 密碼 placeholder
    password = []

    # 選6個雖機字幕
    chosen_letters = random.choices(letters, k=6)
    # 選3個雖機數字
    chosen_numbers = random.choices(numbers, k=3)
    # 選2個雖機標點符號
    chosen_punctuation = random.choices(punctuation, k=2)

    # 把隨機的文字加入密碼 placeholder
    for letter in chosen_letters:
        password.append(letter)
    for number in chosen_numbers:
        password.append(number)
    for punctuation in chosen_punctuation:
        password.append(punctuation)

    random.shuffle(password)

    final_password = "".join(password)
    password_input.insert(0,final_password)



# ---------------------------- SAVE PASSWORD ------------------------------- #
def add():
    website_text = website_input.get()
    email_text = email_input.get()
    password_text = password_input.get()
    new_data = {
        website_text: {
            "email": email_text,
            "password":password_text,
        }

    }

    if len(website_text) == 0 or len(password_text) == 0:
        check_empty = messagebox.showinfo(title="Oops", message="Don't leave any field empty ~")
    else:
        try:
            with open("data.json", "r") as d:
                # loading from data.json
                original_data = json.load(d)
        except FileNotFoundError:
            with open("data.json", "w") as d:
                json.dump(new_data, d, indent=4)
        else:
            original_data.update(new_data)
            with open("data.json", "w") as d:
                json.dump(original_data,d,indent=4)

        finally:
            website_input.delete(0, END)
            password_input.delete(0, END)


# ---------------------------- SEARCH FUNCTION ------------------------------- #
def search():
    website_get = website_input.get()

    try:
        with open("data.json") as search_data_file:
            data = json.load(search_data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="File Not Found", message="Data file doesn't exist")

    else:
        if website_get in data:
            email = data[website_get]["email"]
            password = data[website_get]["password"]
            message = messagebox.showinfo(title="Website Existed", message=f"email:{email}\n"
                                                                           f"password:{password}")
        else:
            messagebox.showinfo(title="Website Not Found", message=f"{website_get} is not in the data")




# ---------------------------- UI SETUP ------------------------------- #

# tkinter window
window = Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)

# tkinter canvas
canvas = Canvas(height=200,width=200)
logo_photo = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=logo_photo)
canvas.grid(column=1,row=0)

# First column
website = Label(text="Website:")
website.grid(column=0, row=1)

email = Label(text="Email/Username:")
email.grid(column=0, row=2)

password = Label(text="Password:")
password.grid(column=0,row=3)

# Second column
website_input = Entry(width=22)
website_input.grid(column=1, row=1)
website_input.focus()

email_input = Entry(width=35)
email_input.grid(column=1, row=2, columnspan=2)
email_input.insert(0,"jing@gmail.com")

password_input = Entry(width=22)
password_input.grid(column=1, row=3)

add_button = Button(text="Add",width=35,command=add)
add_button.grid(column=1, row=4, columnspan=2)


# Third column
generate_password = Button(text="Generate",command=password_generator)
generate_password.grid(column=2,row=3)

search_button = Button(text="Search", command=search)
search_button.grid(column=2, row=1)


window.mainloop()


