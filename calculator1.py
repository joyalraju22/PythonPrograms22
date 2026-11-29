def add(a,b):
    return a+b
def substract(a,b):
    return a-b
def multiplicate(a,b):
    return a*b
def divide(a,b):
    if b!=0:
        return a/b
    else:
        print("Error ")
while True:
    print("\nSelect operations ")
    print("1.Addition")
    print("2.Substraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exiting")
    choice=int(input("Enter your choice from 1 to 5 : "))
    if choice==5:
        print("Exiting ")
        break
    x=int(input("Enter your first number : "))
    y=int(input("Enter your second number : "))
    if choice==1:
        print("Sum : ",add(x,y))
    elif choice==2:
        print("Difference : ",substract(x,y))
    elif choice==3:
        print("Product : ",multiplicate(x,y))
    elif choice==4:
        print("Division : ",divide(x,y))
    else:
        print("invalid choice")