class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        size, res = [], ""
        for word in strs:
            size.append(len(word))
        res += str(len(size))
        res += ","
        for word in strs:    
            res += str(len(word)) 
            res += "#"
            res += word
        return res
        

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        res, i = [], 0
        totalNum = ""
        
        while s[i] != ',':
            

            totalNum += s[i]
            i+=1
        i+=1
        for k in range(0, int(totalNum)):
            word = ""
            curNum = ""
            while s[i] != '#':
                
                curNum += s[i]
                i+=1
            i+=1
            for l in range(0, int(curNum)):
                word += s[i]
                i += 1
            res.append(word)
        return res
            

        
