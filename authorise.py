import os

USERS_FILE = "users.txt"

if not os.path.exists(USERS_FILE):
    open(USERS_FILE, 'w').close()


def register():
    print("\nРЕГИСТРАЦИЯ")
    login = input("Логин: ")

    with open(USERS_FILE, 'r') as f:
        for line in f:
            if line.split('|')[0] == login:
                print("Логин занят!")
                return

    password = input("Пароль: ")
    if len(password) < 3:
        print("Слишком короткий пароль!")
        return

    with open(USERS_FILE, 'a') as f:
        f.write(f"{login}|{password}\n")
    print("Успешно!")


def login():
    print("\nВХОД")
    login = input("Логин: ")
    password = input("Пароль: ")

    with open(USERS_FILE, 'r') as f:
        for line in f:
            l, p = line.strip().split('|')
            if l == login and p == password:
                print(f"Привет, {login}!")
                return True

    print("Ошибка!")
    return False


while True:
    print("\n1 - Вход\n2 - Регистрация\n3 - Выход")
    choice = input("> ")

    if choice == '1':
        if login():
            break
    elif choice == '2':
        register()
    elif choice == '3':
        break
    else:
        print("Неверно!")