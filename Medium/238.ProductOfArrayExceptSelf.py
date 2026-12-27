#My solution: time complexity O(n), I used and approach where I make an array of all the products from left and right,
#then the product of everything except the nums[i] is just the product of the left and right products at that index


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left = [1] * len(nums)
        right = [1] * len(nums)
        result = [1] * len(nums)

        for i in range(1,len(nums)):
            left[i] = left[i-1] * nums[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            right[i] = right[i+1] * nums[i+1]

      
        for i in range(len(nums)):
            result[i] = right[i] * left[i]

        return result