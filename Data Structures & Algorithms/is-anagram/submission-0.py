class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        freq={}
        for num in s:
            freq[num]=freq.get(num,0)+1
        for char in t:
            if  char not in freq:
                return False
            
            freq[char] -= 1
        return True