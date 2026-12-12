class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for index, num in enumerate(nums):

            # check if complement exists before we put it into the map
            complement = target - num

            if complement in map:
                return [map[complement], index]


            map[num] = index # number -> index so you can grab index (what we're returning)


        return [0, 0]
    

        # returning the indexes