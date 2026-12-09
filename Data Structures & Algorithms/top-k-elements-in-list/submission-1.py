class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums))]
        h = {}
        for n in nums:
            h[n] = h.get(n, 0) + 1
        for n, frequency in h.items():
            bucket[frequency - 1].append(n)
        
        ans = []
        for i in range(len(bucket) - 1, -1, -1):
            for j in range(len(bucket[i]) - 1, -1, -1):
                ans.append(bucket[i][j])
                if len(ans) == k: return ans