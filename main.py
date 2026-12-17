import json
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
hasher = PasswordHasher()

print("[🤖] Welcome to my sample application. I’m glad you’re here \nYou can select number from the options below :")

while True :
    print("[0]==>SignUp\n[1]==>Login")
    user_selectOption = input()
    match user_selectOption:
        case "0":
            print("Welcome to signUp section😎 ")
            user_National_ID = input("Enter your National_ID :\n")
            user_name = input("Enter your Name : \n")
            user_password = input("Enter your Password : \n")
            hashed_password =hasher.hash(user_password)
            try:
                with open("dataBase-user.json", mode="r", encoding="UTF-8") as file:
                    users = json.load(file)
            except FileNotFoundError:
                users = {}

            if user_National_ID in users:
                print(f"[ERROR] User with: {user_National_ID} has been exist")
            else:
                users[user_National_ID] = {
                    "name": user_name,
                    "password": hashed_password,
                    "posts":[]
                }
                with open("dataBase-user.json", mode="w", encoding="UTF-8") as new_user:
                    json.dump(users, new_user, indent=2)
                    print(f"Dear {user_name} your registered is successfully !  ")

        case "1":
            print("welcome to Login Section🫡\nPlease Enter your information")
            logIn_National_ID = input("Enter your National_ID: \n")
            logIn_password = input("Enter your Password: \n")
            try:
                with open("dataBase-user.json", mode="r", encoding="UTF-8") as file:
                    users = json.load(file)
            except FileNotFoundError as error:
                print(f"DataBase has not found.Details : {error} ")
                users = {}

            if logIn_National_ID not in users:
                print(f"[Not Found] {logIn_National_ID} not exist")
            else:
                try:
                    verify_pass =hasher.verify(users[logIn_National_ID]["password"] ,logIn_password)
                    print("Your login successful")
                    user_name = users[logIn_National_ID]["name"]
                    while True :
                        print(f"Dear {user_name} you have three option:")
                        print("[0]==>LogOut\n[1]==>Add NewPost\n[2]==>Show your post\n")
                        user_panel_option = input("Please enter your choose: ")
                        match user_panel_option:
                            case "0":
                                print("Have good time")
                                break
                            case "1":
                                 add_newPost_user = input("please enter your description: \n")
                                 users[logIn_National_ID]["posts"].append(add_newPost_user)
                                 with open("dataBase-user.json" , mode="w" ,encoding="UTF-8") as db_file:
                                     json.dump(users,db_file,indent=2)
                                     print("Post added successfully! ✅\n")
                            case "2":
                                user_post =users[logIn_National_ID]["posts"]
                                if not user_post :
                                    print("you haven't post anything yet🚫")
                                else:
                                    print(f"📃your post is:\n{user_post}👋")
                except VerifyMismatchError :
                    print("UserName or Password Incorrect")



        case _:
            print("[👨🏻‍🦯Are you blind bro?!] enter 0 or 1")







