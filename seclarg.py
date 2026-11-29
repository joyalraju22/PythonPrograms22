numbrs = [1,5,5,3,8,4]
unique_numbers=list(set(numbrs))
unique_numbers.sort(reverse=True)
print("Sorted numbrs : ",unique_numbers)
if len(unique_numbers)>=2:
    print("Second largest number is : ",unique_numbers[1])
else:
    print("no")