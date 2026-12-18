class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for n,i in enumerate(temperatures):
            while stack and temperatures[stack[-1]]<i:
                prev = stack.pop()
                res[prev] = n - prev
            stack.append(n)
        return res
