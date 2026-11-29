text = input("Enter a text: ")

v = c = d = s = 0

for ch in text:
    if ch.lower() in 'aeiou':
        v += 1
    elif ch.isalpha():
        c += 1
    elif ch.isdigit():
        d += 1
    elif ch.isspace():
        s += 1

words = len(text.split())
lines = len(text.split('\n'))
sentences = text.count('.') + text.count('!') + text.count('?')+1

print("Vowels:", v)
print("Consonants:", c)
print("Digits:", d)
print("Spaces:", s)
print("Words:", words)
print("Lines:", lines)
print("Sentences:", sentences)
