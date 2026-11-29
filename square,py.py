Students = []
for i in range(3):
    name = input("Enter name of student: ")
    mark=int(input("Enter the mark:"))
    if mark >= 90:
        grade='A'
    elif mark >= 80 and mark <=90:
        grade='B'
    elif mark >= 70 and mark <=80:
        grade='C'
    elif mark >= 60 and mark <=70:
        grade='D'
    else:
        grade='F'
        print(f"{grade} grade")
        Students.append((name,mark,grade))
for student in Students:
    print(f"name:{student[0]},mark:{student[1]},grade:{student[2]}")

    
