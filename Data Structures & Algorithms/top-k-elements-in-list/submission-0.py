class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Chunk 1: count how many times each number appears
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1

        # Chunk 2: make boxes labeled 0..len(nums), then put each number in the box of its count
        buckets = [[] for _ in range(len(nums) + 1)]
        for n, c in count.items():
            buckets[c].append(n)

        # Chunk 3: open boxes from the highest label down, collect until we have k numbers
        res = []
        for freq in range(len(buckets) - 1, 0, -1):
            for n in buckets[freq]:
                res.append(n)
                if len(res) == k:
                    return res