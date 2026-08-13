import json
import secrets
import string

try:
    with open("accounts.json","r") as file:
        accounts = json.load(file)
except FileNotFoundError:
    accounts = []

while True:
    print("===== PASSWORD MANAGER =====\n")
    print("1. Add account\n2. View account\n3. Search accounts\n4. Genrate pasword\n5. Exit")
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        website = input("Enter Website: ")
        user_name = input("Enter User name: ")
        password_ = input("Enter Password: ")

        account = {
            "website" : website,
            "user name" : user_name,
            "password" : password_
        }
        accounts.append(account)

        with open("accounts.json","w")as file:
            json.dump(accounts,file,indent=4)

        print("\nAccount saved!")

    elif choice == 2:
        
        print(accounts)

    elif choice == 3:
        search_account = input("Enter Website to search: ")
        for account in accounts:
            if account["website"].lower() == search_account.lower():
                print("Account founded!")
                print("website : ", account["website"])
                print("user name : ", account["user name"])
                print("password : ", account["password"])
                break
        else:
            print("Account not founded!")

    elif choice == 4:
        password_len = int(input("Enter password length: "))
        password = ""
        for i in range(password_len):
            characters = string.ascii_letters + string.digits + string.punctuation
            password += secrets.choice(characters)
        print("\nGenerated password: ",password)

    else:
        print("Goodbye!")
        break
