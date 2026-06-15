import string
import random

def password_generator():
    letters = string.ascii_letters
    numbers = string.digits
    punctuation = string.punctuation

    password = []

    chosen_letters = random.choices(letters, k=8)
    chosen_numbers = random.choices(numbers, k=5)
    chosen_punctuation = random.choices(punctuation, k=2)

    for letter in chosen_letters:
        password.append(letter)
    for number in chosen_numbers:
        password.append(number)
    for punctuation in chosen_punctuation:
        password.append(punctuation)

    random.shuffle(password)

    final_password = "".join(password)

    return final_password





