class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        set1 = dict()
        set2 = dict()

        for ch in s:
            set1[ch] = set1.get(ch, 0) + 1 

        for ch in t:
            set2[ch] = set2.get(ch, 0) + 1
        
        if set1 == set2:
            return True
        else: return False