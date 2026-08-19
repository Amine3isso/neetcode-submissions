class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        right = len(nums)-1
        left = 0
        indexed_nums=[]
        
        for i in range(len(nums)):
            indexed_nums.append((nums[i], i))
        indexed_nums.sort()
        while ( left < right) :
            if (indexed_nums[left][0] + indexed_nums[right][0]) < target :
                left+=1
            elif (indexed_nums[left][0] + indexed_nums[right][0]) > target :  
                right-=1
            else :
                first_index = indexed_nums[left][1]
                second_index = indexed_nums[right][1]
                return [min(first_index, second_index), max(first_index, second_index)]   
        return []