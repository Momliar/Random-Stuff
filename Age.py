age = int(input("Enter your age: "))

if age < 18:
    print("You are a minor.")
if age > 18 and age < 65:
    print("You're in mid life")
if age > 65:
    print("You are a senior citizen.")