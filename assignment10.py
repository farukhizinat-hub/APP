import numpy as np

# 1. Create a one-dimensional array
arr = np.arange(1, 11)

print("Original Array:")
print(arr)

# 2. Perform slicing operations
print("\nFirst five elements:")
print(arr[:5])

print("\nLast five elements:")
print(arr[5:])

print("\nElements from index 2 to 6:")
print(arr[2:7])

print("\nEvery second element:")
print(arr[::2])

# 3. Calculate statistical measures
print("\nSum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# 4. Apply broadcasting
# Add 5 to every element
arr = arr + 5

print("\nArray after adding 5:")
print(arr)

# Multiply every element by 2
arr = arr * 2

print("\nArray after multiplying by 2:")
print(arr)