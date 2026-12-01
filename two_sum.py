class Solution(object):
    def twoSum(self, nums, target):
        seen = {} # initailize an empty hash 

        for x, i in enumerate(nums): # you get the index and the value as well
            
            complement = target - i # you get the number which is required
            
            if complement in seen:
                return (seen[complement], x)
           
            seen[i] = x 
