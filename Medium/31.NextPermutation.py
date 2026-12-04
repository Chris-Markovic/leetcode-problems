#My solution: time complexity O(n), this approach finds a pivot which is the first number from the right that is smaller
#than the one after it, then if there is a pivot, swap it with the smallest number in the tail that is bigger than it


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pivot = len(nums) - 2
        while pivot >= 0 and nums[pivot] >= nums[pivot+1]:
            pivot -= 1

        if pivot >= 0:
            bigger = len(nums) - 1
            while nums[bigger] <= nums[pivot]:
                bigger -= 1
            nums[pivot], nums[bigger] = nums[bigger], nums[pivot]

        left = pivot + 1
        right = len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1