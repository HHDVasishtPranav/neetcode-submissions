class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # can two pointer apprach work on this only if they are sorted no i nfo about them being sorted
        # so the normal way is the meathod to go
        seen = {}
        for i,num in enumerate(nums):
            temp = target - num
            if temp in seen:
                return[seen[temp],i]
            seen[num] = i
        return []