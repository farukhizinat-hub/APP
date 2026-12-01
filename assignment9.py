# Count lines containing a given word

word = input("Enter the word to search: ")

count = 0

# Open the file in read mode
with open("input.txt", "r") as file:

    for line in file:
        if word.lower() in line.lower():
            count += 1

print("Number of lines containing the word:", count)