#My solution: time complexity O(n * logn), I used the Counter and a lambda function to sort its results, then slice the
#output to return only k most frequent


from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        counts = dict(counts)
        desc = {k: v for k, v in sorted(counts.items(), key=lambda item: item[1], reverse = True)}
        keys = list(desc.keys())
        result = keys[:k]
        return result