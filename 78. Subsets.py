'''
leetcode no - 78. Subsets (https://leetcode.com/problems/subsets/)
 
Given an integer array nums of unique elements, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.

Constraints:

1 <= nums.length <= 10
-10 <= nums[i] <= 10
All the numbers of nums are unique.

'''

# Approach used - Backtracking, Think of decision tree whether to include a number or not for each number.

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []
        subset = []

        def dfs(i):
            # base case
            if i >= len(nums):
                res.append(subset.copy())
                return 

            # decision - to include number
            subset.append(nums[i])
            dfs(i + 1)

            # decision - not to include number
            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return res

