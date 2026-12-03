class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        n = len(nums)
        res = 1
        streak =1
        # 2,3,4,4,5,20
        for i in range(1, len(nums)):
            if nums[i]==nums[i-1]:
                continue
            if nums[i]==nums[i-1]+1:
                streak+=1
            else:
                streak =1
            res= max(res, streak)
        return res
        