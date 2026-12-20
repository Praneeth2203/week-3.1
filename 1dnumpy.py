```python
import numpy as np

# 1. Creating a NumPy Array
print(np.array((1, 5, 7, 9)))

# 2. Using linspace() Function
print(np.linspace(1, 2, 3))

# 3. Using arange() Function
a = np.arange(20, 30)
b = np.arange(95, 100)
c = np.arange(15)

print(a)
print(b)
print(c)

# 4. Creating a Two-Dimensional Array
x = np.array([[1, 2, 3], [4, 5, 6]])
print(x)

# 5. Array Slicing and Arithmetic Operations
a = np.array([5, 10, 15, 20, 25, 30, 35, 40])

print(a[1:5])
print(a[3:7])
print(a[1::6])

x = a + 6
print(x)
```
