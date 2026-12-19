class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        c = m =0
        for p,s in sorted(zip(position,speed),reverse = True):
            t = (target - p)/s
            if t>m:
                c+=1
                m=t
        return c