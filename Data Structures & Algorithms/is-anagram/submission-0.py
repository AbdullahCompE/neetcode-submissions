class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str_dict_s = {}
        str_dict_t = {}

        for i in s:
            if i in str_dict_s:
                str_dict_s[i] += 1
            else: str_dict_s[i] = 0

        for k in t:
            if k in str_dict_t:
                str_dict_t[k] += 1
            else: str_dict_t[k] = 0



        if str_dict_s == str_dict_t:
            return True
        else: return False
            
