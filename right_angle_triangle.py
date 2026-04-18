class Solution():
    def printstars(self, a):
        #rows
        for i in range(1, a+1):
            for j in range(1, i+1):
                print(j, end=" ")
            print()
            
N = 5          
obj = Solution()
obj.printstars(N)