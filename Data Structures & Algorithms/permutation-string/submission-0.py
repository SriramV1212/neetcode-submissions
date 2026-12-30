class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        count = {}

        for s in s1:
            count[s] = 1 + count.get(s,0)


        left = 0
        freq_map = {}

        for right, char in enumerate(s2):

            freq_map[char] = 1 + freq_map.get(char,0)

            if (right-left)+1 > len(s1):
                outgoing = s2[left]

                freq_map[outgoing]-=1

                if freq_map[outgoing]==0:
                    del freq_map[outgoing]

                
                left+=1

            if freq_map == count:
                return True


        return False


        
        