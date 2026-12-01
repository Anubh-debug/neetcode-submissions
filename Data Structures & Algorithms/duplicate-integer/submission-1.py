class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # doing with dictionary, it can also be solved by sorting
        dict0={}
        for num in nums:
            if num in dict0:
                return True
            dict0[num]=1
        return False