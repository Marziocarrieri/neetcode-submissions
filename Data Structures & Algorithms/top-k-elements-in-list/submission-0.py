class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        conteggio={}
        secchi = [[] for _ in range(len(nums)+1)]
        for n in nums:
            conteggio[n]=conteggio.get(n,0)+1
        for num, freq in conteggio.items():
            secchi[freq].append(num)
        risultato=[]
        for i in range (len(secchi)-1, 0, -1):
            for num in secchi[i]:
                risultato.append(num)
                if len(risultato) == k:
                    return risultato