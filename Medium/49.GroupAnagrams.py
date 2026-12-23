#My solution: time comlexity O(n * k log k) where k is the lenght of the longest string,
#I create a dict where the key is the sorted string since sorted anagrams are the same
#then I append every item that when sorted is the same as the group

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = []
        matches = {}
        for item in strs:
            curr = "".join(sorted(item))
            if matches:
                if curr in matches:
                    matches[curr].append(item)
                else:
                    matches[curr] = [item]
            else:
                matches[curr] = [item]

        for item in matches:
            groups.append(matches[item])

        return groups