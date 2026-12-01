class Solution():
    def invertednumberpyramid(self, N):
        for i in range(N):
            for j in range(N, i, -1):
                print(N-j+1, end=" ")
            print()
if __name__ == "__main__":
    N = 5
    obj = Solution()
    obj.invertednumberpyramid(N)