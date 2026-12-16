class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        uni = set()
        for i in range(len(nums)+1):
            for comb in combinations(nums,i):
                uni.add(comb)
        return [list(n) for n in uni]