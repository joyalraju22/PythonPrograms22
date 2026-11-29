text=input("Enter a string : ")
reversed_text=text[::-1]
print("Reversed text : ",reversed_text)
if text==reversed_text:
    print("it is palindrome")
else:
    print("it is not palindrome")