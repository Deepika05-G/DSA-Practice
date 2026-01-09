# Array problems - DSA Practice

# 1. Find the maximum element in an array
def find_max(arr):
    return max(arr)

# 2. Reverse an array
def reverse_array(arr):
    return arr[::-1]

# 3. Check if array is sorted
def is_sorted(arr):
    return arr == sorted(arr)

# 4. Sum of elements in array
def array_sum(arr):
    return sum(arr)

# 5. Count even numbers in array
def count_even(arr):
    count = 0
    for num in arr:
        if num % 2 == 0:
            count += 1
    return count
