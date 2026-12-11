class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []

        def unique_combinations(i, subset, total):
            if total == target:
                result.append(subset.copy())
                return

            if i >= len(candidates) or total > target:
                return

            subset.append(candidates[i])
            unique_combinations(i + 1, subset, total + candidates[i])
            subset.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            unique_combinations(i + 1, subset, total)

        unique_combinations(0, [], 0)
        return result