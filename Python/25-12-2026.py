
# ============================================================
# Question 1: Function - Largest Number in a List
# Language: Python
# Test Cases: 5
# Reward: 10 XP
#
# Write a function largest(nums) that takes a NON-empty list
# of integers and RETURNS the largest one.
#
# Try to do it with a loop (without using max()).
#
# Examples:
# largest([3, 9, 2])  -> 9
# largest([-5, -2, -9]) -> -2
# ============================================================

def largest(nums):
    best = nums[0]

    for x in nums:
        if x > best:
            best = x

    return best


# Input / Output
nums = [int(x) for x in input().split()]
print(largest(nums))


# ============================================================
# Question 2: Function - Only the Even Numbers
# Language: Python
# Test Cases: 5
# Reward: 10 XP
#
# Write a function evens_only(nums) that takes a list of
# integers and RETURNS a new list containing only the even
# numbers, in their original order.
#
# Examples:
# evens_only([1, 2, 3, 4, 5, 6]) -> [2, 4, 6]
# evens_only([1, 3, 5]) -> []
# ============================================================

def evens_only(nums):
    eve = []

    for i in nums:
        if i % 2 == 0:
            eve.append(i)

    return eve


# Input / Output
nums = [int(x) for x in input().split()]
print(evens_only(nums))
