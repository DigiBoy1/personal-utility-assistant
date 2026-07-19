from datetime import date 
def show():
    print("1 . deadline reminder")
    print("2 . Back to menu")

def dead():
    task = input("Enter your task  :" )
    deadline = input("Enter the deadline  yyyy-mm-dd  :  ")
    today = date.today()
    d1 = deadline.split("-")
    d2 = date(int(d1[0]),int(d1[1]),int(d1[2]))
    d3 = d2-today
    d4= d3.days
    if d4 > 0:
        if d4 <= 3:
            print(f"you only have {d4} days left to complete your task {task}")
        else:
            print(f"you have {d4} days left to complete your task {task}")
    else:
        print(f"your task {task}  deadline has passed away {d4} before")     
       
    
def run():
    while True:
        show()
        c = input("enter your choice  :   ")
        if c == "1":
            dead()
        elif c == "2":
            print("Back to main menu")
            break
        else:
            print("invalid choice please select a valid option shown on screen")