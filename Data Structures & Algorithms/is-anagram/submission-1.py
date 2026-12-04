class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t): return False
        stringa1={}
        stringa2={}
        for lettera in s:
            stringa1[lettera] = stringa1.get(lettera,0)+1
        for lettera in t:
            stringa2[lettera] = stringa2.get(lettera,0)+1
        if stringa1==stringa2: return True
        else: return False