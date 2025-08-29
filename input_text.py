# Step 1: Create input.txt and write at least five lines of text
with open("input.txt", "w") as file:
    file.write("Python is an amazing language.\n")
    file.write("It is used for data science, AI, and automation.\n")
    file.write("File handling is an essential skill.\n")
    file.write("This example shows how to process text files.\n")
    file.write("We will read, count words, and convert to uppercase.\n")

# Step 2: Read the contents of input.txt
with open("input.txt", "r") as file:
    content = file.read()

# Step 3: Count the number of words
word_count = len(content.split())

# Step 4: Convert all text to uppercase
content_upper = content.upper()

# Display results
print("===== Original Content =====")
print(content)
print("\n===== Uppercase Content =====")
print(content_upper)
print(f"\nWord Count: {word_count}")
