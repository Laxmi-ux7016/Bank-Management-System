import json
import random
import string
from pathlib import Path


class Bank:
    database = "database.json"
    data = []

    # Load existing data
    if Path(database).exists():
        with open(database, "r") as fs:
            data = json.loads(fs.read())

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data, indent=4))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=8)
        num = random.choices(string.digits, k=4)

        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)

    def create_user(self):
        info = {
            "name": input("Tell user name: "),
            "age": int(input("Tell user age: ")),
            "email": input("Tell user email: "),
            "account_no": Bank.__accountgenerate(),
            "pin": int(input("Tell user pin (4 digits): ")),
            "balance": 0
        }

        if info["age"] < 12 or len(str(info["pin"])) != 4:
            print("Sorry, cannot create account.")
        else:
            Bank.data.append(info)
            Bank.__update()
            print("Account created successfully!")
            print("Your account number is:", info["account_no"])

    def deposit_money(self):
        accno = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [
            i for i in Bank.data
            if i["account_no"] == accno and i["pin"] == pin
        ]

        if not userdata:
            print("No such user exists.")
        else:
            amount = int(input("Enter amount: "))
            if amount <= 0:
                print("Invalid amount.")
            else:
                userdata[0]["balance"] += amount
                Bank.__update()
                print("Balance added successfully.")

    def withdraw_money(self):
        accno = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [
            i for i in Bank.data
            if i["account_no"] == accno and i["pin"] == pin
        ]

        if not userdata:
            print("No such user exists.")
        else:
            amount = int(input("Enter amount: "))
            if amount > userdata[0]["balance"]:
                print("Insufficient balance.")
            else:
                userdata[0]["balance"] -= amount
                Bank.__update()
                print("Withdrawal successful.")

    def show_details(self):
        accno = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [
            i for i in Bank.data
            if i["account_no"] == accno and i["pin"] == pin
        ]

        if not userdata:
            print("No data found.")
        else:
            for key, value in userdata[0].items():
                print(f"{key} : {value}")

    def update_details(self):
        accno = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [
            i for i in Bank.data
            if i["account_no"] == accno and i["pin"] == pin
        ]

        if not userdata:
            print("No user found.")
            return

        print("You cannot change age, account number, or balance.")

        new_name = input("New name (press Enter to skip): ")
        new_email = input("New email (press Enter to skip): ")
        new_pin = input("New pin (press Enter to skip): ")

        if new_name:
            userdata[0]["name"] = new_name

        if new_email:
            userdata[0]["email"] = new_email

        if new_pin:
            if len(new_pin) == 4:
                userdata[0]["pin"] = int(new_pin)
            else:
                print("PIN must be 4 digits.")

        Bank.__update()
        print("Details updated successfully.")

    def delete_account(self):
        accno = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [
            i for i in Bank.data
            if i["account_no"] == accno and i["pin"] == pin
        ]

        if not userdata:
            print("No such user.")
        else:
            check = input("Are you sure? Press y for yes or n for no: ")

            if check.lower() == "y":
                Bank.data.remove(userdata[0])
                Bank.__update()
                print("Account deleted successfully.")
            else:
                print("Deletion cancelled.")


bank = Bank()

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Details")
    print("5. Update Details")
    print("6. Delete Account")
    print("0. Exit")

    try:
        res = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if res == 1:
        bank.create_user()

    elif res == 2:
        bank.deposit_money()

    elif res == 3:
        bank.withdraw_money()

    elif res == 4:
        bank.show_details()

    elif res == 5:
        bank.update_details()

    elif res == 6:
        bank.delete_account()

    elif res == 0:
        print("Thank you for using Bank Management System.")
        break

    else:
        print("Invalid choice. Try again.")