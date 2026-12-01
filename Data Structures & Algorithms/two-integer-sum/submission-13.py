class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Define our hashmap
        numberSet = {}
        # Loop through index and n
        for i, n in enumerate(nums):
            # Difference is target - n
            difference = target - n
            # If we find the difference then return value of index stored in difference and i
            if difference in numberSet:
                return [numberSet[difference], i]
            # Else currently number is sent to i
            else:
                numberSet[n] = i
                      