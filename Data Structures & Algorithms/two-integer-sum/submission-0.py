class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            pair = target - n
            if pair in seen:
                if i < seen[pair]:
                    return [i, seen[pair]]
                else:
                    return [seen[pair], i]
            seen[n] = i