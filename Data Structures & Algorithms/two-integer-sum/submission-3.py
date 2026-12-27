class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i, num in enumerate(nums):
            pair = target - num
            if pair in dict:
                return [dict[pair], i]
            if num not in dict:
                dict[num] = i
            
        return []        