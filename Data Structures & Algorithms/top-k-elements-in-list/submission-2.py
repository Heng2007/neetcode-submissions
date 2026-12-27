class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for i in nums:
            if i in frequency.keys():
                frequency[i]+=1
            else:
                frequency[i]= 1
        frequency = sorted(frequency.items(), key = lambda item : item[1], reverse = True)
        result = []
        for i in range(k):
            result.append(frequency[i][0])
        return result
