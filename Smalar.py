def areaofcircle():
    r=int(input("Enter the radius : "))
    area = (r*r)*3.14
    print("Area is : ",area)
def areaofrectangle():
    l=int(input("Enter the length : "))
    b=int(input("Enter the breadth : "))
    area = l*b
    print("Area is : ",area)
def areaoftriangle():
    b=int(input("Enter the base length : "))
    h=int(input("Enter the height : "))
    area = (b*h)/2
    print("Area is : ",area)
while True:
    print("\nMenu")
    print("1.Area of circle")
    print("2.Area of rectangle")
    print("3.Area of triangle")
    print("4.Exit")
    choice = int(input("Enter your choice from 1 to 4 : "))
    if choice==1:
        areaofcircle()
    elif choice==2:
        areaofrectangle()
    elif choice==3:
        areaoftriangle()
    elif choice==4:
        print("Exiting")
        break
    else:
        print("invalid option")
