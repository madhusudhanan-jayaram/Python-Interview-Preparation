# ============================================================
# 🧵 String Gamma Template — Everyday String Magic
# ============================================================

# 1. ✨ Basic String Creation & Access
print("✨ === BASIC STRING OPERATIONS ===")
s = "  Hello Python World!  "
print(f"🔤 Original string: '{s}'")
print(f"📍 First character [0]: '{s[0]}'")                   # Access single character
print(f"📍 Last character [-1]: '{s[-1]}'")                  # Last character
print(f"📏 String length: {len(s)}")                 # Length of string

# ------------------------------------------------------------
# 2. 🧼 Whitespace Control
print("\n🧼 === WHITESPACE CONTROL ===")
print(f"✂️ Strip both sides: '{s.strip()}'")              # remove leading and trailing spaces
print(f"✂️ Strip left (lstrip): '{s.lstrip()}'")             # remove leading spaces
print(f"✂️ Strip right (rstrip): '{s.rstrip()}'")             # remove trailing spaces

# ------------------------------------------------------------
# 3. 🔠 Changing Case
print("\n🔠 === CASE TRANSFORMATIONS ===")
print(f"🔼 Upper case: '{s.upper()}'")              # UPPERCASE
print(f"🔽 Lower case: '{s.lower()}'")              # lowercase
print(f"📖 Title case: '{s.title()}'")              # Title Case
print(f"🎯 Capitalize: '{s.capitalize()}'")         # Capitalize first letter
print(f"🔄 Swap case: '{s.swapcase()}'")           # Swap case

# ------------------------------------------------------------
# 4. 🪚 Searching & Finding
print("\n🔍 === SEARCHING & FINDING ===")
print(f"📍 Find 'Python' position: {s.find('Python')}")       # Index of substring (or -1)
print(f"📍 Index 'Python' position: {s.index('Python')}")      # Like find, but raises error if not found
print(f"🎯 Starts with '  H': {s.startswith('  H')}")    # True/False
print(f"🎯 Ends with '!  ': {s.endswith('!  ')}")      # True/False
print(f"🔍 Contains 'Python': {'Python' in s}")          # Membership check
print(f"🔢 Count of 'o': {s.count('o')}")           # Count occurrences of 'o'

# ------------------------------------------------------------
# 5. ✂️ Splitting & Joining
print("\n✂️ === SPLITTING & JOINING ===")
words = s.strip().split()     # Split on whitespace
print(f"🪓 Split by whitespace: {words}")

joined = "-".join(words)      # Join list with "-"
print(f"🔗 Join with '-': '{joined}'")

csv_string = "apple,banana,cherry"
print(f"🪓 Split CSV by comma: {csv_string.split(',')}")  # Split by comma

multi_line = "Line1\nLine2\nLine3"
print(f"📝 Split by lines: {multi_line.splitlines()}")  # Split by line breaks

# ------------------------------------------------------------
# 6. 🧪 Replacing & Modifying
print("\n🔄 === REPLACING & MODIFYING ===")
print(f"🔄 Replace 'Python' with 'String': '{s.replace('Python', 'String')}'")    # Replace substring
print(f"🔄 Strip + replace spaces with '_': '{s.strip().replace(' ', '_')}'")      # Remove spaces, replace with _
try:
    print(f"➖ Remove prefix '  He': '{s.removeprefix('  He')}'")           # Remove prefix (Python 3.9+)
    print(f"➖ Remove suffix '!  ': '{s.removesuffix('!  ')}'")           # Remove suffix (Python 3.9+)
except AttributeError:
    print("⚠️ removeprefix/removesuffix require Python 3.9+")

# ------------------------------------------------------------
# 7. 🔐 Validation & Checks
print("\n🔐 === VALIDATION & CHECKS ===")
num = "12345"
alpha = "Python"
alnum = "Hello123"

print(f"🔢 '{num}' is digit: {num.isdigit()}")          # Only digits?
print(f"🔤 '{alpha}' is alpha: {alpha.isalpha()}")        # Only alphabets?
print(f"🔣 '{alnum}' is alphanumeric: {alnum.isalnum()}")        # Alphabets or numbers?
print(f"🔽 'hello' is lowercase: {'hello'.islower()}")      # Lowercase?
print(f"🔼 'HELLO' is uppercase: {'HELLO'.isupper()}")      # Uppercase?
print(f"📖 'Hello' is title case: {'Hello'.istitle()}")      # Title case?
print(f"⚪ '   ' is only spaces: {'   '.isspace()}")        # Only spaces?

# ------------------------------------------------------------
# 8. 🧭 Formatting Strings
print("\n🎨 === STRING FORMATTING ===")
name = "Madhu"
age = 25
print(f"🔧 Format method: {'My name is {} and I am {} years old'.format(name, age)}")
print(f"🆕 F-string (modern): My name is {name} and I am {age} years old")  # f-string (modern!)
print(f"📟 % formatting (old): {'My name is %s and I am %d years old' % (name, age)}")  # old-school

# Alignment
print(f"\n📐 Text Alignment:")
print(f"⬅️ Left align   : |{name:<10}|")   # Left align
print(f"⬅️➡️ Center align : |{name:^10}|")   # Center align
print(f"➡️ Right align  : |{name:>10}|")   # Right align

# Number formatting
print(f"\n🔢 Number Formatting:")
pi = 3.1415926535
print(f"🎯 Pi rounded (2 decimal): {pi:.2f}")  # 2 decimal places
print(f"🔬 Pi scientific notation: {pi:.3e}")  # scientific notation

# ------------------------------------------------------------
# 9. 🧩 Escape Sequences
print("\n🧩 === ESCAPE SEQUENCES ===")
escaped = "Line1\nLine2\tTabbed\"Quote\"\\Backslash"
print(f"🎭 Escaped string (processed):")
print(escaped)

# Raw string (ignores escape)
raw = r"Line1\nLine2\tTabbed"
print(f"\n📝 Raw string (literal): {raw}")

# ------------------------------------------------------------
# 10. 🪄 Useful Tricks
print("\n🪄 === USEFUL STRING TRICKS ===")
s2 = "a,b,c,d"
print(f"🔤 Test string: '{s2}'")
print(f"🪓 Partition by ',': {s2.partition(',')}")          # Split into 3 parts (before, sep, after)
print(f"🪓 Right partition by ',': {s2.rpartition(',')}")         # Partition from right
print(f"📐 Center with '-' fill: '{s2.center(20, '-')}'")         # Center align with fill char

# Test zfill with actual digits
s3 = "42"
print(f"0️⃣ Zero fill '{s3}' to 10 chars: '{s3.zfill(10)}'")               # Zero pad left side

# Character conversion
print(f"\n🔢 Character Conversions:")
print(f"📊 ord('A') = {ord('A')}")                  # Character to ASCII
print(f"🔤 chr(90) = '{chr(90)}'")                   # ASCII to character

# ------------------------------------------------------------
# 11. 🧠 Multiline & Triple Quotes
print("\n📝 === MULTILINE STRINGS ===")
multiline = """This
is
a
multi-line
string."""
print(f"📄 Triple-quoted multiline string:")
print(multiline)

# ------------------------------------------------------------
# 12. 🧙 Extra Examples
print("\n🧙 === ADVANCED STRING TRICKS ===")
word = "banana"
print(f"🔤 Original word: '{word}'")
print(f"🔄 Reverse string: '{word[::-1]}'")          # Reverse string
print(f"✂️ Slice [1:4]: '{word[1:4]}'")           # Slice
print(f"🔄 Repeat x3: '{word*3}'")              # Repeat string

# Convert list to string and back
print(f"\n🔄 String ⟷ List Conversion:")
lst = list("hello")
print(f"🔤➡️📋 String to list: {lst}")
str_back = "".join(lst)
print(f"📋➡️🔤 List to string: '{str_back}'")

# Count vowels
vowels = "aeiou"
count_vowels = sum(ch in vowels for ch in word)
print(f"\n🔢 Vowel Analysis:")
print(f"📊 Number of vowels in '{word}': {count_vowels}")

print(f"\n🎉 === STRING OPERATIONS COMPLETE! === 🎉")
