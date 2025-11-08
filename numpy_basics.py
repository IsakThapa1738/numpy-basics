import numpy as np

# Creating arrays
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])

print("Array 1:", arr1)
print("Array 2:\n", arr2)

# Basic operations
print("\nSum of arr1:", np.sum(arr1))
print("Mean of arr1:", np.mean(arr1))
print("Max of arr1:", np.max(arr1))
print("Min of arr1:", np.min(arr1))

# Array operations
arr3 = arr1 * 2
print("\narr1 * 2:", arr3)

# Reshape
arr4 = np.arange(12).reshape(3, 4)
print("\nReshaped array:\n", arr4)

