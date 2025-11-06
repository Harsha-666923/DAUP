import numpy as np

# a) Element-wise addition
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Add arrays:", np.add(a, b))

print("="*30)

# b) Check if none of the elements is zero
arr1 = np.array([1, 2, 3])
arr2 = np.array([0, 1, 2])
print("Array 1 has no zeros?", np.all(arr1))
print("Array 2 has no zeros?", np.all(arr2))

print("="*30)

# c) Element-wise comparisons
x = np.array([1, 2, 3])
y = np.array([2, 2, 1])
print("Greater:", np.greater(x, y))
print("Greater or equal:", np.greater_equal(x, y))
print("Less:", np.less(x, y))
print("Less or equal:", np.less_equal(x, y))
print("Equal:", np.equal(x, y))
print("Equal within tolerance:", np.allclose(x, y))

print("="*30)

# d) Create arrays and convert to list
print("Zeros array:", np.zeros(3))
print("Ones array:", np.ones(3))
print("Linspace (0 to 1, 5 elements):", np.linspace(0, 1, 5))
print("Array to list:", x.tolist())

print("="*30)

# e) Array info
print("Array info: dtype =", x.dtype, ", shape =", x.shape)
