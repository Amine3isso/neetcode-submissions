class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded =""
        for word in strs :
            
            encoded +=str(len(word))+","+word 
        return encoded    

    def decode(self, s: str) -> List[str]:
        i=0
        decoded=[]
        while (i<len(s)-1):
            wlen=0
            while(s[i]!=','):
                wlen = wlen * 10 + int(s[i])
                i+=1
            decoded.append(s[i+1:(i+1+int(wlen))])
            i=(i+1)+int(wlen)
        return decoded    