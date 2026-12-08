class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i, x in enumerate(nums):
            dist = target - x
            if(dist in dic):
                return [dic[dist], i]
            dic[x] = i
        return []