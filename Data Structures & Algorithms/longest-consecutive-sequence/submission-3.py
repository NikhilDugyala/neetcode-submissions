class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        k= set(nums)
        res =0
        for num in k:
            if num -1 in k:
                continue
            
            length =1
            while num+length in k:
                length+=1
            
            res= max(res, length)
        return res