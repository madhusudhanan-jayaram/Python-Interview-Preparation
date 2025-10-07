# 1) String (default)
name = input("Name: ")            # -> "Madhu"

# 2) Integer
age = int(input("Age: "))         # -> 27  (raises ValueError if not a number)

# 3) Float
price = float(input("Price: "))   # -> 19.99

# 4) Clean spaces
cmd = input("Command: ").strip()

# 5) Yes/No
ok = input("Proceed (y/n)? ").strip().lower() in {"y", "yes"}

# 6) Multiple values in one line
a, b = map(int, input("Two ints: ").split())     # e.g., "3 7"

# 7) List of ints from one line
nums = list(map(int, input("Numbers: ").split()))  # "1 2 3 4"

# 8) Keep asking until valid int
while True:
    try:
        n = int(input("Enter an integer: "))
        break
    except ValueError:
        print("Oops, gimme a whole number 🤏")