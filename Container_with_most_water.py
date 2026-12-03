class Solution(object):
    def maxArea(self, height):
         left = 0 
         right = len(height) - 1
         maxarea = 0

         while left < right:
            width = right - left
            Area = width * min(height[left], height[right])

            maxarea = max(maxarea, Area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

                return maxarea

height = [1,8,6,2,5,4,8,3,7]
obj=Solution()
print(obj.maxArea(height))