class Solution:
    def rob(self, nums: List[int]) -> int:
        prev1 = 0
        prev2 = 0
        curr = 0
        for i in range(len(nums)):
            if i == 0:
                curr = nums[i]
                prev1 = nums[i]
            elif i == 1:
                prev2 = prev1
                curr = max(prev1, nums[i])
                prev1 = curr
            else:
                curr = max(prev1, prev2 + nums[i])
                prev2 = prev1
                prev1 = curr
        
        return curr
