class Solution():
    def printnumbers(self, N):
        for i in range(1, N+1):
            for j in range(1, i+1):
                print(j, end=" ")
            print()
if __name__ == "__main__":
    N = 5
    obj = Solution()
    obj.printnumbers(N)