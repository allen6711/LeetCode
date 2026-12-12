class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []
        for i in range(n * 2):
            while stack and nums[stack[-1]] < nums[i % n]:
                smaller = stack.pop()
                ans[smaller] = nums[i % n]
            
            if i < n:
                stack.append(i % n)

        return ans












        # O(n)
        # O(n)
        n = len(nums)
        ans = [-1] * n
        stack = []

        for i in range(2 * n):
            index = i % n
            while stack and nums[index] > nums[stack[-1]]:
                prev_index = stack.pop()
                ans[prev_index] = nums[index]
            
            if i < n:
                stack.append(index)
        
        return ans