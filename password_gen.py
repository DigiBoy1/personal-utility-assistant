import random as r
def pass_gen():
    char = "qwertyuiopasdfghjklzxcvbnm234567890@#$%^&*.,'"
    pas = ""
    for i in range(6):
        pas += r.choice(char)
    print(f"your passsword is :  {pas}")

def otp():
    char = "1234567890"
    ot = "" 
    for i in range (4):
        ot +=r.choice(char)       
    print(f"your OTP is :  {ot}")

def show_menu():
    print(" 1 . Password generator")
    print("2 . OTP generator")
    print("3 . Back to menu")

def run():
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        if choice =="1":
            pass_gen()
        elif choice =="2":
            otp()
        elif choice =="3":
            print("Back to menu")
            break
        else:
            print("invalid choice please select a valid option shown on screen")