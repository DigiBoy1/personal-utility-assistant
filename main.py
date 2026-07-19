import contact_book
import password_gen
import finance_cal
import task_remind
import contact_analy
def show_menu():
    print("1 = Contact book")
    print("2 = Finance calculator")
    print("3 = Contact analysis")
    print("4 = Password generator")
    print("5 = Task reminder") 
    print("6 = Exit")
while True:
    show_menu()
    choice = (input("Enter your choice :  "))
    if choice == "1":
        contact_book.run()
    elif choice == "2":
         finance_cal.run()
    elif choice == "3"  :
        contact_analy.analys()
    elif choice == "4":
        password_gen.run()
    elif choice == "5":
        task_remind.run()
    elif choice == "6":
        print("Exited")
        break
    else:
        print("invalid choice please select a valid option shown on screen")
        
     