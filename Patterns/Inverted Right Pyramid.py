class Solution():
    def invertedpyramid(self, N):
        for i in range(N):
            for j in range(N, i, -1): #starts from N to i by step of -1
                print("*", end=" ")
            print()
if __name__ == "__main__":
    N = 5
    obj = Solution()
    obj.invertedpyramid(N)