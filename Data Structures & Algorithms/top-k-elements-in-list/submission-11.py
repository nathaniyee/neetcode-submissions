class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        map = {}

        for num in nums:
            if num not in map:
                map[num] = 0

            map[num] += 1

        sorted_numbers = sorted(map, key=map.get, reverse=True) # most crucial line in the entire problem

        return sorted_numbers[:k]


        # use sorted(), the function accepts a key parameter that specifies what to sort by