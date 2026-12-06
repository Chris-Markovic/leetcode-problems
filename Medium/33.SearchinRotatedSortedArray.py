#My solution: time complexity 0(log n), I used a modified binary search with 2 pinters to reach O(log n ) as the task requested.  
#One half of the array is always sorted so I check if the target is in the sorted half, if not, it must be in the other half

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low <= high:
            middle = (low + high) // 2
            if nums[middle] == target:
                return middle

            #First case: Left half is sorted
            if nums[low] <= nums[middle]:
                if nums[low] <= target < nums[middle]:
                    high = middle - 1 #target is in the left half
                else:
                    low = middle + 1
            #Second case: Right half is sorted
            else:
                if nums[middle] < target <= nums[high]:
                    low = middle + 1 #target is in the right half
                else:
                    high = middle - 1

        return -1