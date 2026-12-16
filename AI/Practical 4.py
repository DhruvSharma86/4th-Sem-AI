"""**Install the NumPy library. 
Create two 2X2 matrices and perform addition and matrix multiplication**"""

import numpy as np

matrix1 = np.array([[1,2,3],
                   [4,5,6]])
matrix2 = np.array([[7,8,9],
                   [10,11,12]])

addAns = matrix1 + matrix2
multAns = matrix1 @ matrix2.T
print(addAns)
print("\n")
print(multAns)