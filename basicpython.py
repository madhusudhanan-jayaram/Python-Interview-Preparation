# ============================================================
# 🐍 Python Gamma Template — Core Built-in Functions & Patterns
# ============================================================

# ------------------------------------------------------------
# 🧮 1. Numbers & Math
# ------------------------------------------------------------
print("🧮 === NUMBERS & MATH OPERATIONS ===")
x = 10
y = 3

print(f"➕ Addition: {x} + {y} = {x + y}")        # Addition
print(f"➖ Subtraction: {x} - {y} = {x - y}")        # Subtraction
print(f"✖️ Multiplication: {x} * {y} = {x * y}")        # Multiplication
print(f"➗ Division (float): {x} / {y} = {x / y}")        # Division (float)
print(f"🔽 Floor division: {x} // {y} = {x // y}")       # Floor division
print(f"🔄 Modulus: {x} % {y} = {x % y}")        # Modulus
print(f"⚡ Power: {x} ** {y} = {x ** y}")       # Power

# Built-in math helpers
print(f"\n🔧 Built-in Math Functions:")
print(f"📏 Absolute value: abs(-5) = {abs(-5)}")      # Absolute value
print(f"🎯 Round: round(3.14159, 2) = {round(3.14159, 2)}")  # Round to 2 decimal places
print(f"⚡ Power function: pow(2, 5) = {pow(2, 5)}")    # 2 ** 5

# ------------------------------------------------------------
# 🧠 2. Strings
# ------------------------------------------------------------
print("\n\n🧠 === STRING OPERATIONS ===")
name = "  Python Master  "
print(f"🔤 Original string: '{name}'")
print(f"✂️ Strip spaces: '{name.strip()}'")               # Remove spaces
print(f"🔽 Lowercase: '{name.lower()}'")               # lowercase
print(f"🔼 Uppercase: '{name.upper()}'")               # UPPERCASE
print(f"🔄 Replace: '{name.replace('Python', 'Code')}'")  # Replace text
print(f"🪓 Split to list: {name.split()}")               # Split by spaces into list
print(f"🔗 Join with separator: '{'🪄'.join(['Magic', 'String'])}'")  # Join list with separator

# String check
print(f"\n🔍 String Checks:")
print(f"📍 Starts with 'P': {name.startswith('P')}")
print(f"📍 Ends with 'r': {name.endswith('r')}")
print(f"📍 Contains 'Master': {'Master' in name}")

# String formatting
age = 25
print(f"\n🎨 String Formatting:")
print(f"🆕 F-string: {f'My name is {name.strip()} and I am {age} years old'}")  # f-string
print(f"🔧 Format method: {'My name is {} and I am {}'.format(name.strip(), age)}")  # format()

# ------------------------------------------------------------
# 📝 3. Lists (Dynamic Arrays)
# ------------------------------------------------------------
print("\n\n📝 === LIST OPERATIONS ===")
fruits = ["apple", "banana", "cherry"]
print(f"🍎 Initial list: {fruits}")
fruits.append("date")          # Add to end
print(f"➕ After append('date'): {fruits}")
fruits.insert(1, "mango")      # Insert at index
print(f"📍 After insert(1, 'mango'): {fruits}")
fruits.remove("banana")        # Remove value
print(f"➖ After remove('banana'): {fruits}")
popped_item = fruits.pop()     # Remove last item
print(f"🎯 Popped item: '{popped_item}', List now: {fruits}")
print(f"🔢 First item [0]: {fruits[0]}")               # Indexing
print(f"🔢 Last item [-1]: {fruits[-1]}")              # Negative indexing
print(f"📏 Length of list: {len(fruits)}")             # Length of list

# List comprehension (fancy loops ✨)
numbers = [1, 2, 3, 4, 5]
squared = [n ** 2 for n in numbers]
print(f"\n✨ List Comprehension:")
print(f"🔢 Original numbers: {numbers}")
print(f"⚡ Squared [n**2 for n in numbers]: {squared}")

# Useful built-ins
print(f"\n🔧 Built-in Functions:")
print(f"🔽 Minimum: min({numbers}) = {min(numbers)}")
print(f"🔼 Maximum: max({numbers}) = {max(numbers)}")
print(f"➕ Sum: sum({numbers}) = {sum(numbers)}")
print(f"🔄 Sorted (reverse): {sorted(numbers, reverse=True)}")

# ------------------------------------------------------------
# 🧱 4. Tuples (Immutable Lists)
# ------------------------------------------------------------
print("\n\n🧱 === TUPLES (IMMUTABLE) ===")
point = (10, 20)
print(f"📍 Tuple: {point}")
print(f"🔢 First element [0]: {point[0]}")
# Tuples can't be modified — safe for fixed data
x, y = point   # unpacking
print(f"🎯 Unpacked values: x={x}, y={y}")

# ------------------------------------------------------------
# 🧺 5. Sets (Unique Values)
# ------------------------------------------------------------
print("\n\n🧺 === SETS (UNIQUE VALUES) ===")
nums = {1, 2, 3, 3, 4}
print(f"🔢 Initial set (duplicates removed): {nums}")
nums.add(5)
print(f"➕ After add(5): {nums}")
nums.remove(2)
print(f"➖ After remove(2): {nums}")
print(f"🔍 Is 3 in set? {3 in nums}")
print(f"📏 Length of set: {len(nums)}")

# Set operations
print(f"\n🔧 Set Operations:")
a = {1, 2, 3}
b = {3, 4, 5}
print(f"🔢 Set A: {a}")
print(f"🔢 Set B: {b}")
print(f"🔗 Union (A | B): {a | b}")   # Union
print(f"🎯 Intersection (A & B): {a & b}")   # Intersection
print(f"➖ Difference (A - B): {a - b}")   # Difference

# ------------------------------------------------------------
# 📖 6. Dictionaries (Key-Value Pairs)
# ------------------------------------------------------------
print("\n\n📖 === DICTIONARIES (KEY-VALUE PAIRS) ===")
person = {"name": "Alice", "age": 30, "city": "NY"}
print(f"📋 Initial dictionary: {person}")
print(f"🔑 Access by key ['name']: {person['name']}")
person["job"] = "Engineer"   # Add new key
print(f"➕ After adding 'job': {person}")
person["age"] = 31           # Update value
print(f"🔄 After updating 'age': {person}")
del person["city"]           # Delete key
print(f"➖ After deleting 'city': {person}")

print(f"\n🔧 Dictionary Methods:")
print(f"🔑 get('name'): {person.get('name')}")
print(f"🗝️ Keys: {list(person.keys())}")
print(f"💎 Values: {list(person.values())}")
print(f"📋 Items (key-value pairs): {list(person.items())}")

# Dictionary comprehension
squared_dict = {n: n ** 2 for n in range(5)}
print(f"\n✨ Dictionary Comprehension:")
print(f"⚡ {{n: n**2 for n in range(5)}} = {squared_dict}")

# ------------------------------------------------------------
# 🔁 7. Loops
# ------------------------------------------------------------
print("\n\n🔁 === LOOPS ===")
print("🍎 For loop through fruits:")
for fruit in fruits:
    print(f"  🍓 {fruit}")

print(f"\n🔢 For loop with range(5):")
for i in range(5):
    print(f"  📍 Loop number: {i}")

# While loop
print(f"\n⏰ While loop countdown:")
count = 3
while count > 0:
    print(f"  ⏳ Counting down: {count}")
    count -= 1
print("  🎯 Done!")

# ------------------------------------------------------------
# 🧠 8. Conditions
# ------------------------------------------------------------
print("\n\n🧠 === CONDITIONAL STATEMENTS ===")
num = 42
print(f"🔢 Testing number: {num}")
if num > 50:
    print("  📈 Big number!")
elif num == 42:
    print("  🧠 The answer to everything!")
else:
    print("  📉 Small number!")

# Ternary
message = "Even" if num % 2 == 0 else "Odd"
print(f"🎯 Ternary operator: {num} is {message}")

# ------------------------------------------------------------
# 🧪 9. Functions
# ------------------------------------------------------------
print("\n\n🧪 === FUNCTIONS ===")
def greet(name, age=18):
    return f"Hello {name}, age {age}"

print(f"🎯 Function with default parameter:")
print(f"  📞 greet('Madhu'): {greet('Madhu')}")
print(f"  📞 greet('Python', 25): {greet('Python', 25)}")

# Lambda function (tiny functions)
double = lambda x: x * 2
print(f"\n⚡ Lambda function:")
print(f"  🔢 double = lambda x: x * 2")
print(f"  📊 double(5) = {double(5)}")

# ------------------------------------------------------------
# 🐍 10. Common Built-ins & Tricks
# ------------------------------------------------------------
print("\n\n🐍 === BUILT-IN FUNCTIONS & TRICKS ===")
print(f"🔍 Type checking:")
print(f"  📊 type(123): {type(123)}")
print(f"  ✅ isinstance(123, int): {isinstance(123, int)}")
print(f"  🔄 all([True, True, False]): {all([True, True, False])}")  # False if any element is False
print(f"  🎯 any([False, True]): {any([False, True])}")        # True if any element is True
print(f"  📈 sorted([3, 1, 2]): {sorted([3, 1, 2])}")
print(f"  🔄 list(reversed([1, 2, 3])): {list(reversed([1, 2, 3]))}")

# Enumerate
print(f"\n🔢 Enumerate (index + value):")
for i, fruit in enumerate(["apple", "banana", "cherry"]):
    print(f"  📍 {i}: {fruit}")

# Zip
print(f"\n🤝 Zip (combine lists):")
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for n, a in zip(names, ages):
    print(f"  👤 {n} is {a} years old")

# ------------------------------------------------------------
# 🧼 11. Exception Handling
# ------------------------------------------------------------
print("\n\n🧼 === EXCEPTION HANDLING ===")
print("🎯 Trying to divide by zero...")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("  ⚠️ Oops! Division by zero caught! 😅")
finally:
    print("  ✅ Finally block: This always runs!")

# ------------------------------------------------------------
# 🧰 12. File Handling
# ------------------------------------------------------------
print("\n\n🧰 === FILE HANDLING ===")
print("📝 Writing to file...")
with open("myfile.txt", "w") as f:
    f.write("Hello, File!")
print("  ✅ File 'myfile.txt' created and written!")

print("📖 Reading from file...")
with open("myfile.txt", "r") as f:
    content = f.read()
    print(f"  📄 File content: '{content}'")

# ------------------------------------------------------------
# 🧠 13. Useful Modules (Optional Goodies)
# ------------------------------------------------------------
print("\n\n🧠 === USEFUL MODULES ===")

print("📐 Math Module:")
import math
print(f"  🔢 math.sqrt(16): {math.sqrt(16)}")
print(f"  🔢 math.factorial(5): {math.factorial(5)}")

print(f"\n🎲 Random Module:")
import random
print(f"  🎯 random.randint(1, 10): {random.randint(1, 10)}")
print(f"  🎪 random.choice(['apple', 'banana', 'cherry']): {random.choice(['apple', 'banana', 'cherry'])}")

print(f"\n⏰ DateTime Module:")
import datetime
print(f"  📅 Current time: {datetime.datetime.now()}")

print(f"\n💻 OS Module:")
import os
print(f"  📁 Current directory: {os.getcwd()}")

print(f"\n🎉 === PYTHON BASICS COMPLETE! === 🎉")
