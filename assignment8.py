# Read data from the input file
with open("input.txt", "r") as file:
    lines = file.readlines()

# Count the total number of lines
line_count = len(lines)

# Extract the first two lines
first_two_lines = lines[:2]

# Write the extracted data into a new file
with open("output.txt", "w") as file:
    file.writelines(first_two_lines)

# Display the results
print("Total number of lines:", line_count)
print("First two lines:")
print("".join(first_two_lines))
print("Extracted data written to output.txt")