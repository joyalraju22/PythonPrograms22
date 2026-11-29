a=int(input("Enter the first number : "))
b=int(input("Enter the second number : "))

print("\nSelect operation")
print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")

choice=(input("Enter the choice(1/2/3/4) : "))

if choice=='1':
    result=a+b
    print("sum : ",result)
elif choice=='2':
    result=a-b
    print("Difference : ",result)
elif choice=='3':
    result=a*b
    print("Product : ",result)
elif choice=='4':
    if b!=0:
        result=a/b
        print("Division : ",result)
    else:
        print("Error")
else:
    print("Invalid choice ")
    

