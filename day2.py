# Day 2: Input, Type Conversion and If-Else
# BCA Python Journey

print("--- Day 2 Start ---")

# 1. User se input lena
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"Hello {name}, you are {age} years old.")

# 2. If-Else se check karna
if age >= 18:
    print("You are eligible to vote! 🗳️")
else:
    print(f"You will be eligible after {18 - age} years.")

# 3. Even / Odd Checker
print("\n--- Even / Odd Checker ---")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is Even Number")
else:
    print(f"{num} is Odd Number")

# 4. Simple Grade System (elif ka use)
print("\n--- Grade System ---")
marks = int(input("Enter your marks (0-100): "))

if marks >= 90:
    print("Grade: A+ 🌟")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 33:
    print("Grade: C - Pass")
else:
    print("Grade: Fail - Try again!")

print("\n--- Day 2 Completed ---")
