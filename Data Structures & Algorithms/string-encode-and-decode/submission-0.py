class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string= ''
        for parola in strs:
           encoded_string += str(len(parola)) + "#" + parola
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i=0
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
            word_len=int(s[i:j])
            decoded_string.append(s[j+1:j+1+word_len])
            i=j+word_len+1
            
        return decoded_string
            
