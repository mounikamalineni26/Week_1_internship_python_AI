
import numpy as np

# 1. Creating NumPy arrays
arr = np.array([10, 20, 30, 40, 50])

print("Array:", arr)
print("Data type:", arr.dtype)
print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)

# 2. Two-dimensional array
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nMatrix:\n", matrix)
print("Matrix shape:", matrix.shape)
print("Matrix dimensions:", matrix.ndim)

# 3. Indexing and slicing
print("\nFirst element:", arr[0])
print("Last element:", arr[-1])
print("First row:", matrix[0])
print("Second column:", matrix[:, 1])

# 4. Vectorization
numbers = np.array([10, 20, 30, 40])

print("\nAddition:", numbers + 5)
print("Multiplication:", numbers * 2)
print("Mean:", np.mean(numbers))
print("Sum:", np.sum(numbers))

# 5. Broadcasting
values = np.array([10, 20, 30])
result = values + 5

print("\nBroadcasting result:", result)

# 6. Axis operations
print("\nRow sums:", np.sum(matrix, axis=1))
print("Column sums:", np.sum(matrix, axis=0))

# 7. Reshaping
reshaped = arr.reshape(5, 1)
print("\nReshaped array:\n", reshaped)
print("New shape:", reshaped.shape)
