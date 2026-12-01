class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            lookFor = target - nums[i]
            if lookFor in seen:
                return [seen[lookFor], i]
            else:
                seen[nums[i]] = i