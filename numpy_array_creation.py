import numpy as np
# Q1
# Create a NumPy array containing: 10, 20, 30, 40, 50
arr=np.array([10,20,30,40,50])
print(arr)

# Q2
# Create a 1D array containing your favourite 5 numbers.
arr=np.array([1,2,3,4,5])
print(arr)

# Q3
# Create a 2D array:
# 1 2 3
# 4 5 6
arr=np.array([
    [1,2,3],
    [4,5,6]
])
print(arr)

# Q4
# Create a 3D array containing:
# [
#  [[1,2],[3,4]],
#  [[5,6],[7,8]]
# ]
arr=np.array([
    [[1,2],[3,4]],
    [[5,6],[7,8]]
])
print(arr)

# Q5
# Create a 2 × 4 array of zeros.
arr=np.zeros([2,4])
print(arr)

# Q6
# Create a 3 × 3 array of ones.
arr=np.ones([3,3])
print(arr)

# Q7
# Create a 4 × 2 array filled with 9 using np.full().
arr=np.full([4,2],9)
print(arr)

# Q8
# Using np.arange(), create:
# 0 1 2 3 4 5 6 7 8 9
arr=np.arange(10)
print(arr)

# Q9
# Using np.arange(), create:
# 5 6 7 8 9 10 11 12 13 14
arr=np.arange(5,15)
print(arr)

# Q10
# Using np.arange(), create:
# 2 4 6 8 10 12 14 16 18
arr=np.arange(2,19,2)
print(arr)

# Q11
# Create a 3 × 3 Identity Matrix using np.eye().
arr=np.eye(3)
print(arr)

# Q12
# Create a 5 × 5 Identity Matrix.
arr=np.eye(5)
print(arr)

# Q13
# Print the following matrix:
# 1 2 3
# 4 5 6
# 7 8 9
arr=np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print(arr)

# 🔥 Challenge Questions
# Q14
# Create this matrix using only one NumPy function:
# 7 7 7
# 7 7 7
arr=np.full([2,3],7)
print(arr)

# Q15
# Create an array:
# 10 20 30 40 50 60
# using np.arange() only.
arr=np.arange(10,70,10)
print(arr)


