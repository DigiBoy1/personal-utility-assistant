import re
import json
def load_data():
    try:
        with open("contacts.json","r")as f:
            return json.load(f)
    except FileNotFoundError:
        return{}
    
def save_contacts():
    with open("contacts.json","w") as f:
        json.dump(contact,f,indent=4)
                   
contact = load_data()


# contact = defaultdict(list)
def show_menu():
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all contacts")
    print("5. Back to main menu")
def add_con():
    name = input("Enter name :")
    phone = input("Enter phone number  : " )
    while not re.match(r"^\d{10}$", phone):
        print(f"invalid number {phone} enter valid number: Try again")
        phone = input("Enter phone number")
    email = input("Enter email  :  ")
    while not re.match(r"^\w+@\w+\.\w+$", email):
        print(f"invalid mail {email} : Try again")
        email = input("Enter email  ")
    contact[name] = {
         "phone": phone , 
         "email": email
         }
    save_contacts()
    print(f"contact {name} added successfully")
        
def search():
    nam = input("Enter name :  ")
    if nam in contact:
        print(contact.get(nam))
    else:
        print("Not found")
def delete():
    nam = input("Enter name  :  ")
    if nam in contact:
        contact.pop(nam)
        save_contacts()
        print(f"contact {nam } deleted successfully")
    else:
        print("Contact not found ")
def show_all():
    for name,details in contact.items():
        print(f"Name : {name} , {details}")
            
def run():
    while True:
        show_menu()
        c = input("Enter your choice  :  ")
        if c == "1":
            add_con()
            print((contact))
        elif c == "2":
            search()
        elif c == "3":
            delete()
        elif c == "4":
            show_all()
        elif c  == "5":
            print("Back to main menu")
            break
        else:
            print("Invalid choice")
            
