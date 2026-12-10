class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        subsets = []

        def back_track(i):
            if i>=len(nums):
                result.append(subsets.copy())
                return

            # left tree :- " decision to include nums[i]"
            subsets.append(nums[i])
            back_track(i+1)

            #right tree :- " decision to not include nums[i]"
            subsets.pop()
            back_track(i+1)
        back_track(0)

        return result



        