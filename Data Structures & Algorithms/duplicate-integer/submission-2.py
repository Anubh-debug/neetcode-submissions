class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # we are using dictionary for this task but it will take space.
        # this is only optimal solution
        hashset={}
        for num in nums:
            if hashset.get(num):
                return True
            hashset[num]=1
        return False