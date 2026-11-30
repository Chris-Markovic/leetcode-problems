#My solution: time complexity O(n), I used the same approach as problem 26


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        write_i = 0 
        for i in range(len(nums)):
            if nums[i] != val:
                nums[write_i] = nums[i]
                write_i += 1
        return write_i