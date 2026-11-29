from collections import defaultdict 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grams = defaultdict(list)
        for word in strs: 
            key = tuple(sorted(word)) #tuples are immutable 
            grams[key].append(word)  #appends to list 
        return list(grams.values())
