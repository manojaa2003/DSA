class Solution(object):
    def productExceptSelf(self, nums):
        l_mult = 1
        r_mult = 1
        n = len(nums)
        left_arr = [0]*n
        right_arr = [0]*n

        for i in range(n):
            j = -i-1
            left_arr[i] = l_mult
            right_arr[j] = r_mult

            l_mult = l_mult * nums[i]
            r_mult = r_mult * nums[j]

        return [l*r for l,r in zip(left_arr,right_arr)]



        