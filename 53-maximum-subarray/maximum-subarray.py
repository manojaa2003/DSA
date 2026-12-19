class Solution(object):
    def maxSubArray(self, nums):
        total = 0
        max_num = float('-inf')

        for i in range(len(nums)):
            total = total + nums[i]
            max_num = max(max_num,total)
            if total<0:
                total = 0
        return max_num