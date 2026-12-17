class Solution:
    def search(self, nums: List[int], target: int) -> int:
        s = 0
        t = len(nums)

        while (s < t):
            mid = (s + t) // 2

            print(mid)

            if nums[mid] == target:
                return mid

            if target > nums[mid]:
                s = mid + 1
            elif target < nums[mid]:
                t = mid
        return -1