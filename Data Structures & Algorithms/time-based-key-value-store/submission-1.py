from bisect import bisect_left
class TimeMap:

    def __init__(self):
        self.d = defaultdict(list)

    def set(self, key: str, v: str, t: int) -> None:
        self.d[key].append((t,v))

    def get(self, key: str, t: int) -> str:
       a = self.d[key]
       i = bisect_left(a,(t+1,))
       return a[i-1][1] if i else ''