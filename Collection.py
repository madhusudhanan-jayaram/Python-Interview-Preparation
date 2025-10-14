# ============================================================
# 📦 collections Gamma Template — Hidden Powers of Python
# ============================================================

from collections import Counter, defaultdict, namedtuple, deque, OrderedDict, ChainMap

# ------------------------------------------------------------
# 1. 🧮 Counter — Counting made EASY
# ------------------------------------------------------------
print("🧮 === COUNTER - EASY COUNTING ===")
text = "banana"
counter = Counter(text)
print(f"🔤 Text: '{text}'")
print(f"🔢 Counter result: {counter}")                  # {'b': 1, 'a': 3, 'n': 2}
print(f"📊 Count of 'a': {counter['a']}")             # count for 'a'
print(f"🏆 Top 2 most common: {counter.most_common(2)}")   # top 2 most common
print(f"📋 Expand counts back to list: {list(counter.elements())}")  # expand counts back into list

# Arithmetic with counters
print(f"\n🧮 Counter Arithmetic:")
c1 = Counter("hello")
c2 = Counter("yellow")
print(f"🔤 Counter 1 ('hello'): {c1}")
print(f"🔤 Counter 2 ('yellow'): {c2}")
print(f"➕ Add counters (c1 + c2): {c1 + c2}")   # add counts
print(f"➖ Subtract counters (c1 - c2): {c1 - c2}")   # subtract counts (no negatives)
print(f"🎯 Intersection (c1 & c2): {c1 & c2}")   # intersection (min counts)
print(f"🔗 Union (c1 | c2): {c1 | c2}")   # union (max counts)

# ------------------------------------------------------------
# 2. 🪄 defaultdict — No more KeyErrors!
# ------------------------------------------------------------
print("\n\n🪄 === DEFAULTDICT - NO MORE KEYERRORS ===")
# Traditional dict throws error if key not found 😭
# defaultdict creates it automatically 😎

print("🔢 Default value = int (0):")
dd = defaultdict(int)          # default value = 0
dd['apple'] += 1
dd['banana'] += 2
print(f"📊 Result after increments: {dict(dd)}")                      # {'apple': 1, 'banana': 2}

# With list as default
print(f"\n📋 Default value = list ([]):")
dd_list = defaultdict(list)
dd_list['fruits'].append('apple')
dd_list['fruits'].append('banana')
print(f"📊 Result after appends: {dict(dd_list)}")                 # {'fruits': ['apple', 'banana']}

# ------------------------------------------------------------
# 3. 🧍 namedtuple — Tuple with names 🎩
# ------------------------------------------------------------
print("\n\n🧍 === NAMEDTUPLE - TUPLE WITH NAMES ===")
Person = namedtuple('Person', ['name', 'age', 'city'])
p1 = Person('Alice', 30, 'NY')
print(f"👤 Created person: {p1}")                      # Person(name='Alice', age=30, city='NY')
print(f"📍 Access by name (p1.name): '{p1.name}'")                 # access like an attribute
print(f"📍 Access by index (p1[1]): {p1[1]}")                   # also access like a tuple

# Convert namedtuple to dict
print(f"📖 Convert to dict: {p1._asdict()}")

# ------------------------------------------------------------
# 4. 🌀 deque — Super-fast queue operations
# ------------------------------------------------------------
print("\n\n🌀 === DEQUE - DOUBLE-ENDED QUEUE ===")
# deque = "double-ended queue"

d = deque([1, 2, 3])
print(f"🔢 Initial deque: {d}")
d.append(4)                    # add to right
print(f"➡️ After append(4): {d}")
d.appendleft(0)                # add to left
print(f"⬅️ After appendleft(0): {d}")

popped_right = d.pop()         # remove from right
print(f"➡️ Popped from right: {popped_right}, deque: {d}")
popped_left = d.popleft()      # remove from left
print(f"⬅️ Popped from left: {popped_left}, deque: {d}")

d.extend([5, 6])               # extend right
print(f"➡️ After extend([5, 6]): {d}")
d.extendleft([-1, -2])         # extend left
print(f"⬅️ After extendleft([-1, -2]): {d}")

d.rotate(2)                    # rotate elements right
print(f"🔄 After rotate(2) right: {d}")

d.rotate(-2)                   # rotate elements left
print(f"🔄 After rotate(-2) left: {d}")

# ------------------------------------------------------------
# 5. 🧭 OrderedDict — Remember the order (Python < 3.7)
# ------------------------------------------------------------
print("\n\n🧭 === ORDEREDDICT - REMEMBER ORDER ===")
# In modern Python 3.7+, normal dict remembers order too.
# But OrderedDict gives some extra goodies.
od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3

print(f"📋 Initial OrderedDict: {od}")                      # Keeps insertion order
od.move_to_end('a')            # Move key 'a' to end
print(f"➡️ After move_to_end('a'): {od}")

od.move_to_end('b', last=False) # Move key 'b' to start
print(f"⬅️ After move_to_end('b', last=False): {od}")

# ------------------------------------------------------------
# 6. 🔗 ChainMap — View multiple dicts as one
# ------------------------------------------------------------
print("\n\n🔗 === CHAINMAP - VIEW MULTIPLE DICTS AS ONE ===")
defaults = {'theme': 'light', 'lang': 'en'}
user_settings = {'theme': 'dark'}
system_settings = {'lang': 'fr'}

print(f"📋 Defaults: {defaults}")
print(f"👤 User settings: {user_settings}")
print(f"💻 System settings: {system_settings}")

cm = ChainMap(user_settings, system_settings, defaults)
print(f"\n🔗 ChainMap created (user → system → defaults)")
print(f"🎨 cm['theme']: '{cm['theme']}' (from user_settings)")   # 'dark' (from user_settings)
print(f"🌐 cm['lang']: '{cm['lang']}' (from system_settings)")    # 'fr'   (from system_settings)

# You can update the first mapping
cm['theme'] = 'blue'
print(f"\n🔄 After cm['theme'] = 'blue':")
print(f"👤 Updated user_settings: {user_settings}")

# ------------------------------------------------------------
# 7. 🧪 Bonus Tricks
# ------------------------------------------------------------
print("\n\n🧪 === BONUS TRICKS ===")
# Convert Counter to dict
counter_dict = dict(counter)
print(f"🔄 Convert Counter to dict: {counter_dict}")

# deque can be used as a stack or queue
print(f"\n📚 Deque as STACK (LIFO - Last In First Out):")
stack = deque()
stack.append(1)
stack.append(2)
print(f"📚 Stack after appends: {stack}")
popped = stack.pop()   # stack (LIFO)
print(f"📤 Popped from stack: {popped}")

print(f"\n🚶 Deque as QUEUE (FIFO - First In First Out):")
queue = deque()
queue.append(1)
queue.append(2)
print(f"🚶 Queue after appends: {queue}")
dequeued = queue.popleft() # queue (FIFO)
print(f"📤 Dequeued from queue: {dequeued}")

print(f"\n🎉 === COLLECTIONS MODULE COMPLETE! === 🎉")
