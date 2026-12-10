# set wont work bcoz frequencies should be equal too. so, counter dict.

# ==== Diff
# only lowercase.
# it took more time and memory
# now we will see with sorted string as keys, instead of tuple of counter dict of keys
# ====

from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupAnagrams = defaultdict(list)
        for s in strs:
            key = "".join(sorted(s))
            groupAnagrams[key].append(s)

        return list(groupAnagrams.values())