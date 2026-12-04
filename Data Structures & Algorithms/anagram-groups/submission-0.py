class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        output = defaultdict(list)
        for parola in strs:
            conteggio = [0]*26
            for carattere in parola:
                indice = ord(carattere)-ord('a')
                conteggio[indice] +=1
            idparola = tuple(conteggio)
            output[idparola].append(parola)
        return list(output.values())

