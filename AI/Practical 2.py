"""**Create a list of 10 numbers. Write a script to find the 
maximum, minimum, and the average without using built-in functions like max() or sum().**"""

def maxValue(a):
  max = a[0]
  for i in a:
    if i > max:
      max = i
  return max

def minValue(a):
  min = a[0]
  for i in a:
    if i < min:
      min = i
  return min

def averageValue(a):
  sum = 0
  count = 0
  for i in a:
    sum += i
    count += 1
  return sum/count
 
 a = [1,5,3,44,96,74,2,-8,41,0]

print(f"The maximum value of the given list is = {maxValue(a)}")
print(f"The minimum value of the given list is = {minValue(a)}")
print(f"The Average of the given list is = {averageValue(a)}")