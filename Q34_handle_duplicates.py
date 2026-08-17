def remove_duplicates(values):

    unique_values = []

    for value in values:
        if value not in unique_values:
            unique_values.append(value)

    return unique_values


data = [10, 20, 10, 30, 20, 40, 30]

result = remove_duplicates(data)

print("Original:", data)
print("Without duplicates:", result)