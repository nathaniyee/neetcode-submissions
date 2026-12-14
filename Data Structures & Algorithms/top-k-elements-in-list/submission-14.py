from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)

        for num in nums:
            map[num] += 1

        sorted_list = sorted(map, key=map.get, reverse=True)
        return sorted_list[:k]
