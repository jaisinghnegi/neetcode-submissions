class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        r = []
        for s,e in sorted(intervals+[newInterval]):
            if r and s<=r[-1][1]:
                r[-1][1] = max(r[-1][1],e)
            else:
                r.append([s,e])
        return r