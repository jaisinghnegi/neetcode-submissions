class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        subset = set()
        for i in range(len(nums)+1):
            for c in combinations(nums,i):
                subset.add(c)
        return [list(c) for c in subset]