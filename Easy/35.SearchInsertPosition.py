#My solution: time complexity O(log n), I use binary search to find the target, if the target isnt found then I check if
#the element at the final position of the search is larger than the target, which would mean that the target would be
#in the current posiiton, if it isnt then the target would be the next one, so i return the next position


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low <= high:
            middle = (low + high) // 2
            if nums[middle] == target:
                return middle
            elif nums[middle] < target:
                low = middle + 1
            else:
                high = middle - 1
        
        if nums[middle] > target:
            return middle
        else:
            return middle + 1
        