class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones=0
        n=len(nums)
        for i in range(n):
            count=0
            for j in range(i,n):
                if nums[j]==1:
                    count+=1
                else:
                    break
            max_ones=max(max_ones,count) 
        return max_ones       