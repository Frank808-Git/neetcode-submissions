class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        mons1 = nums.copy()
        mons2 = nums.copy()

        del mons1[-1]
        del mons2[0]

        for i in range(n - 1):
            if i == 0:
                continue
            elif i == 1:
                mons1[i] = max(mons1[0], mons1[i])
                mons2[i] = max(mons2[0], mons2[i])
            else:
                mons1[i] = max(mons1[i - 1], mons1[i - 2] + mons1[i])
                mons2[i] = max(mons2[i - 1], mons2[i - 2] + mons2[i])
        
        return max(max(mons1), max(mons2))