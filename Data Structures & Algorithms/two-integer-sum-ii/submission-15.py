class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            left, right = i + 1, len(numbers) - 1
            second = target - numbers[i]
            while left<=right:
                mid = (left+right)//2
                if numbers[mid] == second:
                    return [i+1 , mid+1]
                elif second>numbers[mid]:
                    left = mid+ 1
                else:
                    right = mid - 1
        return []
