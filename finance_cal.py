import math as m
def show_menu():
    print("1 . discount calculator")
    print("2 . Circle area calculator ") 
    print("3 . Distance calculator")
    print("4 . Back to menu")

def discount():
    price = float(input("Enter the price of the product  :  "))
    disc = float(input("Enteer the discount percentage  :  "))
    dis = price - (price * disc/100)    
    print(f"THE price after discount  {round(dis,2)}")

def circle():
    radi = float(input("Enter the radius of the circle  :  "))
    area = m.pi * (radi **2)
    print(f" Area of the circcle is  :  {round(area,2)} ")

def dist():
    x1 = float(input("Enter the value of x1  : "))
    x2 = float(input("Enter the value of x2  : "))
    y1 = float(input("Enter the value of y1  : "))
    y2 = float(input("Enter the value of y2  : "))
    dis = m.sqrt((x2-x1)**2 + (y2-y1)**2)
    print(f" The distance between the points is  :  {round(dis,2)} ")
def run():
    while True:
        show_menu()
        c = input("Enter the choice  : ")
        if c == "1":
            discount()
        elif c == "2":
            circle()
        elif c == "3":
            dist()
        elif c=="4":
            print("Back to menu")
            break
        else:
            print("invalid choice please select a valid option shown on screen")