# ============================================================
# 🐍 NumPy Gamma Template — Everyday Numerical Sorcery
# ============================================================

import numpy as np

# ------------------------------------------------------------
# 1. ✨ Array Creation
# ------------------------------------------------------------
print("✨ === NUMPY ARRAY CREATION ===")
a = np.array([1, 2, 3])                     # From list
print(f"📋 From list: {a}")
b = np.zeros((2, 3))                        # Zeros
print(f"0️⃣ Zeros (2x3):\n{b}")
c = np.ones((3, 2))                         # Ones
print(f"1️⃣ Ones (3x2):\n{c}")
d = np.full((2, 2), 7)                      # Filled with 7
print(f"🔢 Full with 7 (2x2):\n{d}")
e = np.eye(3)                               # Identity matrix
print(f"👁️ Identity matrix (3x3):\n{e}")
f = np.arange(0, 10, 2)                     # Even numbers 0..8
print(f"📊 Arange (0,10,2): {f}")
g = np.linspace(0, 1, 5)                    # 5 points between 0 and 1
print(f"📏 Linspace (0,1,5): {g}")

# Random
print(f"\n🎲 Random Arrays:")
r1 = np.random.rand(2, 3)                   # Uniform 0-1
print(f"🎯 Uniform 0-1 (2x3):\n{r1}")
r2 = np.random.randn(2, 3)                  # Normal dist
print(f"📈 Normal distribution (2x3):\n{r2}")
r3 = np.random.randint(0, 10, (2, 3))       # Random ints
print(f"🎰 Random integers 0-10 (2x3):\n{r3}")

# ------------------------------------------------------------
# 2. 🔎 Inspection
# ------------------------------------------------------------
print("\n\n🔎 === ARRAY INSPECTION ===")
print(f"📏 Array 'a': {a}")
print(f"📐 Shape: {a.shape}, Dimensions: {a.ndim}, Elements: {a.size}")              # shape, dimensions, elements
print(f"🔤 Data type: {a.dtype}")                              # data type
print(f"\n💡 Function info for np.add:")
print(np.info(np.add))                      # function info

# ------------------------------------------------------------
# 3. ✂️ Indexing & Slicing
# ------------------------------------------------------------
print("\n\n✂️ === INDEXING & SLICING ===")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(f"🔢 Original array:\n{arr}")
print(f"📍 Single element [0,1]: {arr[0, 1]}")        # single element
print(f"📊 Column [:, 1]: {arr[:, 1]}")        # column
print(f"📊 Row [1, :]: {arr[1, :]}")        # row
print(f"✂️ Slice [0:2, 1:3]:\n{arr[0:2, 1:3]}")    # slice

# Boolean mask
print(f"\n🎭 Boolean Masking:")
mask = arr > 2
print(f"🔍 Mask (arr > 2):\n{mask}")
print(f"🎯 Elements > 2: {arr[mask]}")        # elements > 2

# ------------------------------------------------------------
# 4. 🧮 Mathematical Operations
# ------------------------------------------------------------
print("\n\n🧮 === MATHEMATICAL OPERATIONS ===")
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print(f"🔢 Array x: {x}")
print(f"🔢 Array y: {y}")

print(f"➕ Addition (x + y): {x + y}")
print(f"➖ Subtraction (x - y): {x - y}")
print(f"✖️ Multiplication (x * y): {x * y}")
print(f"➗ Division (x / y): {x / y}")
print(f"⚡ Power (x ** 2): {x ** 2}")
print(f"√ Square root: {np.sqrt(x)}")
print(f"🔢 Natural log: {np.log(x)}")
print(f"📈 Exponential: {np.exp(x)}")

# Broadcasting
print(f"\n📡 Broadcasting:")
X = np.ones((3, 3))
v = np.array([1, 2, 3])
print(f"🔢 Matrix X (3x3 ones):\n{X}")
print(f"🔢 Vector v: {v}")
print(f"➕ X + v (broadcasting):\n{X + v}")

# ------------------------------------------------------------
# 5. 🧠 Aggregate Functions
# ------------------------------------------------------------
print("\n\n🧠 === AGGREGATE FUNCTIONS ===")
m = np.array([[1, 2, 3], [4, 5, 6]])
print(f"🔢 Matrix m:\n{m}")
print(f"➕ Sum of all elements: {np.sum(m)}")                    # sum of all
print(f"📊 Column means (axis=0): {np.mean(m, axis=0)}")           # column mean
print(f"🔽 Min: {np.min(m)}, 🔼 Max: {np.max(m)}")         # min / max
print(f"📈 Standard deviation: {np.std(m):.3f}, Variance: {np.var(m):.3f}")         # std / variance
print(f"🎯 Median: {np.median(m)}")                 # median
print(f"📊 50th percentile: {np.percentile(m, 50)}")         # percentile

# ------------------------------------------------------------
# 6. 🔁 Reshape / Stack / Split
# ------------------------------------------------------------
print("\n\n🔁 === RESHAPE / STACK / SPLIT ===")
r = np.arange(1, 7)
print(f"🔢 Original array r: {r}")
reshaped = r.reshape(2, 3)
print(f"🔄 Reshaped (2x3):\n{reshaped}")              # reshape

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6]])
print(f"\n📊 Matrix A:\n{A}")
print(f"📊 Matrix B:\n{B}")
print(f"⬇️ Vertical stack (vstack):\n{np.vstack((A, B))}")            # stack vertically
print(f"➡️ Horizontal stack (hstack):\n{np.hstack((A, B.T))}")          # stack horizontally
split_result = np.split(r, 3)
print(f"✂️ Split r into 3 parts: {[arr.tolist() for arr in split_result]}")               # split into 3 equal parts

# ------------------------------------------------------------
# 7. 🧼 NaN Handling
# ------------------------------------------------------------
print("\n\n🧼 === NaN HANDLING ===")
nan_arr = np.array([1, np.nan, 3, np.nan, 5])
print(f"🔢 Array with NaNs: {nan_arr}")
print(f"🎭 NaN mask: {np.isnan(nan_arr)}")            # mask of NaNs
print(f"📊 Mean ignoring NaN: {np.nanmean(nan_arr)}")          # mean ignoring NaN
cleaned = np.nan_to_num(nan_arr, nan=0)
print(f"🧼 Cleaned (NaN→0): {cleaned}")

# ------------------------------------------------------------
# 8. 🧮 Linear Algebra
# ------------------------------------------------------------
print("\n\n🧮 === LINEAR ALGEBRA ===")
M = np.array([[1, 2], [3, 4]])
N = np.array([[5, 6], [7, 8]])
print(f"📊 Matrix M:\n{M}")
print(f"📊 Matrix N:\n{N}")

print(f"🔘 Dot product (M·N):\n{np.dot(M, N)}")                 # dot product
print(f"✖️ Matrix multiply (M@N):\n{M @ N}")                        # matrix multiply
print(f"🔄 Inverse of M:\n{np.linalg.inv(M)}")             # inverse
print(f"🎯 Determinant of M: {np.linalg.det(M)}")             # determinant
eigenvals, eigenvecs = np.linalg.eig(M)
print(f"🔢 Eigenvalues: {eigenvals}")
print(f"🎯 Eigenvectors:\n{eigenvecs}")             # eigenvalues, vectors

# ------------------------------------------------------------
# 9. 🎲 Random Tricks
# ------------------------------------------------------------
print("\n\n🎲 === RANDOM TRICKS ===")
np.random.seed(42)                  # reproducibility
print("🔒 Seed set to 42 for reproducibility")
print(f"🔀 Random permutation: {np.random.permutation([1, 2, 3, 4, 5])}")
print(f"🎯 Random choice (with replacement): {np.random.choice([1, 2, 3], size=5, replace=True)}")

# ------------------------------------------------------------
# 10. 💾 I/O
# ------------------------------------------------------------
print("\n\n💾 === INPUT/OUTPUT OPERATIONS ===")
np.save('array.npy', a)             # save binary
print("💾 Saved array 'a' to 'array.npy'")
a_loaded = np.load('array.npy')     # load binary
print(f"📂 Loaded from binary: {a_loaded}")

np.savetxt('array.csv', arr, delimiter=',')  # save CSV
print("💾 Saved array 'arr' to 'array.csv'")
csv_loaded = np.loadtxt('array.csv', delimiter=',')
print(f"📂 Loaded from CSV:\n{csv_loaded}")

# ------------------------------------------------------------
# 11. 🧠 Useful Extras
# ------------------------------------------------------------
print("\n\n🧠 === USEFUL EXTRAS ===")
print(f"📊 Original array 'arr':\n{arr}")
flat = arr.flatten()                # flatten to 1D
print(f"🎯 Flattened: {flat}")
T = arr.T                           # transpose
print(f"🔄 Transposed:\n{T}")
clip = np.clip(arr, 2, 5)           # clip values between 2 and 5
print(f"✂️ Clipped (2-5):\n{clip}")
unique_vals = np.unique(arr)        # unique elements
print(f"🔍 Unique values: {unique_vals}")
sorted_arr = np.sort(arr, axis=None)
print(f"🔄 Sorted (flattened): {sorted_arr}")

# ------------------------------------------------------------
# 12. 🪄 Softmax Example (for ML)
# ------------------------------------------------------------
print("\n\n🪄 === SOFTMAX EXAMPLE (ML) ===")
def softmax(z):
    z = z - np.max(z)               # stability trick
    exp_z = np.exp(z)
    return exp_z / np.sum(exp_z)

input_array = np.array([2.0, 1.0, 0.1])
result = softmax(input_array)
print(f"🔢 Input: {input_array}")
print(f"🎯 Softmax output: {result}")
print(f"✅ Sum check (should be 1): {np.sum(result):.6f}")

# ------------------------------------------------------------
# 13. ⏱️ Tiny Benchmark Helper
# ------------------------------------------------------------
print("\n\n⏱️ === PERFORMANCE BENCHMARK ===")
import time
print("🚀 Running 1000x1000 matrix multiplication benchmark...")
start = time.time()
_ = np.dot(np.random.rand(1000, 1000), np.random.rand(1000, 1000))
end = time.time()
print(f"⏱️ Dot product completed in {end - start:.3f} seconds")

print(f"\n🎉 === NUMPY TUTORIAL COMPLETE! === 🎉")
