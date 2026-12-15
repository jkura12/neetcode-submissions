class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0] 
        l, r = 0, len(nums) - 1

        while l <= r: 
            if nums[l] < nums[r]: 
                res = min(nums[l], res)
            
            m = (l + r) // 2 
            if nums[l] <= nums[m]: 
                res = min(nums[m], res)
                l += 1
            else: 
                r -= 1
        return res