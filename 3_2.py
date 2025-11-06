import numpy as np

# Sample array
arr = np.array([1, 3, 7, 2, 5, 7, 0, 4])

# a) Extract numbers less than and greater than a specified number
num = 4
less_than = arr[arr < num]
greater_than = arr[arr > num]
print("Numbers less than", num, ":", less_than)
print("Numbers greater than", num, ":", greater_than)

print("="*30)

# b) Find indices of max and min numbers
print("Maximum value:", arr.max())
print("Index of maximum value:", arr.argmax())
print("Minimum value:", arr.min())
print("Index of minimum value:", arr.argmin())

print("="*30)

# Additional NumPy methods demonstration
print("Array representation using repr():", repr(arr))
print("Count of 7 in array:", np.count_nonzero(arr == 7))
print("Bincount (frequency of integers):", np.bincount(arr))
print("Unique elements in array:", np.unique(arr))
