from databaseConnectionSequence import db
from database_helpers import login_verification,add_userlogin,existing_username,return_userid,retrieve_inventory_by_userid
import maskpass
def login():
    invalid_input= True
    while invalid_input:
        invalid_input= False
        existing_user = input("Existing user?(y/n)").strip().lower()
        #Existing user branch
        if existing_user == "y":

            username = str(input("Username:"))
            password = str(maskpass.advpass(prompt = "Password:"))

            result = login_verification(username,password)

            if result == 0:
                print(f"Login Successful welcome back {username}")
                return return_userid(username)
            elif result == 1:
                print(f"Password Incorrect")
                return None
            elif result == 2:
                print(f"User doesn't exist")
                return None
        #New user branch
        elif existing_user == "n":
            flag = True
            while flag:
                username = input("Specify username:")
                result = existing_username(username)
                if result == 1:
                    print("Username is taken, please choose another.")
                else:
                    flag = False

            flag2 = True
            while flag2:
                password = str(input("Specify password:"))
                password2 = str(input("Retype password:"))
                if password == password2:
                    name = str(input("Lastly, specify a name for the account:"))
                    add_userlogin(name,username,password)
                    flag2 = False
                else:
                    print("Passwords didn't match please try again")
            return return_userid(username)
        else:
            invalid_input = True

if __name__ == "__main__":
    userid = login()
    result = retrieve_inventory_by_userid(userid)
    print(result)
    