class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        output=[]
        for num in nums : 
            if num in freq :
                freq[num] +=1
            else :
                freq[num] = 1
        sorted_items = sorted(freq.items(), key=lambda item: item[1])
        for item in sorted_items[-k:]:
            output.append(item[0])
        return output            