#My solution: time complexity O(n)
#(NeetCode 150)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        num_array = set()
        for num in nums:
            if num in num_array:
                return True
            else:
                num_array.add(num)
        return False