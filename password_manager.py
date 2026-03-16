from cryptography.fernet import Fernet

def load_key():
    with open("key.key", "rb") as file:
        key = file.read()
    return key

key = load_key()
master_pwd = input("What is the master password? ")

fer = Fernet(key)

def view():
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("user:", user, "password:", fer.decrypt(passw.encode()).decode())

def add():
    name = input("User account name: ")
    pwd = input("Password: ")

    with open("password.txt", "a") as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

while True:
    mode = input("Add or View password (view/add)? Press q to quit: ").lower()

    if mode == "q":
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode")