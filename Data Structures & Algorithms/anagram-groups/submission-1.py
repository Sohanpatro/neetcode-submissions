# set wont work bcoz frequencies should be equal too. so, counter dict.

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupAnagrams = {}
        for s in strs:
            counter = self.getCounter(s)
            if counter not in groupAnagrams:
                groupAnagrams[counter] = [s]
            else:
                groupAnagrams[counter].append(s)
                
        return [groupAnagrams[k] for k in groupAnagrams]


    def getCounter(self, s: str) -> tuple[tuple[str, int], ...]:
        counter = {}
        for c in s:
            counter[c] = 1 + counter.get(c, 0)
        ret = tuple(sorted(counter.items()))
        return ret