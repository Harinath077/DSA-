class Solution:
    # [1, 2, 3] ==> 1+2+3+1+2
    def subArrayRanges(self, nums: list[int]) -> int:
        # brute force
        n = len(nums)        
        sum_ = 0
        for i in range(n):
            min_ = nums[i]
            max_ = nums[i]
            for j in range(i, n):
                min_ = min(min_, nums[j])
                max_ = max(max_, nums[j])
                sum_ += max_ - min_
        return sum_


        
        