import json
import random
from datetime import datetime

# Ask user name
name = input("Enter your name: ")

# Greeting
print(f"\nHello {name}! Welcome to Smart Student Assistant")

# Load JSON data
with open("tips.json", "r") as file:
    data = json.load(file)

while True:
    print("\n===== MENU =====")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    output = ""

    if choice == "1":
        tip = random.choice(data["study_tips"])
        output = f"Study Tip: {tip}"
        print(output)

    elif choice == "2":
        quote = random.choice(data["motivation_quotes"])
        output = f"Motivation Quote: {quote}"
        print(output)

    elif choice == "3":
        current_time = datetime.now()
        output = f"Current Date & Time: {current_time}"
        print(output)

    elif choice == "4":
        print("Thank you for using Smart Student Assistant!")
        break

    else:
        print("Invalid choice!")
        continue

    # Save output to text file
    with open("output.txt", "a") as file:
        file.write(output + "\n")