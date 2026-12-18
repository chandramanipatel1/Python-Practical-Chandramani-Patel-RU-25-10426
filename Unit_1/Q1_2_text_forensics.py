# Name: Chandramani Patel
# ERP: RU-25-10426 
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

palindrome_words = []
reversed_words = []
for word in words:
    clean = ''.join(ch.lower() for ch in word if ch.isalnum())
    if clean and clean == clean[::-1]:
        palindrome_words.append(word)
    reversed_words.append(word[::-1])

print("\\nTEXT REPORT")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)
print("Palindrome words:", palindrome_words)
print("Reversed words:", reversed_words)

# Mask the middle characters of the paragraph as a preview.
if len(paragraph) > 4:
    masked = paragraph[:2] + "*" * (len(paragraph) - 4) + paragraph[-2:]
else:
    masked = "*" * len(paragraph)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(ch.islower() for ch in password) and any(ch.isupper() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]
score = sum(rules)
print("\\nPASSWORD REPORT")
print("Length >= 10:", rules[0])
print("Mixed case:", rules[1])
print("Contains digit:", rules[2])
print("Contains symbol:", rules[3])
print("No spaces:", rules[4])
print("Strength score:", score, "/ 5")
