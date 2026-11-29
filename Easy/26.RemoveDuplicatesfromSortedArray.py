#My solution: time complexitiy O(n), I keep a write index, then go through the list and if i find a unique number, 
#I change the num at the write index as the unique number. Then I return the write index, since thats how far it wrote the
#unique nums

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        write_i = 1   
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[write_i] = nums[i]
                write_i += 1
        return write_i

solution = Solution()
print(solution.removeDuplicates([1,1,2]))