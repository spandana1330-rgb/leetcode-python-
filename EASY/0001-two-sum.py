class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numbers ={}
        n=len(nums)
        for i in range(n):
            needed_number = target - nums[i]
            if needed_number in numbers:
                return[numbers[needed_number],i]
            numbers[nums[i]]=i
        return[]

        
