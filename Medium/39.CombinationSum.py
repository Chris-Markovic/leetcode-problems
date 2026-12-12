#My solution: time complexity O(n^(t/m)) where n = len(candidates), t = target and m = the smallest candidate

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        results = []
        combinations = [([], 0, 0)]   #the combination, its sum and index of the last candidate used

        while combinations:
            new_combinations = []
            for combo, total, start in combinations:
                for i in range(start, len(candidates)):
                    new_total = total + candidates[i]
                    if new_total == target:
                       results.append(combo + [candidates[i]])
                    elif new_total > target:
                        break
                    else:
                        new_combinations.append((combo + [candidates[i]], new_total, i))
            combinations = new_combinations

        return results