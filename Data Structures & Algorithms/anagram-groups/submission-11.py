class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # think this problem, i've hard memorized the solution algorithm but it's more about python syntax
        # hashmap, key is the sorted anagram, value is a list of all the words

        map = {}

        for word in strs:
            sorted_word = "".join(sorted(word))

            if sorted_word not in map: # creates a new key for an anagram we haven't seen before
                map[sorted_word] = []

            map[sorted_word].append(word) # will always add the word anyway

        # hardest part of this problem, unfamiliar Python syntax
        # goal is to go through hashmap, print all the values (which are lists), a list of lists essentially
        result = []
        for key in map.keys():
            result.append(map[key])
        return result


        # THINGS TO NOTE:
        # sorted() returns a list, combat with "".join()(sorted())
        # in python, add to a list is append()