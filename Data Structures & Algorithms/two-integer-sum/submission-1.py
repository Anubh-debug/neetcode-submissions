class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictn={}
        for i in range(len(nums)):
            if target-nums[i] in dictn:
                return [dictn[target-nums[i]], i]
            dictn[nums[i]]=i