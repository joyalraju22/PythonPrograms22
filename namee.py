name=input("Name : ")
try:
    mark=int(input("Mark : "))
    if(mark<0 or mark>100):
        raise ValueError("Mark shouldnt be <0 or >100")
    print("name : ",name,"and","mark : ",mark)
except ValueError as e:
    print(e)