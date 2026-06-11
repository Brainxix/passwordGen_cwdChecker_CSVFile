import csv
import os

# Ask the user to enter the name of the CSV file
filename = input("Enter the name of the CSV file: ")

# Check if the file already exists in the system
if os.path.exists(filename):
    print("File existing")  # If it exists, notify the user
else:
    print("File does not exist. Creating file")

    # If the file does not exist, create it in write mode ("w")
    # newline="" prevents extra blank lines in CSV files
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        # Write the header row (column names)
        writer.writerow(["name", "age", "gender"])

# Ask the user for their details
name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")

# Open the file in append mode ("a") so new data is added without deleting old data
with open(filename, "a", newline="") as file:
    writer = csv.writer(file)

    # Write the user's data as a new row in the CSV file
    writer.writerow([name, age, gender])

# Confirm successful operation
print("Information successfully written to the CSV file")
