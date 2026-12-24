class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []

        partition = []

        def backtrack(i):
            if i == len(s):
                res.append(partition.copy())

            
            for j in range(i,len(s)):
                if self.isPalindrome(s,i,j):
                    partition.append(s[i:j+1])
                    backtrack(j+1)
                    partition.pop()

        backtrack(0)

        return res


    def isPalindrome(self,s,left,right):
        
        while left <= right:
            if s[left]!=s[right]:
                return False

            left+=1
            right-=1

        return True
        