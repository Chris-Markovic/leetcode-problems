#My solutionn: time complexity O(n) space O(1) as the task required, I use swapping to place a number between 1 and len(nums)
#in the position of number - 1 then check if the elements at i are eqaul to i + 1, the first one that inst means the missing
#is i + 1

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            while 1 <= nums[i] <= len(nums) and nums[i] != nums[nums[i]-1]:
                temp = nums[nums[i]-1]
                nums[nums[i]-1] = nums[i]
                nums[i] = temp

        for i in range(len(nums)):
            if nums[i] != i+1:
                return i+1
        return len(nums) + 1