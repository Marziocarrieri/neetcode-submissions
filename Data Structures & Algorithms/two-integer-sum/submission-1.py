class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visti={}
        for i, n in enumerate(nums):
            if n in visti: return [visti[n],i]
            visti[target-n] = i