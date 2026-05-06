class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        b = len(nums)

        for a in range(b):
            for c in range(a+1, b, 1):
                if nums[a] == nums[c]:
                    return True
            
        return False
        