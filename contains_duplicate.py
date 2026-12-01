class Solution():
    def containsduplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False 

nums=[1,3,4,1]
obj=Solution()
print(obj.containsduplicate(nums))



# return len(nums) != len(set(nums))


