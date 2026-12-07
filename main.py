import json
print("Welcome . Please Enter your data :D ")
user_National_ID =input("Enter your National_ID :\n")
user_name =input("Enter your Name : \n")
user_password = input("Enter your Password : \n")
try:
    with open("dataBase-user.json" , mode="r" ,encoding="UTF-8") as file :
        users= json.load(file)
except FileNotFoundError:
    users={}

if user_National_ID in users :
    print(f"[ERROR] User with: {user_National_ID} has been exist")
else:
    users[user_National_ID] = {
        "name" : user_name ,
        "password" : user_password ,
        "posts" : []
    }
    with open("dataBase-user.json" , mode="w" ,encoding="UTF-8") as new_user :
        json.dump(users, new_user , indent=2)
        print(f"Dear {user_name} your registered is successfully !  ")

