text = input("Enter a text: ")

v = c = d = s = 0  # counts for vowels, consonants, digits, spaces

# Count vowels, consonants, digits, spaces
for ch in text:
    if ch.lower() in 'aeiou':
        v += 1
    elif ch.isalpha():
        c += 1
    elif ch.isdigit():
        d += 1
    elif ch.isspace():
        s += 1

# Count words, lines, and sentences
words = len(text.split())
lines = len(text.split('\n'))
sentences = text.count('.') + text.count('!') + text.count('?')

print("Vowels:", v)
print("Consonants:", c)
print("Digits:", d)
print("Spaces:", s)
print("Words:", words)
print("Lines:", lines)
print("Sentences:", sentences)
