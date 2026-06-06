import json
import random
import string
from pathlib import Path

class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        with open(database) as fs:
            data = json.loads(fs.read())

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))

    @ classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k = 8)
        num = random.choices(string.digits, k = 4)

        acc = alpha + num 
        random.shuffle(acc)
        return "".join(acc)


    def create_user(self):
        info = {
            "name":input("User name : "),
            "age":int(input("User age : ")),
            "Email":input("User Email : " ),
            "mobile":input("User Mobile no. : "),
            "Account no.": Bank.__accountgenerate(),
            "pin":int(input("Create your pin : ")),
            "balance":0
        }

        if info['age'] < 12 or len(str(info['pin'])) != 4:
            print("Error ! Account can't be created.")

        else:
            Bank.data.append(info)
            Bank.__update()

    def deposite_money(self):
        acc_no = input("Tell your account number :-")
        pin = int(input("Tell your pin :-"))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:                   # if userdata is empty it gives False
            print("Sorry no such user exist")
        else:
            amount = int(input("Money :-"))
            userdata[0]['balance'] += amount
            Bank.__update()
            print("Balance added sucessfully!")

    def withdraw_money(self):
        acc_no = input("Tell your account number :-")
        pin = int(input("Tell your pin :-"))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:
            print("Sorry no such user exist")
        else:
            amount = int(input("Money :-"))
            if amount > userdata[0]["balance"]:
                print("Insufficient balance")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrawed sucessfully!")
    
    def show_details(self):
        acc_no = input("Tell your account number :-")
        pin = int(input("Tell your pin :-"))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]
        if not userdata:
            print("No userdata found !")
        else:
            for i in userdata[0]:
                print(f"{i} - {userdata[0][i]}")

    def update_details(self):
        acc_no = input("Tell your account number :-")
        pin = int(input("Tell your pin :-"))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if not userdata:
            print("No userdata found !")
        else:
            print("you cannot change bank balance, account number and age")

            newdata = {
                "name": input("Tell your new name or press enter to skip"),
                "Email": input("Tell your new mail or press enter to skip"),
                "pin": input("Tell your new pin or press enter to skip")
            }

            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['Email'] == "":
                newdata['Email'] = userdata[0]['Email']
            if newdata['pin'] == "":
                newdata['pin'] = str(userdata[0]['pin'])

            for i in userdata[0]:
                if i in newdata:
                    userdata[0][i] = newdata[i]
                if i == "pin":
                    userdata[0][i] = int(newdata[i])

            Bank.__update()

    def delete_account():
        acc_no = input("Tell your account number :-")
        pin = int(input("Tell your pin :-"))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if not userdata:
            print("No userdata found !")
        else:
            print("Are you sure you want to delete user data ")
            check = input("Press y (yes) or n (No) :")
            if check == "y":
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)

                bank.__update()




bank = Bank()

while True:
    
    print("Press 1 for creating an account")
    print("Press 2 for depositing money")
    print("Press 3 for withdrawing money")
    print("Press 4 for details of a user")
    print("Press 5 for updating users details")
    print("Press 6 for deleting user")
    print("Press 0 for exit")

    res = int(input("Tell your response : "))


    if res == 1:
        bank.create_user()

    elif res == 2:
        bank.deposite_money()

    elif res == 3:
        bank.withdraw_money()

    elif res == 4:
        bank.show_details()

    elif res == 5:
        bank.update_details()

    elif res == 6:
        bank.delete_account()

    elif res == 0:
        break

    else:
        print("Invalid input try again !")