import pandas as pd
import numpy as np

# Create a Series containing 10 random numbers
np.random.seed(10)
data = np.random.randint(1, 100, size=10)

s = pd.Series(data)

# Display the Series
print("Original Series:")
print(s)

# 1. Indexing
print("\nElement at index 3:")
print(s[3])

# Display elements from index 2 to 6
print("\nElements from index 2 to 6:")
print(s[2:7])

# 2. Filtering
print("\nNumbers greater than 50:")
print(s[s > 50])

# 3. Statistical Operations
print("\nMean:", s.mean())
print("Median:", s.median())
print("Minimum:", s.min())
print("Maximum:", s.max())