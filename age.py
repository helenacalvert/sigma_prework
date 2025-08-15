from datetime import datetime


def age_calculator():
    birthday = input("Please give your birthday in the format DD-MM-YYYY.")
    today = datetime.today().strftime('%Y-%m-%d')
    age = int(today[:4]) - int(birthday[-4:])
    if birthday[3:5] > today[5:7]:
        age = age - 1
    elif birthday[3:5] == today[5:7] and birthday[:2] > today[-2:]:
        age = age - 1

    message = f"You are {age} years old."
    return message


print(age_calculator())
