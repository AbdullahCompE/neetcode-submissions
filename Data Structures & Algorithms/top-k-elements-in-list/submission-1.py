class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dick= {}
        freq = [[] for i in range(len(nums)+1)]
        for i in nums:
            dick[i] = dick.get(i, 0)+ 1;
        
        for num, cnt in dick.items():
            freq[cnt].append(num)
        res= []
        for i in range(len(freq)-1, 0, -1):
            if len(res) < k:
                for j in freq[i]:
                
                    res.append(j)

        return res

        
        
