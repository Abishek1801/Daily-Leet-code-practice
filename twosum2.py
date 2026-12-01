class Solution(object):
    def twoSum(self, numbers, target):
        right = len(numbers) - 1
        left = 0
        while left < right:
            s = numbers[left] + numbers[right]

            if s == target:
                return[left+1, right+1]
            elif s > target:
                right -= 1
            else:
                left += 1

