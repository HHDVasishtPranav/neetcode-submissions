class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix, ans = [1]*len(nums), [1]*len(nums), [1]*len(nums)

        # big input TimeoutError => prefix and suffinx will help multiple values before the now and viceceversa the pord of both
        # for i in range(len(nums)):
        #     temp_ans = nums.copy()
        #     temp_ans.pop(i)
        #     prod = 1
        #     for j in temp_ans:
        #         prod *= j
        #     ans[i] = prod
        # return ans

        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1]*(nums[i-1])
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = suffix[i+1]*(nums[i+1])
        for i in range(len(nums)):
            ans[i] = prefix[i]*suffix[i]
        return ans