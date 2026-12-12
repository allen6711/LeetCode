class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Right to Left method
        greater = self.calculateGreaterElement(nums2)
        greater_map = {}
        for i in range(len(nums2)):
            greater_map[nums2[i]] = greater[i]
        
        ans = [greater_map[num] for num in nums1]

        return ans
    
    def calculateGreaterElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and stack[-1] <= nums[i]:
                stack.pop()

            res[i] = stack[-1] if stack else -1
            stack.append(nums[i])
        
        return res
        
        # O(n+m)
        # O(n)
        # n = length of nums2
        # m = length of nums1
        stack = []  # 還沒找到next greater的元素
        next_greater = defaultdict(int)
        for num in nums2:
            while stack and stack[-1] < num:
                smaller = stack.pop()
                next_greater[smaller] = num

            stack.append(num)
        
        while stack:
            next_greater[stack.pop()] = -1
        
        return [next_greater[num] for num in nums1]