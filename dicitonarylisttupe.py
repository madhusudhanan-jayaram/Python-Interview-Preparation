#🧠 Mnemonics (say ’em fast!)
#List = Live (you can change it) → [ ]
#Tuple = Tught (tight/locked) → ( )
#Dict = Dictionary → { key: value }

# LIST (mutable)
nums = [1, 2, 3]
nums.append(4)          # [1,2,3,4]
nums[0] = 99            # [99,2,3,4]

# TUPLE (immutable)
pt = (10, 20)
# pt[0] = 99  -> ❌ TypeError
single = (42,)          # note the comma!

# DICT (key -> value)
user = {"name": "Madhu", "role": "SE"}
user["city"] = "Dallas"
user.get("zip", "00000")  # safe lookup
for k, v in user.items():
    print(k, v)

# SET (unique)
tags = {"ml", "django", "ml"}   # {"ml", "django"}
#🧭 When to use what?
#eed to change items, keep order? → List
#Need a fixed record (like coordinates, RGB)? → Tuple
#Need lookups by name/id? → Dict
#Need unique membership tests? → Set

#Tuple / str / int are immutable
# List / Dict / Set are mutable