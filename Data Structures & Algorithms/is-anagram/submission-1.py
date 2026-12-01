from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # can be solved using sorting, but we will use hashmap which will take O(N) time complexity
        if len(s)!=len(t):
            return False
        counts, countt={}, {}

        for i in range(len(s)):
            counts[s[i]] = 1 + counts.get(s[i], 0)
            countt[t[i]] = 1 + countt.get(t[i], 0)
        return counts==countt