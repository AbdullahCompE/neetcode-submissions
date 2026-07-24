class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mydict = defaultdict(int)

        for i,num in enumerate(nums):
            mydict[num] += (1)

        arr = []
        for i in range(k):
            max_key = max(mydict, key=mydict.get)
            arr.append(max_key)
            mydict[max_key] = 0

        return arr