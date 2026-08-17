text = "Python"

reverse = text[::-1]

print("Original:", text)
print("Reverse:", reverse)


# Another interview method
text = "Python"

for char in reversed(text):
    print(char, end="")