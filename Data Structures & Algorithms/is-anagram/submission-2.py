from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # can be solved using sorting, but we will use hashmap which will take O(N) time complexity
        if len(s)==len(t):
            hashset1, hashset2=Counter(s), Counter(t)
            if hashset1==hashset2:
                return True
            else:
                return False
        else:
            return False
